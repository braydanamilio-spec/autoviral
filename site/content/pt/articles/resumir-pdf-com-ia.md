---
id: ai-summarize-documents
title: Resumir PDF com IA: de relatório longo a resumo confiável
description: Aprenda a resumir PDF com IA em etapas: preparar o arquivo, pedir o formato certo, checar números e transformar um relatório em um resumo de uma página.
date: 2026-12-23
publish_at: 2026-12-23T12:00
order: 118
category: prompting
tags: resumir PDF|documentos|prompts
tagkeys: summarize|documents|prompts
flow: Preparar o arquivo>Definir o público>Resumir por partes>Conferir com o original>Entregar em uma página
glance: Método=resumir por partes e depois juntar|Risco=número trocado ou ressalva omitida|Regra=cada afirmação importante volta ao original
anchors: resumir PDF com IA|resumir documentos com IA|resumo de PDF|resumir relatórios com IA
sources: Envio de arquivos ao Claude (ajuda)|https://support.claude.com/en/articles/8241126;;Suporte a PDF na API do Claude|https://platform.claude.com/docs/en/build-with-claude/pdf-support;;Lost in the Middle: How Language Models Use Long Contexts (arXiv)|https://arxiv.org/abs/2307.03172;;NotebookLM|https://notebooklm.google/
related: context, hallucination, ai-email-writer, prompts, rag
level: Iniciante
value: Um par de prompts de resumo por partes (map-reduce), um loop de shell testado que confere cada número de um resumo de IA com o texto do PDF e uma regra para quando nem resumir.
verified: 2026-12-02
format: experiment
opening: definition-contrast
---

**Resumo fluente não é resumo correto.** Um modelo de linguagem lê o seu texto e gera outro, mais curto, com cara de bom resumo. Ele não conhece o documento como alguém que leu com atenção. Fluência é o que ele foi feito para produzir; exatidão é algo que você precisa checar.

Por isso, em vez de afirmar que um método funciona, esta página entrega um experimento para você rodar no seu próprio PDF. Nós não o executamos por você e não divulgamos resultados aqui. Você recebe hipótese, preparação, passos, um jeito de ler o desfecho e uma tabela em branco. Os defeitos típicos ao **resumir PDF com IA** são: distorção (um número ou uma direção muda), omissão (a ressalva some), invenção (um detalhe plausível que não está na fonte, tema do nosso guia sobre [alucinação](@guide:hallucination)), meio do texto ignorado em arquivos longos e leitura ruim de escaneamentos, tabelas e gráficos. Sobre o efeito do meio, veja o estudo [Lost in the Middle](https://arxiv.org/abs/2307.03172).

## A hipótese

Pedir número de página e citação literal, e depois conferir essas citações, pega mais erros do que ler um resumo comum e julgá-lo por impressão.

Você compara duas condições sobre o mesmo PDF: o pedido simples “resuma este documento” contra um pedido estruturado com citação e página. O que se mede é quantos erros você encontra e quanto tempo leva para encontrá-los.

## Preparação

1. **Escolha um PDF que você conheça bem**, de 10 a 40 páginas, com números. Conhecer o conteúdo é o que permite enxergar o erro. Um relatório anual, um edital ou um estudo do seu setor servem.
2. **Prefira arquivo com texto.** Se você consegue selecionar e copiar palavras, o texto é legível. Escaneamento obriga a ferramenta a ler imagem, o que é menos confiável. A [documentação do Claude sobre PDFs](https://platform.claude.com/docs/en/build-with-claude/pdf-support) explica como o arquivo é processado, e esses detalhes mudam.
3. **Confira os limites de tamanho** da sua ferramenta. O Google documenta os do Gemini na [página de ajuda sobre limites de arquivos](https://support.google.com/gemini/answer/14903178) (até 10 arquivos por pedido e 100 MB por arquivo que não seja vídeo, na consulta de 2026-12-02); no Claude, veja a [ajuda sobre envio de arquivos](https://support.claude.com/en/articles/8241126). Limites mudam: leia a página atual do serviço que você usa.
4. **Retire o que não deve sair do seu computador:** dados pessoais, senhas, seções confidenciais, a menos que você tenha lido os termos de privacidade (veja [uso seguro de IA](@guide:safety)). Respeite também licenças e acordos de confidencialidade.
5. **Abra uma conversa nova para cada condição**, para que uma não contamine a outra.

## Passos

**Rodada A (controle).** Envie o PDF e escreva: “Resuma este documento.”

**Rodada B (tratamento).** Em outra conversa, envie:

> Resuma o relatório anexo para um gestor sem tempo. Entregue: (1) a conclusão principal em duas frases, (2) cinco achados-chave, cada um com número da página e uma citação literal de menos de 15 palavras, (3) as limitações e ressalvas que os autores mencionam, (4) decisões ou ações que o relatório recomenda. Se algo não estiver no documento, escreva “não informado”. Não acrescente informação externa.

Por que cada parte existe: público e tamanho mantêm o foco; página e citação tornam cada afirmação pesquisável; a linha das ressalvas combate o hábito de cortar o que incomoda; e “não informado” dá ao modelo uma saída segura em vez de inventar. Para montar pedidos assim, veja [como escrever melhores prompts](@guide:prompts).

**Audite as duas respostas.** Copie as citações da Rodada B para um arquivo de texto, uma por linha, e confira com o script abaixo. Depois faça a auditoria de dez minutos nas duas rodadas:

| Verificação | Como fazer |
| --- | --- |
| Números | Confira cada valor, percentual e data no original |
| Direção | Confirme palavras como aumento, queda, mais, menos |
| Nomes e termos | Veja se pessoas, lugares e termos técnicos estão corretos |
| O que faltou | Passe os olhos no sumário e pergunte “o que não está no resumo?” |
| Conclusão | Leia a conclusão dos próprios autores e compare |

Por fim, em cada conversa pergunte: “Liste tudo no documento que contradiz ou limita as conclusões do seu resumo.” Isso costuma trazer à tona ressalvas que foram cortadas.

## O script de conferência de citações

É um esboço: teste primeiro com um PDF e uma citação que você sabe estar certa. Precisa de PDF com texto e do pacote `pypdf` (`pip install pypdf`). Ele só prova que a citação existe no arquivo, não que ela sustenta a afirmação.

```python
# conferir_citacoes.py  -  uso: python conferir_citacoes.py relatorio.pdf citacoes.txt
# citacoes.txt: uma citação por linha, copiada da resposta da IA
import re, sys
from pypdf import PdfReader

def norm(t):  # ignora maiúsculas, hifenização e espaços
    return re.sub(r"\s+", " ", t.replace("-\n", "")).lower().strip()

paginas = [norm(p.extract_text() or "") for p in PdfReader(sys.argv[1]).pages]
for q in open(sys.argv[2], encoding="utf-8"):
    q = norm(q)
    if not q:
        continue
    achou = [i + 1 for i, p in enumerate(paginas) if q in p]
    print(("ACHOU p." + ",".join(map(str, achou))) if achou else "NAO ACHOU", "|", q[:60])
```

## Como ler o resultado

- **ACHOU na página citada e a citação sustenta a afirmação:** bom, mantenha.
- **ACHOU, mas a citação não sustenta a afirmação:** o resumo distorceu. Conte como erro.
- **ACHOU em página diferente da citada:** citação descuidada. Corrija o número.
- **NAO ACHOU:** paráfrase ou invenção. Confira à mão e retire a afirmação até confirmar.
- **Tudo NAO ACHOU num arquivo escaneado:** o PDF não tem camada de texto e o script não ajuda; é preciso OCR ou um serviço que leia imagens.

Uma ferramenta ancorada nas suas fontes facilita o rastreio. O [NotebookLM](https://notebooklm.google/) deixa você enviar PDFs e conversar com eles com citações no próprio texto. Mesmo assim, abra o trecho citado: citação é um ponteiro, não uma garantia. Para entender por que respostas baseadas nos seus documentos ajudam, leia sobre [RAG](@guide:rag).

## Sua tabela de resultados

Preencha você mesmo. Deixamos em branco de propósito: os números precisam vir do seu documento e da sua ferramenta.

| Medida | Rodada A (simples) | Rodada B (citação + página) |
| --- | --- | --- |
| Afirmações centrais conferidas | | |
| Números ou direções errados | | |
| Ressalvas perdidas encontradas | | |
| Citações NAO ACHOU | n/a | |
| Minutos gastos na auditoria | | |
| Eu enviaria este resumo? (sim/não) | | |

Se a Rodada B mostrar menos afirmações erradas ou permitir achá-las mais rápido, a hipótese se sustenta para aquele documento. Um PDF é um único ponto: repita com um segundo documento de outro tipo antes de generalizar.

## Para se aprofundar: documentos longos e armadilhas

Em arquivos longos, divida em seções, resuma cada uma e depois resuma os resumos. Há menos meios ignorados, mas os erros se acumulam e as ressalvas somem em silêncio, então mantenha as citações em cada etapa. Entradas muito grandes pressionam a memória de trabalho do modelo, assunto da explicação sobre [janela de contexto](@guide:context).

| Situação | Abordagem | Custo |
| --- | --- | --- |
| Até cerca de 30 páginas, PDF com texto | Uma passada com citações e páginas | Rápido, mas ainda exige amostragem |
| Relatório longo | Seção a seção, depois juntar | Mais etapas; guarde as citações de cada uma |
| Várias fontes, com citações | Ferramenta ancorada nas fontes | Rastreio mais fácil; você ainda abre o trecho |
| Contrato, bula ou texto regulado | Resumo só para preparar perguntas | Quem decide é um humano qualificado |

Uma estimativa de tempo, com nossas próprias suposições e não medições: se o resumo tem 8 afirmações centrais e cada conferência leva cerca de 1 minuto, a verificação custa uns 8 minutos. Se isso for mais do que ler a seção relevante, pule o resumo daquele trecho.

Armadilhas da prática: números em tabelas e gráficos são os que mais erram; percentuais sem a base se confundem; e o texto enviado pode conter instruções dirigidas ao modelo, então não dê a uma ferramenta de resumo o poder de enviar ou apagar coisas. Ajuste o pedido ao documento: para artigos científicos, peça pergunta, método, amostra, achados e limitações; para relatórios financeiros, números exatamente como escritos, com unidade e período; para transcrições, decisões, tarefas e pendências. Opções sem custo estão no guia de [ferramentas de IA grátis](@guide:free-workflow).

**Quando isto não se aplica:** Se o documento é curto, leia. Se um resumo errado pode causar dano, como em texto médico ou jurídico, use a IA só para localizar trechos que você mesmo vai ler. Se o documento é confidencial e o serviço não está aprovado pela sua organização, nenhum método compensa o risco de enviá-lo. A recomendação final do resumo, escreva você mesmo: decidir é tarefa humana.

Antes de compartilhar qualquer resumo feito com IA, passe-o pelo [checklist de checagem de fatos em IA](@res:hallucination) para verificar cada número e afirmação.

## Principais pontos

- Resumo rápido não é resumo confiável; a verificação é o trabalho de verdade.
- Prepare o arquivo: texto legível, limites respeitados, dados sensíveis removidos.
- Peça público, estrutura, número de página e “não informado” para o que faltar.
- Exija uma citação curta para cada afirmação central e procure-a no PDF.
- Confira números, palavras de direção, nomes e o que ficou de fora.
- Rode o experimento no seu documento e anote os seus resultados.

## Perguntas frequentes

### A IA resume PDF com precisão?

Ela produz um bom rascunho, mas a precisão varia com a ferramenta, o documento e o pedido. Números, ressalvas e tabelas são os pontos fracos. Peça páginas e citações e confira as afirmações centrais no original.

### Qual é o melhor pedido para resumir um PDF?

Um bom pedido diz quem vai ler, qual estrutura você quer, manda escrever “não informado” quando faltar informação e pede número de página. Acrescentar “não use informação externa” reduz invenções. Adapte as seções ao tipo de documento.

### É seguro enviar documentos confidenciais para uma ferramenta de IA?

Não automaticamente. Leia os termos de privacidade e tratamento de dados, retire detalhes sensíveis e siga a política da sua organização. Se o documento precisa continuar privado, veja se existe uma ferramenta interna aprovada.

### Por que a IA deixa partes de fora num PDF longo?

Documentos longos podem exceder ou pressionar a memória de trabalho do modelo, e páginas escaneadas ou tabelas complexas podem ser mal lidas. Dividir o arquivo em seções e resumir cada uma separadamente costuma dar melhor cobertura.

### Como conferir rápido um resumo feito por IA?

Peça uma citação curta para cada ponto, procure essas citações no PDF e verifique todo número e palavra de direção. Depois leia a conclusão dos autores e peça ao assistente que liste o que limita ou contradiz o resumo.

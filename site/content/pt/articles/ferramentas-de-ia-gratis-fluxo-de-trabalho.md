---
id: free-workflow
title: Fluxo com IA grátis: checklist para cada projeto
description: Um fluxo prático e sem custo que encadeia ferramentas de IA grátis para pesquisar, escrever, revisar e criar imagens, respeitando os limites.
date: 2026-11-25
order: 8
resource: free-workflow
value: Um modelo de registro de limites e uma regra de pagar ou alternar, com base nas páginas atuais de limites e de controle de dados dos próprios fornecedores.
verified: 2026-12-06
sources: Gemini Notebook (NotebookLM) usage limits|https://support.google.com/notebooklm/answer/17670842;;Gemini Notebook (NotebookLM) plans|https://support.google.com/notebooklm/answer/16213268;;OpenAI, Data controls in ChatGPT|https://help.openai.com/en/articles/7730893-data-controls-faq;;NIST AI Risk Management Framework|https://www.nist.gov/itl/ai-risk-management-framework
related: prompts, tokens, rag
seo_title: Ferramentas de IA grátis: fluxo para pesquisar e criar
format: checklist
opening: command-or-code
---

```
Ferramenta | Etapa | Tipo de limite | Renovação | Treina com meus dados? | Uso comercial? | URL da fonte | Data da checagem
```

Essa linha única é o hábito mais útil deste guia: um **registro de limites**, com uma linha por ferramenta gratuita. Os planos gratuitos mudam o tempo todo, então a habilidade que dura é conferi-los rápido, e não decorar números. Abaixo está o workflow inteiro como uma lista para marcar em cada projeto: planejar, pesquisar, redigir, revisar, criar imagens e publicar. De propósito, não citamos limites exatos: abra a página de cada fornecedor e anote o que ela diz hoje.

## Preparação: antes de começar qualquer projeto

- [ ] Crie o registro de limites (acima) em um arquivo de texto simples que seja seu, para que as anotações possam passar de uma ferramenta a outra.
- [ ] Para cada ferramenta que pretende usar, preencha a linha com a página oficial, não com um blog.
- [ ] Reconfira qualquer linha com mais de um mês antes de depender dela.
- [ ] Desative o treinamento ou o histórico onde a ferramenta permitir (veja o grupo de privacidade abaixo).
- [ ] Decida qual ferramenta serve para qual etapa, deixando o modelo mais potente para o passo difícil.

## Etapas 1 e 2: planejar e pesquisar

- [ ] Escreva quatro linhas com as suas palavras: objetivo, público, formato e restrições (tamanho, prazo, tom).
- [ ] Cole-as em um assistente geral e peça um roteiro e as perguntas que ele precisa que você responda. Use os hábitos do nosso [guia de prompts](@guide:prompts): objetivo claro, contexto e formato.
- [ ] Carregue fontes confiáveis em uma ferramenta de pesquisa baseada em documentos, como o NotebookLM do Google. É a ideia do [RAG](@guide:rag) embalada como produto.
- [ ] Peça resumos, comparações e citações **com a localização**, e então abra as localizações.
- [ ] Prefira fontes primárias: documentação oficial, artigos científicos, comunicados das empresas.
- [ ] Trate qualquer estatística sem fonte como não verificada e não a publique. O [NIST AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework) é uma boa referência primária para pensar em risco de IA.
- [ ] Anote a data em que você conferiu cada fato que muda rápido.

## Etapas 3 e 4: redigir e revisar

- [ ] Entregue ao assistente o roteiro, as suas notas e o público, e peça uma seção por vez. Pedidos curtos e específicos gastam menos [tokens](@guide:tokens).
- [ ] Cole um trecho curto de um texto seu e peça que ele imite o tom.
- [ ] Se bater no limite, troque de ferramenta na seção seguinte ou espere a renovação.
- [ ] Inverta os papéis na revisão: use o assistente como editor, não como autor. Peça que liste afirmações que precisam de fonte, encontre frases com mais de 25 palavras, aponte jargão e confira nomes, datas e números.
- [ ] Leia o texto em voz alta e corrija o que soar estranho.
- [ ] Rode um corretor ortográfico e gramatical comum.

## Etapas 5 e 6: imagens e publicação

- [ ] Verifique a licença e os termos de uso comercial das imagens geradas ou de modelos.
- [ ] Coloque texto alternativo nas imagens importantes.
- [ ] Não gere imagens enganosas de pessoas reais.
- [ ] Informe quando a mídia foi gerada por IA, se a plataforma exigir ou se o leitor razoavelmente quiser saber.
- [ ] Confira fatos e números nas fontes e garanta que nenhuma informação privada ou confidencial foi incluída.
- [ ] Clique em todos os links e confirme que os avisos (uso de IA, links de afiliado) estão presentes.
- [ ] Peça a uma pessoa, de preferência não só o autor, que leia o texto.
- [ ] Depois de publicar, anote o que os leitores perguntaram ou entenderam mal e leve isso ao próximo plano.

## Como fazer o limite grátis render

- [ ] Use a menor ferramenta que dá conta do serviço.
- [ ] Abra conversas novas para tarefas novas, para o contexto antigo não se acumular (veja o guia da [janela de contexto](@guide:context)).
- [ ] Agrupe as perguntas em uma única mensagem bem estruturada.
- [ ] Limite a resposta: “cinco tópicos” ou “até 150 palavras”.
- [ ] Mantenha uma biblioteca de prompts com modelos que já funcionaram.
- [ ] Programe as tarefas pesadas em torno das renovações da cota.

## Grupo da privacidade

- [ ] Leia as configurações de privacidade de cada ferramenta gratuita. Serviços grátis podem tratar os dados de forma diferente dos planos pagos ou empresariais.
- [ ] Nunca cole senhas, listas de clientes, resultados financeiros ainda não divulgados ou outro material confidencial em uma ferramenta que você não avaliou.
- [ ] Use o [checklist de privacidade](@guide:ai-privacy-checklist) para o passo a passo completo das configurações.

## Para se aprofundar: o que dizem as fontes primárias e quando pagar

**Conferido em 2026-12-06.** As páginas de ajuda do Google agora chamam o NotebookLM de “Gemini Notebook”. A [página de limites de uso](https://support.google.com/notebooklm/answer/17670842) não dá um número fixo para o plano gratuito “standard”, diz que a cota é renovada a cada 5 horas até um limite semanal e avisa que os limites podem mudar. A [página de planos](https://support.google.com/notebooklm/answer/16213268) lista 100 cadernos por usuário e 50 fontes por caderno sem um plano. A [página de controle de dados](https://help.openai.com/en/articles/7730893-data-controls-faq) da OpenAI diz que a opção “Improve the model for everyone” vem ativada por padrão em contas pessoais e pode ser desligada sem perder o histórico, e descreve o compartilhamento de dados como ativado por padrão nos workspaces pessoais do ChatGPT Free, Plus e Pro. Para uma comparação produto a produto, veja as [melhores ferramentas de IA grátis](@guide:best-free-ai-tools).

**Regra de decisão: quando pagar.** Pague só se as três condições forem verdadeiras: o mesmo limite o bloqueia pelo menos uma vez por semana, a tarefa rende ou economiza dinheiro e nenhuma alternativa gratuita cobre aquela etapa. Caso contrário, alterne as ferramentas por etapa. O custo dessa escolha: alternar consome tempo de copiar e colar, e as suas anotações precisam morar em um arquivo simples que seja seu.

**Armadilhas**

- Confiar no limite citado por um blog: números ficam velhos em semanas.
- Os botões de feedback podem mudar o que pode ser usado para treinamento em alguns serviços. Leia a página de configurações, não só o nome do interruptor.
- Misturar material de clientes em uma conta gratuita de consumidor.
- Publicar um número que o assistente gerou sem abrir a fonte dele.

**Quando isto não se aplica:** Se você trabalha com uma conta de empresa ou de escola, os termos e os controles de dados da organização substituem as regras de consumidor acima. Pergunte ao administrador. Equipes que precisam de trilha de auditoria ou de limites garantidos devem olhar os planos empresariais.

Baixe o checklist gratuito do workflow logo abaixo (@res:free-workflow) e reutilize em cada projeto.

## Principais pontos

- Encadeie as ferramentas por etapa: planejar, pesquisar, redigir, revisar, imagens e publicar.
- Mantenha um registro de limites preenchido com páginas oficiais e reconferido todo mês.
- Trate a IA como ajuda de redação e revisão, não como fonte da verdade.
- Pague por um gargalo comprovado, não por todas as ferramentas.
- Proteja a privacidade e informe o uso de IA quando for adequado.

## Fontes

**Última conferência: 2026-12-06.**

- [Limites de uso do Gemini Notebook (NotebookLM)](https://support.google.com/notebooklm/answer/17670842)
- [Planos do Gemini Notebook (NotebookLM)](https://support.google.com/notebooklm/answer/16213268)
- [OpenAI, Controles de dados no ChatGPT](https://help.openai.com/en/articles/7730893-data-controls-faq)
- [NIST AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework)

## Perguntas frequentes

### Qual é a melhor ferramenta de IA grátis?

Não existe uma única melhor. Cada assistente é mais forte em certas tarefas, e os planos gratuitos e os modelos mudam com frequência. Teste duas ou três nas suas próprias tarefas e fique com as que combinam com você.

### Posso usar conteúdo gerado por IA comercialmente?

Muitas vezes sim, mas depende dos termos de cada ferramenta, da lei do seu país e da plataforma em que você publica. Leia os termos de licença e informe o uso de IA quando for exigido.

### Como evito fatos errados?

Peça fontes, abra todas, cruze com documentos primários e nunca publique estatísticas não verificadas. Modelos podem soar confiantes mesmo quando estão errados.

### Os planos gratuitos protegem os meus dados?

Não necessariamente. Os termos variam. Confira as configurações de privacidade e evite colar material confidencial.

### E se o uso gratuito acabar no meio do projeto?

Salve as suas anotações em um arquivo simples, troque para outra ferramenta na etapa seguinte ou espere a renovação. Planejar em etapas torna isso fácil.

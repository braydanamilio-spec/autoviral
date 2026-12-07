---
id: ai-resume-builder
title: Criar currículo com IA: 7 erros que o tornam falso
description: Como criar currículo com IA de forma honesta: reescreva para recrutadores e softwares de triagem entenderem, sem habilidades ou fatos inventados.
date: 2026-12-21
publish_at: 2026-12-21T12:00
order: 107
category: workflows
tags: currículo com IA|busca de emprego|escrita de currículo
tagkeys: resume-builder|job-search|cv-writing
flow: Reunir os fatos>Colar a vaga>Reescrever>Checar os fatos>Formatar e exportar
glance: Tempo=cerca de uma noite|Custo=os planos gratuitos bastam|Risco=habilidades e datas inventadas
anchors: criar currículo com IA|escritor de currículo com IA|reescrever o currículo com IA|ferramentas de IA para currículo|currículo compatível com ATS
sources: Responsible AI in Recruitment (Governo do Reino Unido)|https://www.gov.uk/government/publications/responsible-ai-in-recruitment-guide/responsible-ai-in-recruitment;;ICO: decisões automatizadas e criação de perfis no recrutamento|https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/employment/recruitment-and-selection/automated-decision-making-and-profiling-for-recruitment-and-selection;;Santa Clara University Career Center: erros comuns de formatação para ATS|https://www.scu.edu/careercenter/toolkit/job-scan-common-ats-resume-formatting-mistakes/;;Documentação de prompting da Anthropic|https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices
related: prompts, hallucination, ai-interview-practice, prompt-engineering-guide, best-free-ai-tools
level: Iniciante
verified: 2026-12-02
value: Um fluxo de auditoria de afirmações para currículos editados com IA (registro de evidências, marcadores [NUMBER?], prompt de segunda passagem contra afirmações sem respaldo) e uma tabela para decidir entre adaptar ou manter um currículo mestre.
format: mistakes
opening: command-or-code
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

```text
Reescreva meu currículo. Deixe incrível.
```

Esse prompt de uma linha é o primeiro erro mais comum, e explica a maior parte dos outros. Um modelo sem fatos e sem regras vai descrever o candidato que soa melhor, e esse candidato pode ter “liderado uma equipe de doze” e “dominado Kubernetes” quando você não fez nenhuma das duas coisas. As ferramentas para **criar currículo com IA** não são máquinas da verdade. São editores que preveem um texto fluente a partir do que você entrega a elas.

Esta página está organizada como uma lista de erros que as pessoas cometem, cada um com o que acontece, por que acontece e como corrigir. Corrija-os em ordem e você terá um currículo que um recrutador e uma ferramenta de triagem conseguem ler, e que você consegue defender linha por linha numa entrevista. O mesmo conselho vale se você chama de currículo ou CV, e se usa um chatbot gratuito ou um construtor dedicado.

## Onde a IA ajuda no currículo e onde atrapalha

A maioria das ferramentas, desde chatbots gerais como ChatGPT, Claude e Gemini até sites dedicados com modelos e botão de download, faz o mesmo trabalho por baixo dos panos. Elas completam textos. Isso as torna boas para enxugar frases longas, transformar uma lista de tarefas em frases de conquistas, ajustar sua redação a uma vaga e apontar inconsistências. Também as torna arriscadas, porque podem inventar números, cargos e ferramentas, disfarçar lacunas de emprego com datas falsas e reutilizar as frases genéricas que todos os outros candidatos também usam.

Nosso guia sobre [alucinações de IA](@guide:hallucination) explica por que um modelo afirma coisas falsas com confiança. Num currículo, uma alucinação não é um deslize engraçado. Pode custar uma proposta de emprego, ou o próprio emprego mais tarde, se for descoberta.

## Erros na entrada

### Erro 1: não dar à IA nada para trabalhar

**O que acontece:** você cola um currículo antigo e magro e pede melhorias, então o modelo preenche as lacunas com enchimento plausível.
**Por quê:** um modelo de linguagem precisa produzir algo, e sem fatos o texto mais provável é o genérico.
**Correção:** antes de abrir qualquer ferramenta, escreva um documento simples chamado “fatos de origem”. Ele reúne, para cada emprego, a empresa, seu cargo, o mês de início e de fim e aquilo pelo que você respondia. Inclua resultados que você consiga comprovar, ferramentas divididas em “todo dia”, “às vezes” e “só um pouco”, e a formação com datas. Marque com ponto de interrogação tudo de que você não tem certeza. Se não sabe um número, deixe de fora ou vá procurá-lo num relatório ou painel antigo. Uma frase verossímil sem número vale mais que uma invenção com cara de precisão.

### Erro 2: pular a descrição da vaga

**O que acontece:** a reescrita soa polida, mas não usa nada da linguagem do empregador, então um recrutador cansado ou uma busca por palavras-chave não encontra nada que bata.
**Por quê:** se a vaga diz “gestão de stakeholders” e seu currículo diz “lidar com pessoas”, você pode estar descrevendo a mesma habilidade com outras palavras.
**Correção:** cole a vaga num chat novo e peça só uma lista, sem reescrever nada ainda:

```text
Esta é uma vaga de emprego. Liste (1) os requisitos obrigatórios,
(2) os diferenciais, (3) as palavras-chave e expressões exatas usadas.
Não reescreva nada ainda.
```

Depois, é você quem decide quais itens são verdadeiros no seu caso. Usar as palavras do empregador para coisas que você realmente fez é tradução. Usá-las para coisas que você não fez é invenção.

### Erro 3: reescrever o currículo inteiro de uma vez

**O que acontece:** detalhes de um emprego vazam para outro, e você não sabe de onde veio cada linha.
**Por quê:** um prompt longo com muitos cargos dá ao modelo mais espaço para misturar e suavizar.
**Correção:** reescreva um cargo por vez. Dê ao modelo os fatos de origem daquele emprego, a lista de palavras-chave e regras rígidas: “Você é um editor. Você não acrescenta fatos. Use apenas as informações que eu forneci. Se faltar um número, escreva [NUMBER?] em vez de adivinhar. Comece cada tópico com um verbo forte, no máximo 20 palavras. Entregue de 4 a 6 tópicos e liste tudo de que você não teve certeza.” Nosso [guia para escrever prompts](@guide:prompts) explica por que regras vencem pedidos vagos, e o [guia de engenharia de prompts](@guide:prompt-engineering-guide) vai mais fundo. O marcador é a parte mais útil: cada [NUMBER?] indica um ponto onde o modelo queria inventar algo, então você pode informar um número real ou cortar a afirmação.

## Erros na saída

### Erro 4: confiar no rascunho sem checar os fatos

**O que acontece:** promoções silenciosas passam despercebidas. É o passo que as pessoas pulam, e é o que protege você.
**Por quê:** os verbos vão subindo de nível porque verbos mais fortes soam melhor.
**Correção:** coloque o rascunho ao lado dos fatos de origem e marque cada tópico como verde, amarelo ou vermelho. Verde bate exatamente com os fatos, então mantenha. Amarelo é mais forte ou mais vago que a verdade, então suavize o verbo ou acrescente o detalhe real. Vermelho não está nos seus fatos, então apague. Confira também datas, cargos, tamanho de equipes e nomes de ferramentas. Nosso [checklist de checagem de fatos](@res:hallucination) é uma forma imprimível de fazer isso. Um amarelo típico é assim:

```diff
- Liderei uma equipe de doze pessoas para entregar a migração
+ Ajudei a equipe de doze pessoas a entregar a migração (minha parte: conferência de dados)
- Dominei Kubernetes
+ Usei Kubernetes em implantações, algumas vezes por mês
```

As mentiras silenciosas comuns são “ajudei em” virando “liderei”, “usei” virando “dominei” e “participei” virando “gerenciei”.

### Erro 5: ignorar como o software lê o arquivo

**O que acontece:** um layout bonito perde conteúdo quando um sistema de rastreamento de candidatos, ou ATS, faz a leitura.
**Por quê:** os sistemas variam de empresa para empresa, e ninguém de fora pode prometer como qualquer um deles pontua você, então trate as dicas como forma de evitar falhas, não como fórmula mágica.
**Correção:** comece pelas orientações de centros de carreira. O [centro de carreiras da Santa Clara University](https://www.scu.edu/careercenter/toolkit/job-scan-common-ats-resume-formatting-mistakes/) alerta que cabeçalhos, rodapés e tabelas podem não ser lidos corretamente e pede formatos de data consistentes. Outras sugestões comuns, que essa página não necessariamente aborda, são um layout simples de uma coluna com títulos claros, nada essencial dentro de caixas de texto ou imagens e um arquivo baseado em texto feito num processador de texto. Um autoteste rápido é salvar o currículo como texto puro e ler. Se a ordem ficar embaralhada ou algum conteúdo sumir, um analisador também pode ter dificuldade. Ignore dicas de esconder texto branco cheio de palavras-chave; elas não são confiáveis e fazem o leitor humano desconfiar de você.

### Erro 6: perder a própria voz

**O que acontece:** o resumo parece um folheto, com expressões como “profissional orientado a resultados” que os gestores veem em muitos currículos.
**Por quê:** o modelo recorre à formulação mais comum.
**Correção:** leia o resumo em voz alta. Se soar como propaganda, reescreva de forma simples: o que você faz e para quem. Peça três opções e combine as partes de que mais gostar, ou cole dois parágrafos que você escreveu naturalmente e peça ao modelo para seguir esse tom. Você continua sendo o autor; a ferramenta é o editor.

### Erro 7: enviar tudo sem pensar em privacidade nem em justiça

**O que acontece:** seu endereço, telefone e histórico profissional vão para um site cuja política de dados você nunca leu.
**Por quê:** construtores dedicados são fáceis de começar a usar e a página de privacidade é fácil de pular.
**Correção:** leia a política, retire dados que não são necessários na fase de rascunho e veja nosso guia sobre [como usar IA com segurança](@guide:safety). Quanto à justiça, empregadores usam cada vez mais ferramentas automatizadas para triar candidaturas. O órgão britânico de proteção de dados (Information Commissioner's Office, ICO) publica [orientações sobre decisões automatizadas no recrutamento](https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/employment/recruitment-and-selection/automated-decision-making-and-profiling-for-recruitment-and-selection) (a página informa que está em revisão após uma mudança de lei em 2025, então confira a situação), e o governo do Reino Unido publicou [Responsible AI in Recruitment](https://www.gov.uk/government/publications/responsible-ai-in-recruitment-guide/responsible-ai-in-recruitment), que discute riscos de viés. As regras mudam de país para país, então consulte as de onde você mora se achar que uma decisão automatizada afetou sua candidatura.

## Para se aprofundar: uma trilha de auditoria para cada afirmação

A passagem verde-amarelo-vermelho basta para uma noite. Se você se candidata a muitas vagas, precisa de algo mais robusto, porque cada versão adaptada é mais uma chance de uma pequena mentira entrar.

**Mantenha um registro de evidências.** Um arquivo, uma linha por afirmação: o texto do tópico, a fonte real (um relatório antigo, uma avaliação de desempenho, um repositório, um colega que possa confirmar) e uma nota de confiança. Tópico sem linha de fonte não sai de casa. Quando um recrutador perguntar “como você mediu isso?”, o registro é sua resposta.

**Rode um prompt de auditoria em segunda passagem.** Depois da reescrita, abra um chat novo e cole só os fatos e os tópicos finais:

```text
Você é um checador de fatos rigoroso, não um editor.
FATOS: <cole os fatos de origem>
TÓPICOS DO RASCUNHO: <cole os tópicos finais>
Para cada tópico, responda SUPPORTED, STRETCHED ou UNSUPPORTED e cite o fato em que se baseia.
Não reescreva nada. Se nenhum fato o sustentar, diga UNSUPPORTED.
```

Trate isso como um teste rápido, não como prova. Um modelo conferindo outro pode deixar passar promoções sutis, então sua própria leitura continua sendo o filtro final.

**Currículo mestre ou currículo adaptado?**

| Situação | Melhor escolha | Por quê |
| --- | --- | --- |
| Candidatura a um só tipo de cargo | Um currículo mestre, com ajustes leves | Menos versões, menos erros para acompanhar |
| Cargos que valorizam habilidades diferentes | Resumo e habilidades adaptados, mesmos fatos | A redação muda, os fatos não |
| Centenas de candidaturas | Currículo mestre mais uma breve carta adaptada | Reescritas completas não escalam e convidam a erros |

Outros modos de falha: excesso de palavras-chave que deixa os tópicos ilegíveis, datas “suavizadas” para esconder uma lacuna, listas de ferramentas que misturam uso diário com um único tutorial e todos os tópicos começando com o mesmo verbo porque o prompt mandou. Além disso, uma afirmação inflada é fácil de testar numa entrevista ou numa triagem técnica.

**Quando isto não se aplica:** Currículos acadêmicos, candidaturas médicas, jurídicas e para o serviço público, e qualquer país ou setor com formatos fixos e credenciais verificadas seguem regras próprias, e alguns exigem formulários específicos. Indicações e redes pessoais também mudam o cenário, porque uma pessoa lê seu currículo primeiro. Nesses casos, use a IA só para revisão e siga o modelo oficial.

## Experimente com um prompt reutilizável

Você não precisa inventar esses prompts do zero. Pegue nossa folha gratuita de modelos de prompt, que inclui um prompt no estilo editor com a regra “não acrescente fatos” que você pode adaptar. Baixe a [folha de modelos de prompt](@res:prompts), cole seus fatos de origem e trabalhe um cargo por vez. Se estiver comparando ferramentas para rodá-lo, nossa lista das [melhores ferramentas de IA grátis](@guide:best-free-ai-tools) é um bom começo, e se depois quiser automatizar tarefas repetitivas da busca de emprego, o [tutorial de n8n para iniciantes](@guide:n8n-tutorial-beginners) mostra como se monta um workflow simples.

## Principais pontos

- Ao criar currículo com IA, ela funciona melhor como editora de fatos que você fornece, não como autora de fatos novos.
- Comece com um documento de “fatos de origem” e proíba o modelo de usar qualquer coisa fora dele.
- Use marcadores como [NUMBER?] para que cada chute fique visível e verificável.
- Marque cada linha como verde, amarela ou vermelha e apague o que não puder comprovar.
- Use formatação simples e as palavras do empregador para habilidades que você realmente tem; nenhuma ferramenta garante como um sistema de triagem específico vai tratar seu currículo.

## Perguntas frequentes

### Tudo bem criar currículo com IA?

Sim, desde que o documento final seja exato e você consiga explicar cada linha numa entrevista. Usar IA para melhorar a redação é parecido com pedir a um amigo que revise. Usá-la para inventar experiência é desonesto, e é a parte que pode se voltar contra você.

### Um ATS vai rejeitar meu currículo escrito com IA?

Não há evidência confiável de que os sistemas rejeitem automaticamente um texto só porque uma IA ajudou a escrevê-lo, e os sistemas variam conforme o empregador. Os problemas costumam vir de formatação bagunçada ou da falta de termos relevantes. Mantenha o layout simples e o conteúdo verdadeiro e específico.

### Qual IA é melhor para escrever um currículo?

Vários assistentes gerais, como ChatGPT, Claude e Gemini, dão conta do trabalho, e construtores dedicados acrescentam modelos e exportação. Recursos e limites gratuitos mudam com frequência, então teste a versão grátis de um ou dois e compare como respeitam sua regra de “não acrescente fatos”.

### Devo colocar no currículo palavras-chave da vaga?

Sim, quando descreverem coisas que você realmente fez. Espelhe a redação da vaga nos seus tópicos e na seção de habilidades. Não cole a vaga inteira nem esconda palavras-chave em texto branco, porque é fácil de perceber e parece desonesto.

### É seguro enviar meu currículo para uma ferramenta de IA?

Depende da ferramenta. Um currículo contém dados pessoais, então leia antes as configurações de privacidade e dados do provedor, retire o que não precisa compartilhar e considere deixar de fora o endereço completo e o telefone na fase de rascunho. Você pode recolocá-los no documento final.

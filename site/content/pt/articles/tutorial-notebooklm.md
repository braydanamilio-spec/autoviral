---
id: notebooklm-guide
title: Tutorial do NotebookLM: estude com seus próprios PDFs
description: Tutorial do NotebookLM para iniciantes: adicione PDFs e notas como fontes, faça perguntas com citações, crie guias e confira as respostas.
date: 2026-12-15
publish_at: 2026-12-15T12:00
order: 103
category: workflows
tags: NotebookLM|Pesquisa|Ferramentas grátis
tagkeys: notebooklm|research|free-tools
flow: Reúna as fontes>Envie para um caderno>Faça perguntas com citações>Gere material de estudo>Verifique as citações
glance: Ideal para=Perguntas sobre seus arquivos|Recurso central=Citações no texto|Atenção=Confira cada citação
anchors: tutorial do NotebookLM|NotebookLM|guia do NotebookLM|caderno baseado em fontes|conversar com seus PDFs
sources: Ajuda do NotebookLM|https://support.google.com/notebooklm/answer/16164461;;Google: o NotebookLM agora é Gemini Notebook|https://blog.google/innovation-and-ai/products/gemini-notebook/notebooklm-gemini-notebook/;;Google Workspace Updates: NotebookLM agora é Gemini Notebook|https://workspaceupdates.googleblog.com/2026/07/notebooklm-now-gemini-notebook.html
related: rag, context, hallucination, best-free-ai-tools
level: Iniciante
value: Um modelo de registro de afirmações e uma lista de falhas por desvio de citação que tornam as respostas baseadas em fontes verificáveis, não apenas citadas.
format: story-case
opening: definition-contrast
verified: 2026-12-02
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

O NotebookLM não é um chatbot que sabe coisas. É um leitor que só sabe o que você entrega a ele. Essa diferença decide como usá-lo, quanto confiar nele e o que ainda pode dar errado, e este **tutorial do NotebookLM** é construído em torno de um caso ilustrativo que mostra os três pontos.

Antes, uma observação sobre o nome. O Google anunciou em julho de 2026 que o NotebookLM passou a se chamar Gemini Notebook. Artigos, vídeos e algumas páginas de ajuda mais antigos ainda dizem NotebookLM, e este guia usa os dois nomes para a mesma família de produto.

## O que é e o que não é

A [página de ajuda](https://support.google.com/notebooklm/answer/16164461) do Google descreve como adicionar a um caderno fontes como PDFs, sites, vídeos do YouTube, arquivos de áudio, Documentos e Apresentações Google. As respostas do chat se baseiam nessas fontes e aparecem com citações no texto. Ou seja, é um caderno baseado em fontes, não um assistente geral que por acaso aceita arquivos.

A mudança de nome está na própria publicação do Google, [o NotebookLM agora é Gemini Notebook](https://blog.google/innovation-and-ai/products/gemini-notebook/notebooklm-gemini-notebook/), e em uma [nota do Workspace Updates](https://workspaceupdates.googleblog.com/2026/07/notebooklm-now-gemini-notebook.html) que diz que cadernos compartilhados e links existentes continuam funcionando. Menus, planos e disponibilidade variam por conta e região. Trate qualquer lista de passos, inclusive a nossa, como um padrão e siga o que aparece na sua tela.

O mecanismo por baixo é a recuperação: encontrar trechos nos seus arquivos e responder a partir deles. Nosso [guia de RAG](@guide:rag) explica a ideia, e o [guia de janela de contexto](@guide:context) explica por que um modelo não consegue simplesmente ler texto ilimitado de uma vez.

## Caso ilustrativo: doze PDFs e uma revisão de literatura

Este cenário é ilustrativo, não o relato de um teste real. Uma estudante tem doze arquivos para uma revisão de literatura: três artigos científicos, um relatório de políticas, slides de aula e várias apostilas escaneadas. Ela leu dois. Um chatbot geral não enxerga os arquivos, e percorrer outros dez atrás de uma estatística de que ela se lembra é demorado.

A história em linha do tempo:

```text
1. Crie um caderno só para esta revisão. Adicione os doze arquivos. Renomeie-os ("Pesquisa Smith 2023", não "scan_0034").
2. Pergunta ampla:  "Quais são os principais argumentos destas fontes e onde elas discordam?"
3. Resposta:        quatro temas, cada um com citações.
4. Clique na citação do tema 2. O trecho descreve uma visão CONTRÁRIA.
   -> a resposta exagerou o consenso.
5. Pergunte de novo: "Reescreva o tema 2 usando apenas fontes que o apoiam e liste as fontes que defendem o contrário."
6. Pergunte:        "Defina <termo-chave> em cada fonte. Cite as palavras exatas."
   -> dois autores usam o termo de formas diferentes. Isso vira um parágrafo da revisão.
7. Ela escreve a própria análise e cita as obras originais. A ferramenta disse onde ler; não escreveu o trabalho.
```

## O que o caso mostra

Três coisas valem para o seu próprio trabalho.

**A primeira resposta é um mapa, não uma conclusão.** O passo 4 é a lição inteira: uma citação ao lado de uma frase não prova a frase. Trate a primeira resposta como uma lista de lugares para ler.

**Restringir funciona melhor do que perguntar de novo.** O passo 5 mudou a instrução, não só as palavras. Pedir as fontes contrárias obriga a ferramenta a mostrar o que deixou de fora. Bons prompts para buscar evidências são assim:

- “Liste cada afirmação sobre X, com a fonte de cada uma.”
- “Compare como a Fonte A e a Fonte B definem Y. Cite as palavras exatas.”
- “O que este documento diz sobre Z? Se não diz, me avise.”

O último é o mais importante. Uma ferramenta baseada em fontes reduz o risco de fatos inventados, mas não o elimina. Para pedidos mais precisos, veja nosso [guia de engenharia de prompts](@guide:prompt-engineering-guide).

**O material gerado é rascunho.** A página de ajuda lista tipos de saída como guias de estudo, relatórios, resumos em áudio e mapas mentais, e páginas relacionadas tratam de flashcards e quizzes. A disponibilidade muda, então veja as opções dentro do seu caderno.

| Saída | Confira antes de confiar |
| --- | --- |
| Guia de estudo | Pontos ausentes ou distorcidos |
| Flashcards e quizzes | Perguntas erradas ou ambíguas |
| Resumo em áudio | Resumos falados podem apagar nuances |
| Relatório | Citações e datas |
| Mapa mental | Se as ligações entre ideias são reais |

## Onde o caso poderia ter dado errado

Se alguma destas situações valesse para a estudante, o mesmo fluxo falharia sem alarde.

- Uma fonte ausente, desatualizada ou errada gera respostas incompletas, desatualizadas ou erradas. A ferramenta não tem como saber que existe uma edição mais nova.
- Apostilas escaneadas com colunas, tabelas ou notas de rodapé podem ser mal extraídas. Confira por amostragem uma tabela com o PDF.
- Documentos confidenciais ou pessoais exigem checar a política antes. Leia os termos do Google e as regras da sua organização, e veja nosso guia de [como usar IA com segurança](@guide:safety).
- Trabalhos de curso têm regras próprias. Siga a política da sua escola; nosso guia de [ferramentas de IA para estudantes](@guide:ai-tools-for-students) trata disso.

Para alternativas e complementos grátis, veja as [melhores ferramentas de IA grátis](@guide:best-free-ai-tools). Se bater em um limite de fontes ou de tamanho de arquivo, consulte as páginas de ajuda atuais do Google, já que limites e recursos dos planos mudam.

## Para se aprofundar: registro de afirmações e desvio de citação

Nunca copie a saída da ferramenta direto para o seu trabalho. Registre cada afirmação que você realmente usar.

```text
| Afirmação (com minhas palavras) | Arquivo-fonte | Página / seção | Verificada abrindo o trecho? | Notas |
| ------------------------------- | ------------- | -------------- | ---------------------------- | ----- |
| <afirmação>                     | <arquivo>     | <p. 12>        | sim / não                    |       |
```

Um prompt que alimenta o registro:

```text
Liste as cinco afirmações mais importantes sobre <tema>. Para cada uma, informe: a afirmação em uma frase,
o nome da fonte e a frase exata que a sustenta. Se uma afirmação não tiver apoio direto, diga "sem apoio direto".
```

A falha a vigiar é o **desvio de citação**: o trecho citado está perto da afirmação, mas não a sustenta. Leia a frase, não só o número da página. A recuperação também tem um ponto cego: se o trecho certo nunca for recuperado, a resposta pode ignorá-lo sem avisar. Peça ao caderno que liste o que não conseguiu encontrar.

Qual ferramenta serve para cada situação:

| Situação | Melhor opção | Contrapartida |
| --- | --- | --- |
| Muitos arquivos, precisa de respostas com citação | Caderno baseado em fontes | Confira os limites atuais de fontes do plano |
| Um documento curto | Cole em qualquer assistente | Rápido, mas sem interface de citações |
| Fatos fora dos seus arquivos | Assistente geral mais conferência na web | Mais risco de detalhes inventados |
| Material confidencial | Nenhuma, até checar a política | Anonimize ou deixe de fora |

**Quando isto não se aplica:** Se as fontes são minúsculas, ou se você precisa de uma resposta que não está nelas, um caderno só atrapalha. E um registro de afirmações é exagero para leitura casual; use quando for citar, referenciar ou decidir com base no resultado.

Antes de confiar em qualquer resposta, passe pelo [checklist contra alucinações](@res:hallucination), que dá uma rotina simples para pegar afirmações confiantes, porém erradas.

## Principais pontos

- O NotebookLM, agora chamado Gemini Notebook, responde a partir das fontes que você adiciona e mostra citações no texto.
- Um caderno por assunto dá respostas mais claras do que uma pilha misturada de arquivos.
- Peça evidências e o que está faltando, depois abra as citações você mesmo.
- Guias de estudo, quizzes e resumos em áudio são rascunhos para conferir, não fatos prontos.
- Limites, recursos e nomes mudam, então use como referência as páginas de ajuda atuais do Google.

## Perguntas frequentes

### Para que serve o NotebookLM?

Serve para fazer perguntas, resumir e organizar seus próprios documentos, como PDFs, páginas da web e anotações. As respostas vêm das suas fontes e trazem citações. Estudantes, pesquisadores e profissionais o usam para entender grandes volumes de leitura mais rápido.

### NotebookLM e Gemini Notebook são a mesma coisa?

O Google anunciou em julho de 2026 que o NotebookLM passou a se chamar Gemini Notebook. Segundo a empresa, cadernos e links existentes continuam funcionando, e algumas páginas de ajuda e tutoriais ainda usam o nome antigo. Consulte as páginas atuais do Google para detalhes da sua conta.

### O NotebookLM é grátis?

A disponibilidade e os limites dependem do tipo de conta Google e mudam com o tempo, por isso não citamos números aqui. Consulte as páginas de ajuda atuais do Google e os detalhes do plano da sua conta para ver o que está incluído.

### O NotebookLM pode errar?

Pode. Basear-se em fontes reduz respostas inventadas, mas não elimina leituras erradas, falta de contexto ou erros de texto mal extraído. Abra as citações e compare com o documento original.

### Posso enviar documentos privados ou confidenciais?

Só se você tiver o direito de compartilhá-los e tiver lido os termos de privacidade do produto e as políticas da sua organização. Na dúvida, não envie o arquivo. Use material público ou anonimizado enquanto aprende a ferramenta.

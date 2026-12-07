# Portuguese (pt-BR) glossary and style rules (aistepguide.com)

Built 2026-12-07 from the real Brazilian Portuguese text, not from a wish list.

**Corpus:** `site/content/pt/articles/*.md` (85), `pages/*.md` (12), `resources/*.md` (10). The language code is `pt`; the variety is Brazilian Portuguese (pt-BR). Body prose is what `scripts/article_qa.py lang pt` lints: fenced code, inline code, URLs and link targets stripped, link *text* kept; front matter is only checked for English sentences. Counts are raw regex matches ("hits, files") on body prose; rerun before relying on an exact number. UI strings live in `site/strings.pt.json`.

How to use: write the **Preferred** form. A **Discouraged** variant is a QA warning. Product UI labels, plan names (Free, Plus, Pro), API parameter names and source titles stay as the vendor writes them. Keep established loanwords: token, prompt, API, agente, RAG, MCP, embedding, cache, chatbot, script, webhook, benchmark, fine-tuning, workflow, offline, app (tolerated). Plural takes a Portuguese -s: tokens, prompts, agentes, embeddings, scripts. Gender: **a** API, **o** cache, **o** prompt, **o** RAG, **o** LLM (0 deviations; "a API" 18).

---

## 1. Terms

| # | Concept | Preferred | Discouraged / forbidden (count) | Count of preferred | Example |
|---|---|---|---|---|---|
| 1 | agent | **agente**, **agente de IA** on first mention and in titles | agente IA, AI agent, agente de inteligência artificial (0, high-risk) | agente(s) 170 in 29 files, agente de IA 44 | Um agente de IA persegue um objetivo em vários passos. |
| 2 | token | **token**, pl. **tokens**; **tokens de entrada** / **de saída** | token de input/output, ficha (0, high-risk) | tokens 229 in 34 files | O passo n envia cerca de 3.000 tokens de entrada. |
| 3 | prompt | **prompt**, pl. **prompts** (o prompt); "instrução" for a plain instruction | a prompt (0) | prompt(s) 412, instruções 114 | Um bom prompt nomeia o papel, a tarefa e o formato. |
| 4 | system prompt | **prompt do sistema** | prompt de sistema (22 in 13 files), system prompt, instruções de sistema | prompt do sistema 5 | Coloque as regras fixas no prompt do sistema. |
| 5 | context window | **janela de contexto** | janela contextual, context window (0, high-risk) | 52 in 35 files | A janela de contexto é um limite, não uma meta. |
| 6 | hallucination | **alucinação(ões)** | none | 73 | As alucinações soam seguras. |
| 7 | LLM | **LLM**; first mention **modelo de linguagem** or **grande modelo de linguagem (LLM)** | none | LLM 60+, modelo de linguagem 19 | Um LLM prevê o próximo token. |
| 8 | AI | **IA** ("a IA"); "AI" only in names (Google AI Studio, AI Step Guide) | inteligência artificial spelled out (4, fine once as gloss) | IA 1.006 in 84 files | Usar IA com segurança. |
| 9 | generative AI / AI model | **IA generativa**, **modelo de IA** | modelo IA (0) | 11 / 15 | A IA generativa pode inventar fontes. |
| 10 | RAG | **RAG**; first mention **geração aumentada por recuperação (RAG)** | a RAG (0) | RAG 68 in 13 files | O RAG busca trechos antes de responder. |
| 11 | fine-tuning | **fine-tuning** (hyphen) | finetuning, fine tuning, afinamento (0, high-risk), ajuste fino (1) | 16 in 4 files | Teste o prompt antes de pensar em fine-tuning. |
| 12 | embedding | **embedding(s)** | incorporação, vetor de significado (0, high-risk) | 64 in 5 files | Cada trecho vira um embedding. |
| 13 | chunk | **trecho** (also **fragmento**) | chunk(s) (1 in prose, 6 more in a heading/glossary) | trecho(s) 114 | Meça se o trecho certo é recuperado. |
| 14 | vector database | **banco de dados vetorial** | banco vetorial (2) tolerated | 2 | Num protótipo você não precisa de um banco de dados vetorial. |
| 15 | workflow | **workflow(s)**; **fluxo de trabalho** only as a gloss on first mention | fluxo de trabalho as a plain noun (22 in 15 files), fluxo de automação (2) | workflow(s) 64 in 48 files | No n8n, um webhook inicia o workflow. |
| 16 | caching | **prompt caching** (feature), **cache** (noun, masculine, no accent) | cache de prompt(s) (7 in 6 files), Prompt Caching, prompt-caching, caché, cachê, memória cache (0) | prompt caching 15, cache 87 | Com prompt caching, a entrada repetida sai mais barata. |
| 17 | prompt injection | **prompt injection** (loanword, majority) | injeção de prompt(s) (13 in 8 files), injeção de instruções (0) | 37 in 9+ files | Trate texto externo como dado, não como ordem. |
| 18 | checklist | **checklist** (resource titles too) | lista de verificação/checagem/conferência/controle (5 in 5 files) | checklist(s) 124 in 69 files | A checklist cabe numa página. |
| 19 | cheat sheet | **guia rápido** | folha de referência (3), cheat sheet, cola (0) | guia rápido 10 | O guia rápido do Claude Code. |
| 20 | API key | **chave de API**, pl. **chaves de API**; "a chave" afterwards | chave API, API key, chave da API (1), chave de acesso à API (0) | 54 in 16 files | Uma chave por uso, nunca no repositório. |
| 21 | tool | **ferramenta**, **ferramenta de IA**; **uso de ferramentas**, **chamada de ferramenta** | tool (0), tool use (1), ferramenta IA (0) | ferramentas 751 in 100 files | Cada chamada de ferramenta reenvia o histórico. |
| 22 | function calling | **function calling** (no translation) | chamada de função (0) | 12 | O function calling deixa o modelo pedir uma ferramenta. |
| 23 | rate limit | **limite de requisições** (API); **limite de uso** (consumer plans) | rate limit (1), limite de taxa (3 in 3 files), limite de velocidade (0) | requisições 4+1, uso 11 | Respeite o Retry-After após um limite de requisições. |
| 24 | request | **requisição(ões)** (API), **pedido** for what a user asks the model | solicitação only in legal text (12) | requisições 70, pedidos 120 | Tente a requisição de novo com espera crescente. |
| 25 | input / output | **entrada** / **saída** | input / output as nouns (5, mostly code labels) | 142 / 167 | A saída custa mais que a entrada. |
| 26 | free plan | **plano gratuito**, **plano pago**; "grátis" for the adverb or in titles | plano grátis (9), nível gratuito (4), nível pago (2), camada gratuita, free tier (0) | plano gratuito 24, plano pago 10 | Conheça o preço real do plano gratuito. |
| 27 | free (adj.) | **gratuito/a** and **grátis** are both fine ("ferramentas grátis" 18, "ferramentas gratuitas" 5); never mix them inside one sentence | none flagged | grátis 198, gratuit* 146 | Ferramentas grátis para editar vídeo. |
| 28 | cost / price | **custo** (cost), **preço** (what a vendor charges) | none | custo(s) 57, preço 103 | O custo cresce a cada passo. |
| 29 | computer / phone | **computador**, **celular** (device), **telefone** (number, call), **dispositivos móveis** | smartphone, computadora, laptop (0), telemóvel (0, pt-PT) | computador 44, telefone 12, celular only in titles (39) | Funciona no seu computador, offline. |
| 30 | video | **vídeo** (with accent) | video, videos (0) | vídeo(s) 174 in 33 files | Comprima o vídeo sem perder qualidade. |
| 31 | email | **e-mail**, pl. **e-mails** (hyphen) | email, emails, mail (8 only in code or URLs; 0 in prose) | e-mail(s) 107 in 28 files | Redigir e-mails com IA. |
| 32 | privacy | **privacidade**; **dados pessoais** | informação pessoal tolerated | privacidade, dados pessoais | A privacidade não se compra. |
| 33 | app | **aplicativo** (formal), **app** (informal, tolerated) | aplicação for app (14, legal and developer contexts) tolerated | aplicativo 113, app 76 | Veja quem publicou o aplicativo. |
| 34 | settings | **configurações** (UI), **configuração** (system) | settings (12, UI names only) | configurações 97, configuração 60 | Abra as configurações da conta. |
| 35 | file / folder | **arquivo** / **pasta**, **diretório** for the Unix term | ficheiro (0, pt-PT) | arquivo(s) 573 | Guarde o arquivo original. |
| 36 | upload / download | **enviar** / **baixar**; download and upload tolerated as nouns | descarregar (2, pt-PT) | enviar 97, baixar 4, download 11 | Enviar o arquivo o entrega a um terceiro. |
| 37 | screenshot | **captura de tela** | screenshot, print (0), captura de ecrã (0) | 15 | Não cole chaves numa captura de tela. |
| 38 | backup / offline | **backup**; **offline** | cópia de segurança (1), fora de linha (0) | backup 5, offline 34 | Faça backup antes de apagar. |
| 39 | open source / self-hosting | **código aberto**; **auto-hospedado** | open source (1); autohospedado (0) | 9 / 6 | n8n auto-hospedado ou na nuvem. |
| 40 | prompt engineering | **engenharia de prompts** | engenharia de prompt (11), prompt engineering (2) | engenharia de prompts 24 | Os fundamentos da engenharia de prompts. |
| 41 | spreadsheet | **planilha** | spreadsheet (1) | planilha(s) 32 | Use uma planilha: uma linha por pergunta. |
| 42 | node / trigger | **nó**, **gatilho** | node (3 in UI names) | nós 38, gatilho 17 | O nó Webhook atua como gatilho. |
| 43 | logs | **log(s)** for servers and cron, **registro(s)** otherwise | none | registro(s) 84, logs 46 | Grave os logs em stderr. |
| 44 | level (front matter) | **Iniciante**, **Intermediário** | Beginner (8 files), Intermediate (6 files) | 49 / 10 | level: Iniciante |
| 45 | page names | **Política de Privacidade**, **Termos de Uso**, **Aviso Legal** (as in the titles) | lowercase variants | | Consulte a Política de Privacidade. |
| 46 | user | **usuário**, **equipe**, **compartilhar**, **contato**, **fato** | utilizador, equipa, partilhar, contacto, facto (0 except "descarrega" 2) | usuário 60, compartilh* 88 | Compartilhe com a equipe. |

## 2. Calques and stiff phrasing found

The Portuguese is clean: no "em termos de", "a nível de", "através de", "ao invés de", "performance", "deletar", "implementar" (all 0). The problems are label drift, typography and Spanish or French carry-overs.

| Found (count) | Where | Better |
|---|---|---|
| Bold step labels drift: **Correção:** 17 / **Correção.** 17 / **Corrigir.** 6 / **Como corrigir:** 7 / **Como corrigir.** 3; **Por quê:** 19 / **Por quê.** 8; **O que acontece:** 24 / **O que acontece.** 8; **Como confirmar.** 13 / **Confirmar.** 6; **Evidência:** 12 / **Evidência.** 6; **O que é verdade:** 6 / **.** 6 / **A verdade:** 6 | about 12 articles | Colon inside the bold, no dot: **Correção:**, **Por quê:**, **O que acontece:**, **Como confirmar:**, **Evidência:**, **O que é verdade:** |
| "Quando este conselho NÃO se aplica." 16, "Quando isto NÃO se aplica." 14, ":" variants 4, "Quando isso NÃO se aplica." 3, plus headings "Quando este conselho não serve / não se aplica" (8) | 38+ places | One label: **Quando isto não se aplica:** |
| ALL-CAPS NÃO for emphasis (42 in 41 files) | most articles | não in lowercase; caps only inside a literal value ("NÃO INFORMADO") |
| `**Fontes (conferidas em 2026-12-02)**` bold line (10, six with dd/mm/yyyy "02/12/2026") and as heading (2) | 12 articles | `## Fontes`, then **`Última conferência: AAAA-MM-DD.`** |
| Closing headings: **Para se aprofundar** 30 vs **Para ir além** 5 vs **Para ir mais fundo** 4; **Principais pontos** 26 vs **Pontos-chave** 15 vs **Pontos principais** 9 vs **Lembre-se** 4; **FAQ** 6 vs **Perguntas frequentes** 79 | 40+ articles | Para se aprofundar, Principais pontos, Perguntas frequentes |
| Quotation marks: straight "..." 447 in 71 files vs curly “…” 22 vs « » 23 (3 files, an es/fr carry-over) | 71 files | “ … ” (ABNT); « » never; straight " only in code and HTML |
| Percent: "3,4 por cento" 3 vs "9%" 23 | 2 files | 3,4% with no space |
| Currency: "$2", "$1,29" (10, one article), "5 dólares" next to "US$ 2" (5), "R$ 3" | custo-de-um-agente-de-ia | US$ 2, US$ 1,29, R$ 3 |
| Dates: "5 de dezembro de 2026" (4) and "02/12/2026" (7) next to ISO (440) | 10 files | 2026-12-05 |
| Thousands: point (82: 1.000, 100.000), solid 5 digits "96000", "57000" (3), comma "1,000.5" (1) | 3 articles | 96.000, 57.000, 1.000,5 |
| Front matter `value:` left in English (12 of 85) and `level: Beginner/Intermediate` (14 files) | agentes-de-ia-explicados and others | Translate; Iniciante / Intermediário |
| Tool and term variants: prompt de sistema 22, cache de prompt 7, plano grátis 9, injeção de prompt 17 vs prompt injection 37 | 6-13 files each | see terms 4, 16, 17, 26 |

## 3. Conventions

- **Register:** **você** for the reader everywhere (você/seu/sua about 1.990 forms in 102 files; tu, teu, vós, o senhor, a senhora: 0 in all files; "vocês" 1, in a chatbot example about customers). **nós** for the site (157 forms). **Legal pages keep você** (acessibilidade, aviso-legal, direitos-autorais-e-remocao, divulgacao-de-afiliados, divulgacao-de-conteudo-ia, informacoes-do-editor, politica-de-cookies, politica-de-privacidade, termos-de-uso: você 8-87 per page, tu/o senhor 0); the tone there is formal-plain, third-person nouns ("o Site", "o controlador"), no slang. Imperatives are você: use, revise, faça. No "vós", no European "tu".
- **Variety:** Brazilian forms throughout: usuário, equipe, arquivo, tela, contato, fato, compartilhar, baixar, "por cento" only in words, "celular". No European terms (utilizador, ficheiro, ecrã, equipa, registo, partilhar, descarregar, facto, contacto, telemóvel: 0 outside 2 "descarrega").
- **Gender and inclusive forms:** generic masculine ("os usuários", "os estudantes") plus epicene nouns where they exist ("as pessoas"). No @, -x, -e or "os/as" forms (0); do not add them.
- **Quotation marks:** curly **“ … ”** for quoted words, UI labels and sample phrases; nested quotes use ‘ ’. Never « » (Spanish/French). Straight " only inside code or HTML attributes.
- **Accents and spelling:** current orthography (2009 agreement): ideia, ótimo not óptimo, no trema. Capitals keep accents (É, Às). Sentence case in article titles and headings; legal page titles stay as in term 45.
- **Thousands separator:** point from four digits (**1.000**, **100.000 tokens**, 595.000); never comma-grouped, never a bare run of 5 or more digits.
- **Decimal separator:** comma, **0,75 / 3,4% / 1,29** (76 uses). Dots stay in version numbers (Sonnet 5.5, Python 3.9, JSON-RPC 2.0) and literal code values.
- **Percent:** **24,4%** with no space (ABNT usage, 23 uses); never "24,4 %" and never "por cento" after digits.
- **Money:** **US$ 2**, **US$ 3,00**, **R$ 3** (symbol, plain space, amount); never "$2" alone (ambiguous), never "2 dólares" in tables.
- **Dates:** ISO **AAAA-MM-DD** (440 uses), in prose too: "conferido em 2026-12-05". A historic or legal date keeps the long form ("26 de julho de 2024", "Lei nº 13.709/2018"); a verification or "publicado em" date for this site never does and never uses dd/mm/aaaa.
- **Units:** space between number and unit: **60 s, 5 min, 10 MB, 3,5 GB, 1080 x 1920, -14 LUFS**.
- **Dashes and ellipsis:** no em or en dashes; use colon, comma or a new sentence. Ranges: "de 130 a 140".
- **Compounds:** one word multiagente; hyphen fine-tuning, auto-hospedado, e-mail; two words prompt caching, prompt do sistema, prompt injection, function calling.
- **Labels:** sources section is `## Fontes` followed by **`Última conferência: AAAA-MM-DD.`** Bold step labels end with a **colon inside the bold**: **Correção:**, **Por quê:**, **O que acontece:**, **Como confirmar:**, **Evidência:**, **O que é verdade:**, **Quando isto não se aplica:**.
- **Section headings:** **Perguntas frequentes** (79), **Principais pontos** (26), **Para se aprofundar** (30, may continue "...: tema").
- **English inside Portuguese prose:** only the loanwords above, product and plan names, source titles in link text, quoted UI labels and sample prompts. All front matter fields must be Portuguese (level, value, tags).

## 4. Machine-readable rules for QA

Python `re` syntax, case-sensitive. Inline flags are scoped, `(?m:...)`. Run them on prose only: fenced code, inline code, URLs and link targets stripped. Hits at the time of writing (articles only, raw): prompt de sistema 22, e-mail 0, cache de prompt 7, injeção de prompt 13, plano grátis/nível 17, fluxo de trabalho 22, engenharia de prompt 9, label families 73 + 13, "Quando ..." labels 38 + 6 headings, NÃO 42, closing headings 26 + 22 + 6, Fontes 12, « » 27, straight quotes 447, por cento 3, "$" 11, long dates 12, thousands 2, decimals 1, pt-PT 2. High-risk rules with 0 hits today: smartphone/computadora, video, agente IA, fine-tuning variants, incorporação, token de input, plural/gender slips, English level labels.

```json
[
  {"discouraged": "\\b[Ee]mails?\\b|(?<![-\\w])mails?\\b|\\bcorreios? eletr[oô]nicos?\\b", "preferred": "e-mail / e-mails (com hífen)"},
  {"discouraged": "\\bsmartphones?\\b|\\bcompu(?:tadora|tadoras)\\b|\\blaptops?\\b|\\btelem[óo]ve(?:l|is)\\b", "preferred": "celular, computador"},
  {"discouraged": "\\bvideos?\\b", "preferred": "vídeo / vídeos (com acento)"},
  {"discouraged": "\\bprompts? de sistema\\b|\\bsystem prompts?\\b|\\bmensagens? de sistema\\b|\\binstruções de sistema\\b", "preferred": "prompt do sistema"},
  {"discouraged": "\\bcach[eê]s? de prompts?\\b|\\bPrompt Caching\\b|\\bprompt-caching\\b|\\bcachê\\b|\\bcaché\\b|\\bmemória cache\\b", "preferred": "prompt caching / cache (sem acento, masculino: o cache)"},
  {"discouraged": "\\b[Aa] cache\\b|\\b[Uu]ma cache\\b|\\b[Oo] API\\b|\\b[Aa] RAG\\b|\\b[Aa] LLM\\b", "preferred": "o cache, a API, o RAG, o LLM"},
  {"discouraged": "\\bchaves? API\\b|\\bAPI keys?\\b|\\bchaves? da API\\b|\\bchaves? de acesso à API\\b", "preferred": "chave de API / chaves de API"},
  {"discouraged": "\\bagentes? IA\\b|\\bAI agents?\\b|\\bagentes? de inteligência artificial\\b|\\bagentes? autônomos? de IA\\b", "preferred": "agente de IA"},
  {"discouraged": "\\b[Ff]inetuning\\b|\\b[Ff]ine tuning\\b|\\bajustes? finos?\\b|\\bafinamento\\b", "preferred": "fine-tuning"},
  {"discouraged": "\\bincorporaç(?:ão|ões)\\b|\\bvetores? de significado\\b|\\brepresentações vetoriais\\b", "preferred": "embedding / embeddings"},
  {"discouraged": "\\btokens? (?:em|na|de) (?:input|output)\\b|\\bfichas? de (?:entrada|saída)\\b", "preferred": "tokens de entrada / tokens de saída"},
  {"discouraged": "\\binjeç(?:ão|ões) de prompts?\\b|\\b[Ii]njeç(?:ão|ões) de instruç(?:ão|ões)\\b|\\b[Pp]rompt-injection\\b", "preferred": "prompt injection"},
  {"discouraged": "\\bchunks?\\b", "preferred": "trecho / trechos (ou fragmento)"},
  {"discouraged": "\\blistas? de (?:verificação|checagem|conferência|controle|checklist)\\b|\\bchecklist de verificação\\b", "preferred": "checklist"},
  {"discouraged": "\\bcheat sheets?\\b|\\bcolas?\\b(?= de (?:comandos|atalhos))|\\bfolhas? de referência\\b", "preferred": "guia rápido"},
  {"discouraged": "\\bníveis? gratuitos?\\b|\\bníveis? grátis\\b|\\bplanos? grátis\\b|\\bcamadas? gratuitas?\\b|\\bfree tier\\b|\\bníveis? pagos?\\b", "preferred": "plano gratuito / plano pago"},
  {"discouraged": "\\brate limit(?:s|ing)?\\b|\\blimites? de taxa\\b|\\blimites? de velocidade\\b", "preferred": "limite de requisições (API) / limite de uso (planos de consumo)"},
  {"discouraged": "\\btool use\\b|\\bchamadas? de funç(?:ão|ões)\\b", "preferred": "uso de ferramentas / function calling"},
  {"discouraged": "\\bPrompt engineering\\b|\\bprompt engineering\\b|\\bengenharia de prompt\\b", "preferred": "engenharia de prompts"},
  {"discouraged": "\\b(?:Beginner|Intermediate|Advanced)\\b|\\bnível (?:iniciante|intermediário)\\b", "preferred": "Iniciante / Intermediário (rótulos de nível)"},
  {"discouraged": "(?<!workflow \\()\\bfluxos? de trabalho\\b(?! \\(workflow\\))", "preferred": "workflow (fluxo de trabalho só como glosa na primeira menção)"},
  {"discouraged": "\\bvocês\\b|\\btu\\b|\\bteu\\b|\\btua\\b|\\bvós\\b|\\bvosso\\b|\\bvossa\\b|\\bo senhor\\b|\\ba senhora\\b", "preferred": "você (voz do site, também nas páginas legais); nós para o site"},
  {"discouraged": "\\bfaz(?:em)? sentido\\b|\\bem termos de\\b|\\ba nível de\\b|\\bao invés de\\b|\\bdeletar\\b|\\bclicar em cima\\b|\\bperformance\\b", "preferred": "tem sentido, quanto a, em vez de, apagar, clicar em, desempenho"},
  {"discouraged": "\\*\\*(?:Correção|Por quê|O que acontece|Como confirmar|Evidência|O que é verdade|Confirmar|Corrigir|Como corrigir|A verdade)\\.\\*\\*", "preferred": "**Correção:** (dois-pontos dentro do negrito, sem ponto)"},
  {"discouraged": "\\*\\*(?:Como corrigir|Corrigir|Confirmar|A verdade)\\:\\*\\*", "preferred": "**Correção:** / **Como confirmar:** / **O que é verdade:**"},
  {"discouraged": "\\*\\*Quando (?:este conselho|isto|isso) (?!não se aplica:\\*\\*)[^*\\n]{0,30}\\*\\*", "preferred": "**Quando isto não se aplica:**"},
  {"discouraged": "(?m:^#{2,3} +Quando (?:este conselho|isto|isso) (?!não se aplica\\s*$)[^\\n]*$)", "preferred": "uma só forma: Quando isto não se aplica"},
  {"discouraged": "(?m:^#{2,3} +(?:Pontos-chave|Pontos principais|Ideias principais|Lembre-se|Lembretes)\\s*$)", "preferred": "## Principais pontos"},
  {"discouraged": "(?m:^#{2,3} +(?:Para ir além|Para ir mais fundo|Leia também)\\b[^\\n]*$)", "preferred": "## Para se aprofundar"},
  {"discouraged": "(?m:^#{2,3} +FAQ\\s*$)", "preferred": "## Perguntas frequentes"},
  {"discouraged": "\\*\\*Fontes \\(conferidas em|(?m:^#{2,3} +Fontes \\()", "preferred": "## Fontes, e abaixo « Última conferência: AAAA-MM-DD. »"},
  {"discouraged": "«[^»\\n]{1,80}»", "preferred": "“ ” (aspas curvas); « » é francês/espanhol"},
  {"discouraged": "(?<![=\\w])\"[^\"\\n]{1,60}\"", "preferred": "“ ” (aspas curvas) em texto corrido"},
  {"discouraged": "\\d por cento\\b|\\d %", "preferred": "N% sem espaço (3,4%)"},
  {"discouraged": "(?<![\\w$])\\$ ?\\d|\\b\\d[\\d.,]* (?:dólares|reais)\\b", "preferred": "US$ 2 / R$ 3 (símbolo, espaço, valor)"},
  {"discouraged": "\\b\\d{1,2} de (?:janeiro|fevereiro|março|abril|maio|junho|julho|agosto|setembro|outubro|novembro|dezembro) de 2026\\b|\\b\\d{2}/\\d{2}/2026\\b", "preferred": "AAAA-MM-DD (2026-12-05)"},
  {"discouraged": "(?<![\\w.,/:-])\\d{5,}(?![\\d.,-])", "preferred": "ponto de milhar (96.000 Hz, 57.000)"},
  {"discouraged": "(?<![\\w.,])\\d{1,3},\\d{3}\\.\\d+", "preferred": "vírgula decimal, ponto de milhar (1.000,5)"},
  {"discouraged": "\\butilizadores?\\b|\\bficheiros?\\b|\\becrã\\b|\\bequipas?\\b|\\bregisto\\b|\\bpartilh(?:ar|a|ado|ados|ada)\\b|\\bdescarreg\\w+|\\bfacto\\b|\\bcontacto\\b", "preferred": "português do Brasil: usuário, arquivo, tela, equipe, registro, compartilhar, baixar, fato, contato"},
  {"discouraged": "\\btoken de (?:input|output)\\b|\\bcontext window\\b|\\bjanelas? contextuais?\\b|\\bbancos? de dados de vetores\\b", "preferred": "token de entrada / saída, janela de contexto"},
  {"discouraged": "\\bNÃO\\b(?! INFORMADO)", "preferred": "não em minúsculas (NÃO só dentro de um valor literal)"}
]
```

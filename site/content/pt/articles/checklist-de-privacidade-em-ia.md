---
id: ai-privacy-checklist
title: Privacidade em IA: checklist de configurações em 10 minutos
description: Um checklist de configurações de privacidade em IA para ChatGPT, Claude e Gemini. Revise treinamento, memória, histórico e compartilhamento em dez minutos.
date: 2027-01-15
publish_at: 2027-01-15T12:00
order: 126
category: basics
tags: privacidade|configurações|segurança
tagkeys: privacy|settings|safety
flow: Abra as configurações>Confira o treinamento>Revise a memória>Limpe o histórico>Crie hábitos
glance: Tempo necessário=Cerca de dez minutos|Abrange=ChatGPT, Claude, Gemini|Ideia principal=Configurações mais hábitos
anchors: checklist de privacidade em IA|configurações de privacidade em IA|privacidade no ChatGPT|checklist de configurações de IA
sources: Ajuda da OpenAI: controles de dados no ChatGPT|https://help.openai.com/en/articles/7730893-data-controls-in-chatgpt;;Central de privacidade do Claude: meus dados são usados para treinar modelos?|https://privacy.claude.com/en/articles/10023580-is-my-data-used-for-model-training;;Ajuda do Google Gemini: atividade nos apps do Gemini|https://support.google.com/gemini/answer/13278892;;Estrutura de gestão de riscos de IA do NIST|https://www.nist.gov/itl/ai-risk-management-framework
related: safety, hallucination, context, prompts
level: Iniciante
verified: 2026-12-02
value: Um script local de anonimização pronto para copiar e uma tabela verde/amarelo/vermelho de classificação de dados, baseados em detalhes de configurações que reconferimos nas páginas de ajuda dos fornecedores em 2026-12-02.
format: checklist
opening: myth
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

O mito: “Desliguei o treinamento, então minhas conversas são privadas”. Desligar a melhoria do modelo muda como as conversas futuras podem ser usadas. Não apaga conversas salvas, não as esconde de todos os sistemas nem protege uma conta em que outra pessoa consegue entrar. Este **checklist de configurações de privacidade em IA** é um ajuste de dez minutos para as contas que você já tem, agrupado para você ir marcando os itens. Nomes de menus e padrões mudam, então trate os passos como termos de busca e confirme cada um na página de ajuda atual do fornecedor.

Nenhuma configuração torna o compartilhamento de dados sensíveis livre de risco. A melhor medida de privacidade ainda é não colar nada cujo vazamento você não possa suportar. Nosso guia sobre [como usar IA com segurança](@guide:safety) e o artigo [ChatGPT é seguro?](@guide:is-chatgpt-safe) tratam dessa mentalidade.

## O checklist

Ligue um cronômetro e passe por cada grupo para cada assistente que você usa.

### Grupo 1: Conta

- [ ] Sei se é uma conta pessoal, de trabalho ou escolar. Planos empresariais costumam seguir termos próprios, e um administrador pode controlar algumas configurações.
- [ ] A conta tem uma senha forte e exclusiva e verificação em duas etapas.
- [ ] Removi links compartilhados de que não preciso mais.
- [ ] Revisei apps conectados, plugins e extensões do navegador, e removi os que não uso.

### Grupo 2: Treinamento e memória

- [ ] Encontrei a configuração de treinamento ou de “melhorar o modelo” e escolhi de propósito.
- [ ] Encontrei a configuração de memória e decidi se quero personalização entre conversas.
- [ ] Sei qual modo de conversa é temporário ou anônimo, e uso para perguntas sensíveis pontuais.

### Grupo 3: Histórico

- [ ] Decidi por quanto tempo as conversas devem ficar e ativei a exclusão automática onde o produto oferece.
- [ ] Apaguei conversas antigas que contêm dados pessoais.
- [ ] Entendo que apagar uma conversa a tira da minha vista, não necessariamente de todo lugar de uma vez.

### Grupo 4: Hábitos

- [ ] Anotei minha lista do que não colar: senhas, números de cartão e de documentos, dados de saúde e tudo o que sou obrigado a proteger.
- [ ] Oculto nomes, endereços e números de conta antes de colar (script abaixo).
- [ ] Colo só o parágrafo que importa, não o arquivo inteiro.
- [ ] Criei um lembrete para repetir isto daqui a alguns meses.

## Onde ficam as configurações, por assistente

Os nomes vêm das páginas de ajuda dos fornecedores no momento da escrita, mas já foram renomeados antes. Os rótulos da interface aparecem em inglês.

| Assistente | Onde procurar | O que diz a página de ajuda | Fonte |
| --- | --- | --- | --- |
| ChatGPT | Settings, Data controls | Nos espaços pessoais Free, Plus e Pro, o compartilhamento para melhorar o modelo vem ativado por padrão; desligue “Improve the model for everyone” e o histórico é mantido. A memória é um controle separado. Conversas temporárias não usam histórico, memórias nem melhoria do modelo, mas podem ser guardadas por até 30 dias por segurança. | [OpenAI](https://help.openai.com/en/articles/7730893-data-controls-in-chatgpt) |
| Claude | Privacy settings | Nos planos de consumidor (Free, Pro, Max) você escolhe se conversas e sessões de programação podem melhorar o Claude (chamado Model Improvement). Conversas anônimas não são usadas mesmo com a opção ligada. Conversas sinalizadas ainda podem ser usadas em trabalho de segurança. Claude for Work e a API têm termos separados. | [Anthropic](https://privacy.claude.com/en/articles/10023580-is-my-data-used-for-model-training) |
| Gemini | Gemini Apps Activity (Keep Activity) | Controla se as conversas são salvas na sua conta Google. Os padrões dependem da conta e da região. Com a opção desligada, as conversas ainda podem ser mantidas por um período limitado. Há exclusão automática e “desativar e excluir”. Contas de trabalho e escolares podem não permitir mudanças. | [Google](https://support.google.com/gemini/answer/13278892) |

## O que cada controle faz e não faz

| Controle | O que normalmente faz | O que não faz |
| --- | --- | --- |
| Recusa de treinamento | Impede que conversas futuras sejam usadas para melhorar modelos | Remover dados já usados ou armazenados |
| Memória desligada | Interrompe a personalização entre conversas | Apagar conversas passadas por si só |
| Conversa temporária ou anônima | Pula a memória e o uso em treinamento | Tornar o conteúdo invisível para todos os sistemas |
| Apagar uma conversa | Tira da sua vista e do seu histórico | Garantir eliminação instantânea em todo lugar |
| Segurança forte da conta | Protege contra alguém entrar como se fosse você | Controlar o que o fornecedor faz com os dados |

## Para se aprofundar: primeiro classifique, depois limpe

As configurações só ajudam se você souber o que está protegendo. Uma regra de três cores resolve a decisão em segundos.

| Cor | Exemplos | Regra |
| --- | --- | --- |
| Verde | Texto público, textos seus já publicados | Cole à vontade |
| Amarelo | Notas internas, nomes, rascunhos, qualquer coisa sobre clientes | Oculte dados, use o modo temporário ou uma conta de trabalho aprovada |
| Vermelho | Senhas, números de cartão e de documentos, dados de saúde, dados regulados ou protegidos por contrato | Nunca cole em um chat de consumidor |

Este script em Python mascara padrões óbvios no seu próprio computador antes de colar. Salve como `scrub.py` e execute `python3 scrub.py < draft.txt`.

```python
import re, sys

# A ordem importa: cartões primeiro, para o padrão de telefone não engoli-los.
PATTERNS = [
    ("EMAIL", r"[\w.+-]+@[\w-]+\.[\w.-]+"),
    ("CARD", r"\b(?:\d[ -]?){13,19}\b"),
    ("IBAN", r"\b[A-Z]{2}\d{2}[A-Z0-9]{11,30}\b"),
    ("PHONE", r"\+?\d[\d\s().-]{7,}\d"),
]

text = sys.stdin.read()
for label, pattern in PATTERNS:
    text = re.sub(pattern, f"[{label}]", text)
print(text, end="")
```

Ele não pega nomes, endereços de rua nem segredos escritos em texto livre, então leia o resultado antes de colar. É uma rede de proteção, não uma garantia.

Detalhes que surpreendem, tirados das páginas dos fornecedores acima e conferidos em 2026-12-02 (os termos mudam):

- **Temporário não significa retenção zero.** A OpenAI diz que conversas temporárias podem ser retidas por até 30 dias para fins de segurança, embora não sejam usadas para melhorar modelos.
- **Os botões de avaliação podem copiar uma conversa inteira.** A página da Anthropic diz que o polegar para cima ou para baixo armazena a conversa relacionada por até cinco anos.
- **Salvar uma conversa temporária muda o status dela.** A OpenAI observa que uma conversa temporária salva passa a seguir suas configurações normais.
- **Conteúdo colado pode carregar instruções.** Texto escondido em documentos ou páginas web pode desviar um assistente, um risco chamado prompt injection. Confira também as respostas; o [guia de alucinação](@guide:hallucination) mostra como, e o que você escreveu antes continua no contexto da conversa ([guia da janela de contexto](@guide:context)).

Se você usa IA no trabalho, siga primeiro a política da sua empresa. Para prompts que evitam de vez dados privados, veja o [guia de prompts](@guide:prompts) e o guia de engenharia de prompts. O artigo sobre as [melhores ferramentas de IA grátis](@guide:best-free-ai-tools) aponta o que os planos gratuitos costumam cobrar em troca. A [Estrutura de gestão de riscos de IA do NIST](https://www.nist.gov/itl/ai-risk-management-framework) é uma referência neutra para pensar em risco.

**Quando isto não se aplica:** Em uma conta de trabalho ou escolar gerenciada, a política e o contrato do administrador valem mais que as opções pessoais, então pergunte a ele primeiro. E nenhuma configuração ajuda se outra pessoa entrar na sua conta, então a verificação em duas etapas vem primeiro.

## Faça seu ajuste agora

Imprima ou salve o [checklist de segurança](@res:safety) gratuito, abra as configurações de cada assistente e marque os grupos enquanto o cronômetro corre.

## Principais pontos

- A privacidade tem duas metades: as configurações do fornecedor e o que você escolhe colar.
- Procure em cada assistente a configuração de treinamento, a memória, o histórico e o modo de conversa temporária.
- Recusar o treinamento afeta o uso futuro e não apaga tudo.
- O tipo de conta importa: contas de trabalho e escolares seguem outras regras.
- Oculte dados pessoais antes de colar e revise suas configurações a cada poucos meses.

## Perguntas frequentes

### Como impeço o ChatGPT de treinar com minhas conversas?
Nas configurações de Data controls do ChatGPT, desligue a opção sobre melhorar o modelo para todos. As conversas temporárias também são descritas como não usadas em treinamento. Confira a página de ajuda atual da OpenAI, pois os nomes dos menus mudam.

### Desligar o treinamento apaga minhas conversas antigas?
Não. Em geral isso afeta como as conversas futuras são usadas, e as conversas salvas permanecem até você apagá-las. Apagar é um passo separado.

### A conversa anônima ou temporária é totalmente privada?
Não. Esses modos geralmente pulam a memória e o uso para melhorar o modelo, mas os fornecedores ainda podem processar a conversa para responder, e regras de revisão de segurança podem se aplicar. Não os trate como licença para colar segredos.

### Contas de IA de trabalho ou escolares são diferentes?
Muitas vezes, sim. Planos empresariais e educacionais costumam ter termos de dados próprios, e administradores podem controlar as configurações. Pergunte à equipe de TI ou leia a documentação do plano.

### O que nunca devo colar em um chat de IA?
Senhas, números de contas financeiras, números de documentos oficiais, dados confidenciais de clientes e tudo o que você é legal ou contratualmente obrigado a proteger. Na dúvida, oculte ou deixe de fora.

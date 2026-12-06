---
title: Crie um chatbot de perguntas frequentes para uma loja, com atendimento humano
seo_title: Chatbot de perguntas frequentes simples para sua loja
description: Crie um chatbot de perguntas frequentes em Python para loja ou site: respostas aprovadas, passagem clara para uma pessoa, testes e limites honestos.
tags: chatbot de perguntas frequentes|pequenas empresas|Python
tagkeys: chatbot|small-business|python
flow: Junte perguntas>Defina a passagem para humano>Rode o código>Tente quebrar>Publique
glance: Precisa=biblioteca padrão do Python|Responde=só texto aprovado|Na dúvida=pergunta ou passa para uma pessoa
anchors: chatbot de perguntas frequentes|chatbot simples para site|chatbot de atendimento para loja pequena|chatbot com transferência para humano
level: Iniciante
value: Um comparador executável com testes, incluindo casos de empate e de passagem para humano, e um relato honesto de onde a busca por palavras-chave falha.
format: mini-project
order: 241
category: workflows
sources: Python: unicodedata|https://docs.python.org/3/library/unicodedata.html;;EU AI Act Service Desk: Article 50|https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-50;;Claude: reduce hallucinations|https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations;;OWASP: LLM01 Prompt Injection|https://genai.owasp.org/llmrisk/llm01-prompt-injection/
related: ai-for-small-business, hallucination, clean-csv, ai-music-rights, llm-eval, prompt-injection
opening: situation
date: 2027-03-16
publish_at: 2027-03-16T12:00
verified: 2026-12-05
code_test: run
id: faq-chatbot
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Um cliente escreve à noite perguntando se vocês fazem entregas, e ninguém responde até de manhã. Para uma loja pequena, um **chatbot de perguntas frequentes** simples pode resolver isso: ele guarda uma lista curta de respostas aprovadas, associa a pergunta a uma delas e passa todo o resto para uma pessoa. Não precisa de um modelo de linguagem e não consegue inventar uma política de trocas, porque só repete o texto que você escreveu.

Abaixo você constrói um em Python puro, testa e decide como colocá-lo na frente dos clientes.

## Escolha o tipo de bot

| Tipo | Como responde | Risco principal |
| --- | --- | --- |
| Botões de menu | O cliente toca em uma opção | Não lida com texto livre |
| Comparador de palavras-chave (este projeto) | Encontra a resposta aprovada mais próxima | Interpreta mal frases incomuns |
| Modelo de linguagem sobre seus documentos | Escreve uma frase nova | Pode afirmar coisas que não são verdade |

Comece pelo mais simples que cubra as suas perguntas comuns. Se depois você acrescentar um modelo, leia antes por que [a IA inventa coisas](@guide:hallucination).

## Passo 1: junte perguntas reais

Examine as mensagens que você tem permissão para usar e agrupe-as. Remova nomes, telefones e endereços. Horário de funcionamento, entrega, devoluções e pagamento são grupos típicos, mas use o que os seus próprios clientes perguntam.

Para cada grupo, escreva uma resposta aprovada pelo dono. Mantenha-a curta e coloque os fatos nela. Qualquer coisa que muda com frequência, como estoque ou status de pedido, não deve ser uma resposta fixa.

## Passo 2: decida o que vai para uma pessoa

Escreva esta lista antes de qualquer código:

- disputas de dinheiro e reembolsos;
- produtos danificados ou que não chegaram;
- raiva ou reclamações;
- qualquer coisa que envolva saúde, segurança ou questões legais;
- um cliente pedindo para falar com uma pessoa;
- qualquer pergunta que o bot não consiga associar com clareza.

A passagem precisa chegar a alguém. Diga quando esperar uma resposta e confira a fila.

## Passo 3: rode o código

Salve isto como `faq_bot.py` e rode `python3 faq_bot.py`. Ele usa apenas a biblioteca padrão. A loja e as políticas são inventadas. O código e suas mensagens estão em inglês; ao adaptar, escreva suas respostas e palavras-chave no seu idioma.

```python
import re
import unicodedata

# Made-up shop data. Replace with your real, approved answers.
FAQ = {
    "hours": ("opening hours open close time",
              "We are open 9:00 to 18:00, Monday to Saturday."),
    "shipping": ("shipping delivery ship long arrive parcel",
                 "Delivery usually takes 2 to 4 working days."),
    "returns": ("return exchange send back size wrong",
                "You can return unused items within 14 days with the receipt."),
    "payment": ("pay payment card cash transfer",
                "We accept bank transfer, card and cash on delivery."),
}
HUMAN = {"refund", "complaint", "broken", "damaged", "angry", "human", "staff"}
HANDOFF = "I will pass this to our staff. Please leave your order number."
UNSURE = "I am not sure I understood. Ask about hours, delivery, returns or payment, or type 'staff'."


def words(text):
    text = unicodedata.normalize("NFD", text.lower())
    text = "".join(c for c in text if not unicodedata.combining(c))
    return set(re.findall(r"[a-z0-9]+", text))


def reply(message):
    asked = words(message)
    if asked & HUMAN:
        return "handoff", HANDOFF
    scores = {key: len(asked & words(keys)) for key, (keys, _) in FAQ.items()}
    best = max(scores.values())
    winners = [key for key, score in scores.items() if score == best]
    if best == 0 or len(winners) > 1:
        return "unsure", UNSURE
    return winners[0], FAQ[winners[0]][1]


TESTS = [
    ("What time do you open?", "hours"),
    ("How long does delivery take?", "shipping"),
    ("Can I exchange the wrong size?", "returns"),
    ("Can I pay by card?", "payment"),
    ("My parcel arrived broken", "handoff"),
    ("I want a refund", "handoff"),
    ("Do you sell gift wrapping?", "unsure"),
    ("Can I pay for shipping?", "unsure"),
]

for message, expected in TESTS:
    intent, text = reply(message)
    assert intent == expected, (message, intent, expected)
    print(f"{message!r} -> {intent}")
print("all", len(TESTS), "tests passed")
```

A função `words` passa a mensagem para minúsculas e remove os acentos com o módulo [`unicodedata`](https://docs.python.org/3/library/unicodedata.html) do Python. `reply` primeiro procura palavras de passagem. Se não houver, conta as palavras-chave em comum e só responde quando um tema vence. Um empate ou nenhuma correspondência resultam em "unsure" (dúvida). Neste script, "unsure" apenas envia uma mensagem, então a sua versão real também deve colocar essa conversa na fila da equipe. As palavras de passagem precisam bater exatamente: "refunds" não corresponde a "refund" até você acrescentá-la.

## Passo 4: tente quebrar de propósito

Os oito testes só mostram que essas oito mensagens se comportam como esperado. Não dizem nada sobre quantas vezes o bot acerta com clientes reais. Tente erros de digitação, duas perguntas em uma mensagem, gírias e negações como "I do not want to return it" (não quero devolver). Essa última ainda receberá a resposta sobre devoluções, porque contar palavras ignora o significado.

Cada vez que encontrar um erro, acrescente a mensagem a `TESTS` e mude as palavras-chave até todos os testes passarem de novo. É o mesmo hábito de [um pequeno conjunto de avaliação](@guide:llm-eval). Revise regularmente as mensagens sem correspondência: elas mostram quais respostas estão faltando.

Resista a acrescentar palavras muito comuns, como "the" ou "you", como palavras-chave. Elas aumentam a pontuação de temas errados.

## Passo 5: coloque na frente dos clientes

O script não tem janela de chat. Os caminhos comuns são os recursos de resposta automática da plataforma onde os clientes já falam com você, um serviço de widget de chat ou o seu próprio pequeno serviço web chamando `reply`. Verifique o que a sua plataforma permite e o que as regras dela dizem antes de conectar qualquer coisa. Se você mesmo fizer a ligação, o próximo passo é aprender [o que é uma API](@guide:what-is-api) e como [verificar webhooks](@guide:webhook).

Qualquer que seja o caminho:

- diga logo no começo que é um assistente automático;
- ofereça uma forma visível de falar com uma pessoa;
- não peça senhas, números de cartão ou documentos de identidade no chat;
- guarde só as mensagens necessárias e limite quem pode lê-las.

Sobre transparência, o [artigo 50 do Regulamento de IA da UE](https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-50) diz que os provedores devem projetar sistemas de IA que interagem diretamente com pessoas de modo que elas sejam informadas de que estão lidando com um sistema de IA, a menos que isso seja óbvio. Se um comparador baseado em regras conta como sistema de IA, e quais regras valem onde você vende, são perguntas que este guia não responde. Avisar os clientes de que é automático é um padrão sensato de qualquer forma, e isto não é aconselhamento jurídico.

## Se depois você acrescentar um modelo de linguagem

Um modelo lida melhor com variações de escrita, mas traz novas formas de falha. O guia da Anthropic sobre [reduzir alucinações](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations) sugere permitir explicitamente que o modelo diga que não sabe. A OWASP descreve a [injeção de prompt](https://genai.owasp.org/llmrisk/llm01-prompt-injection/), em que uma entrada muda o comportamento do modelo de formas não pretendidas, e diz que não está claro se existe alguma prevenção infalível. As mitigações dela incluem limitar os privilégios do modelo e exigir aprovação humana para ações de alto risco.

Um desenho cauteloso mantém as suas respostas aprovadas como única fonte, deixa o modelo escolher entre elas em vez de escrever livremente e nunca permite que ele emita reembolsos ou altere pedidos. Veja [como limitar o prompt injection](@guide:prompt-injection) para saber mais.

## Para se aprofundar

Associar por significado em vez de palavras exatas é possível com [embeddings](@guide:embeddings). Responder a partir de documentos mais longos leva à [recuperação, construída passo a passo](@guide:rag-hands-on-tutorial). Antes de qualquer um dos dois, verifique se a versão simples está mesmo falhando: o registro de mensagens sem correspondência mostra isso. Para outros pontos em que a IA pode ajudar uma loja, veja [ferramentas de IA para pequenas empresas](@guide:ai-for-small-business).

## Mantenha as respostas corretas

Dê a uma pessoa a responsabilidade pelas respostas. Quando mudar uma regra de preço, a transportadora ou o calendário de feriados, atualize o bot no mesmo dia e rode os testes de novo. Uma resposta automática errada pode custar mais do que uma atrasada. Tenha um jeito fácil de desligar o bot.

## Perguntas frequentes

### Preciso pagar por um modelo de IA?

Não para esta versão. O comparador roda sem modelo e sem rede. Hospedagem e plataformas de chat têm termos próprios.

### Ele consegue consultar o status de um pedido?

Não do jeito que está escrito. Isso exige uma conexão com o seu sistema de pedidos e uma forma de confirmar quem está perguntando, então no começo passe para uma pessoa.

### Com quantas respostas ele deve começar?

Apenas as perguntas que você recebe com frequência e pode responder sempre do mesmo jeito. Uma lista curta e correta é mais fácil de manter.

### E se dois temas baterem?

O código responde que não tem certeza e lista os temas. Adivinhar entre duas respostas é pior do que perguntar de novo.

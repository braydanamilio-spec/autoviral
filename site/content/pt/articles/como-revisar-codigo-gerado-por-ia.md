---
id: review-ai-code
title: Como revisar código escrito por IA antes de confiar nele
seo_title: Como revisar código gerado por IA antes de confiar
description: Revise código de IA em ordem fixa: escopo, testes, dependências, linhas de risco e execução própria. Com um scanner de diff em Python.
order: 221
category: workflows
tags: revisão de código|programação|testes de software
tagkeys: code-review|coding
flow: Conferir o escopo>Conferir os testes>Conferir os pacotes>Ler as linhas>Executar
glance: Leia primeiro=a lista de arquivos alterados|Alerta=um teste apagado|Prova=você executou
anchors: revisar código gerado por IA|como revisar código de IA|posso confiar em código de IA|checklist de revisão de código IA
sources: Google: o que observar em uma revisão de código|https://google.github.io/eng-practices/review/reviewer/looking-for.html;;GitHub Docs: revisar código gerado por IA|https://docs.github.com/en/copilot/tutorials/review-ai-generated-code;;Claude Code: boas práticas|https://code.claude.com/docs/en/best-practices;;git-diff|https://git-scm.com/docs/git-diff
related: git-for-ai-coding, claude-code, chatgpt-vs-claude-coding, prompt-injection
level: Intermediário
value: Uma ordem de revisão com condições de parada e um scanner em Python (só biblioteca padrão) que aponta as linhas do diff para ler primeiro.
format: checklist
opening: situation
date: 2027-02-11
publish_at: 2027-02-11T12:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Sua ferramenta de IA acabou de alterar vários arquivos e informa que tudo funciona. Antes de confiar, **confira cinco coisas em ordem: o escopo da mudança, os testes, as novas dependências, as linhas de risco e o comportamento quando você mesmo executa**. Pare e devolva assim que uma delas falhar. Não aceite código que você não consegue explicar.

Esta página trata de julgar uma mudança. Não depende de qual ferramenta a escreveu. Se antes você precisa de um caminho para desfazer, crie um [ponto de restauração com Git](@guide:git-for-ai-coding).

## O checklist de revisão

- Os arquivos alterados correspondem à tarefa, sem extras inexplicados.
- Nenhum teste foi apagado, pulado ou enfraquecido.
- Cada nova dependência existe, é a que você queria e é necessária.
- Sem segredos, verificações de segurança desativadas ou erros engolidos em silêncio.
- Você consegue explicar cada linha alterada com suas palavras.
- Você rodou os testes e experimentou o recurso, inclusive com uma entrada ruim.

A ordem é proposital. As primeiras verificações são rápidas e podem reprovar uma mudança antes de você gastar tempo lendo com atenção.

## 1. Confira o escopo

```bash
git status --short
git diff HEAD --stat
```

Arquivos não rastreados aparecem no `git status`, mas não no `git diff`, como dá a entender o [manual do git diff](https://git-scm.com/docs/git-diff) ao comparar apenas commits, a área de stage e arquivos rastreados. Rode `git add -N .` para os arquivos novos aparecerem no diff, e `git reset -q` quando terminar de ler. O reset tira tudo do stage e deixa seus arquivos como estão. Não pule essa etapa: enquanto um arquivo novo estiver marcado só dessa forma, `git restore --staged --worktree` e `git reset --hard` o apagam, e `git stash` falha. Se a ferramenta já fez commit, use `git diff <checkpoint>..HEAD --stat`.

Pergunte, para cada arquivo: por que ele precisou mudar? Uma correção de bug que também reescreve configuração, reformata uma pasta inteira ou edita um script de build merece uma pergunta. Mudanças grandes e misturadas são difíceis de revisar. Peça que as partes sem relação sejam removidas ou separadas em commits.

## 2. Confira os testes antes do código

Abra primeiro as mudanças nos testes. O [guia do GitHub para revisar código gerado por IA](https://docs.github.com/en/copilot/tutorials/review-ai-generated-code) alerta especificamente sobre testes removidos ou pulados para o build passar. Fique atento também a um valor esperado alterado para combinar com uma saída errada, e a um mock que substitui justamente o que está sendo testado.

O [guia de revisão do Google](https://google.github.io/eng-practices/review/reviewer/looking-for.html) pergunta se os testes realmente falhariam caso o código quebrasse. Você pode conferir isso diretamente: desfaça a correção, mantenha o teste novo e rode. Um teste que continua passando não prova nada sobre a correção.

Testes que passam mostram apenas que os casos testados passam. Se a mesma ferramenta escreveu o código e os testes, eles podem compartilhar o mesmo mal-entendido. Acrescente pelo menos um caso seu, tirado do requisito e não do código.

## 3. Verifique cada nova dependência

Veja `requirements.txt`, `pyproject.toml`, `package.json` ou o equivalente, e as novas linhas de import. Código gerado pode citar um pacote ou uma função que não existe. O guia do GitHub também menciona o slopsquatting, que ele descreve como um ataque teórico com pacotes falsos ou maliciosos. O receio é que alguém publique um pacote com um nome que os modelos tendem a inventar.

Antes de instalar, encontre o pacote no registro oficial. Confirme a grafia, o link para o código-fonte do projeto, a manutenção e a licença. Existir não basta, porque um pacote malicioso também existe. Pergunte se a biblioteca padrão ou um pacote que você já usa resolveria.

## 4. Faça a varredura e leia as linhas de risco

O script abaixo lê um diff e aponta as linhas que merecem atenção primeiro. Ele usa só a biblioteca padrão, roda offline e não executa o seu código.

```python
import re

RULES = [
    ("test-removed", "-", re.compile(r"^\s*(def test_|it\(|test\(|assert\b|expect\()")),
    ("test-skipped", "+", re.compile(r"pytest\.mark\.skip|unittest\.skip|\b(it|test|describe)\.skip\(")),
    ("error-swallowed", "+", re.compile(r"^\s*except\s*((Base)?Exception(\s+as\s+\w+)?\s*)?:|catch\s*(\([^)]*\))?\s*\{\s*\}")),
    ("tls-off", "+", re.compile(r"verify\s*=\s*False|rejectUnauthorized:\s*false")),
    ("shell-or-eval", "+", re.compile(r"shell\s*=\s*True|\beval\(|\bexec\(")),
    ("possible-secret", "+", re.compile(r"(?i)(api_?key|secret|token|password)\w*\s*[:=]\s*['\"][^'\"]{8,}['\"]")),
    ("new-import", "+", re.compile(r"^\s*(import\s+\w|from\s+[\w.]+\s+import\b)")),
]
DEPENDENCY_FILES = ("requirements.txt", "pyproject.toml", "package.json")

def scan(diff):
    """Return (rule, file, line_number) for each suspicious line of a unified diff."""
    found, path, old, new, in_hunk = [], "?", 0, 0, False
    for line in diff.splitlines():
        if line.startswith("diff --git "):
            path, in_hunk = line.split(" b/", 1)[-1], False
            if path.rsplit("/", 1)[-1] in DEPENDENCY_FILES:
                found.append(("dependency-file", path, 0))
            continue
        hunk = re.match(r"@@ -(\d+)(?:,\d+)? \+(\d+)", line)
        if hunk:
            old, new, in_hunk = int(hunk[1]), int(hunk[2]), True
            continue
        if not in_hunk or line.startswith("\\"):
            continue
        sign, text = line[:1], line[1:]
        number = old if sign == "-" else new
        for rule, wanted, pattern in RULES:
            if sign == wanted and pattern.search(text):
                found.append((rule, path, number))
        old += sign != "+"
        new += sign != "-"
    return found

SAMPLE = """diff --git a/pay.py b/pay.py
--- a/pay.py
+++ b/pay.py
@@ -1,3 +1,7 @@
 import json
+import fastpay_utils
+API_KEY = "demo-not-a-real-key"
 def send(url, body):
-    return post(url, body)
+    try:
+        return post(url, body, verify=False)
+    except Exception:
+        pass
diff --git a/test_pay.py b/test_pay.py
--- a/test_pay.py
+++ b/test_pay.py
@@ -1,3 +1,2 @@
-def test_rejects_negative_amount():
-    assert send_amount(-1) is False
+@pytest.mark.skip
 def test_ok():
diff --git a/requirements.txt b/requirements.txt
--- a/requirements.txt
+++ b/requirements.txt
@@ -1 +1,2 @@
 requests
+fastpay-utils
"""

def main(argv):
    if argv:
        with open(argv[0], encoding="utf-8", errors="replace") as handle:
            found = scan(handle.read())
    else:
        found = scan(SAMPLE)
        assert [f[0] for f in found] == ["new-import", "possible-secret", "tls-off",
                                          "error-swallowed", "test-removed", "test-removed",
                                          "test-skipped", "dependency-file"], found
        assert scan("") == []
    for rule, path, number in found:
        print(f"{rule:16} {path}:{number}")
    print(f"{len(found)} line(s) to read first")

if __name__ == "__main__":
    import sys
    main([a for a in sys.argv[1:] if not a.startswith("-")])
```

Salve como `diff_scan.py` e rode `python3 diff_scan.py` sem argumentos para varrer o exemplo embutido:

```text
new-import       pay.py:2
possible-secret  pay.py:3
tls-off          pay.py:6
error-swallowed  pay.py:7
test-removed     test_pay.py:1
test-removed     test_pay.py:2
test-skipped     test_pay.py:1
dependency-file  requirements.txt:0
8 line(s) to read first
```

Depois rode na sua própria mudança, gravando o diff fora do projeto:

```bash
git add -N .
git diff HEAD > ../change.diff
git reset -q
python3 diff_scan.py ../change.diff
```

Nas linhas removidas, o número se refere ao arquivo antigo; nas adicionadas, ao novo. Uma entrada `dependency-file` usa 0 porque marca o arquivo inteiro.

Isso é busca de padrões, não uma ferramenta de segurança. Ela deixa passar erros de lógica, a maioria dos segredos e muitas linguagens, e pode marcar linhas inofensivas. Uma asserção alterada aparece como `test-removed` mesmo quando a nova está correta. **Um relatório vazio não significa que o código é seguro.** Apague o arquivo do diff depois, se ele puder conter dados privados.

### Leia o que o scanner não consegue julgar

Agora leia o diff inteiro. Para cada trecho de lógica nova, pergunte:

- O que acontece com entrada vazia, ausente, muito grande ou hostil?
- Onde a entrada do usuário chega a uma consulta de banco, um comando de shell, um caminho de arquivo ou uma página web?
- Quem pode chamar isso, e onde essa permissão é verificada?
- O que acontece quando a chamada de rede ou a gravação do arquivo falha no meio?
- Isso já existe em outro lugar do projeto?

Complexidade também é um achado. O guia do Google considera complexo demais o código que os leitores não entendem rapidamente, e alerta contra construir para necessidades que você ainda não tem. Peça a versão mais simples.

## 5. Execute você mesmo

Rode os testes no seu próprio terminal. Depois use o recurso como um usuário usaria: o caso normal, uma entrada vazia, um tipo errado e uma ação repetida. Use dados e credenciais de teste, nunca os de produção.

Uma mensagem dizendo “todos os testes passaram” é uma alegação. A saída na sua tela é a evidência. Se o projeto não tem testes, anote os passos que você experimentou e os resultados, para repeti-los depois da próxima mudança. Para recursos que chamam um modelo, alguns exemplos fixos ajudam, como em [avaliação de LLM para iniciantes](@guide:llm-eval).

Rodar código desconhecido tem seu próprio risco. Leia os scripts de instalação e os novos comandos de shell antes de executar qualquer coisa, e prefira um ambiente isolado, sem segredos reais.

## Quando rejeitar em vez de consertar

Devolva a mudança, ou recomece, quando não conseguir explicá-la, quando ela mexer em muito mais do que a tarefa, quando testes tiverem sido enfraquecidos sem motivo ou quando consertar demorar mais do que reescrever. Dê um motivo preciso: “o teste de valor negativo foi removido; restaure-o e corrija a função”.

Ajuste o esforço ao risco. Um script descartável sobre dados copiados pede uma passada mais leve. Login, pagamentos, permissões, exclusão de dados e migrações precisam de alguém que conheça a área. Se você não é essa pessoa, diga isso e peça uma.

## Para se aprofundar: um segundo revisor

Um revisor novo ajuda porque não acompanhou o raciocínio que produziu o código. As [boas práticas do Claude Code](https://code.claude.com/docs/en/best-practices) descrevem a revisão de um diff em um subagente novo, e também avisam que um revisor a quem se pede para achar problemas tende a achar alguma coisa. Peça que ele relate lacunas que afetem a corretude do código e verifique você mesmo cada achado.

Um modelo revisor pode errar com toda a confiança, pelos motivos explicados em [alucinação de IA](@guide:hallucination). Ele acrescenta um par de olhos; não assume a responsabilidade. Comentários ou documentos dentro do código também podem tentar conduzi-lo, como descreve o guia sobre [prompt injection](@guide:prompt-injection).

Para escolher entre assistentes, rode [o mesmo teste de programação](@guide:chatgpt-vs-claude-coding) na sua própria tarefa. Para os hábitos de sessão ao planejar e ler mudanças, deixe o [guia rápido do Claude Code](@res:claude-code) por perto, e veja o [projeto da primeira sessão](@guide:claude-code) se o fluxo no terminal é novidade para você.

## Perguntas frequentes

### Consigo revisar código de IA sendo iniciante?

Você consegue conferir o escopo, testes apagados, pacotes novos e o comportamento. Peça à ferramenta que explique as linhas e confirme a explicação na documentação oficial. Para segurança ou dinheiro, procure um revisor experiente.

### Basta os testes passarem?

Não. Os testes cobrem só os casos escritos neles. Leia o que eles verificam, acrescente um caso seu e experimente o recurso manualmente.

### A IA deve revisar o próprio código?

Ela pode pegar alguns erros, principalmente em uma sessão nova. Trate o resultado como sugestões. Isso não substitui a sua leitura nem a sua execução dos testes.

### Quanto código devo revisar de uma vez?

Pouco o bastante para entender tudo. Se a atenção começar a fugir, peça uma mudança menor. Vários commits pequenos são mais fáceis de conferir e de desfazer do que um grande.

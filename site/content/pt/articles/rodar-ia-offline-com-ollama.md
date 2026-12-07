---
id: local-llm
title: Rode um modelo de IA offline no computador com Ollama
description: Rode IA offline com o Ollama: instale, baixe um modelo, desligue a nuvem, confira a memória e chame a API local usando Python.
order: 210
category: basics
tags: Ollama|Iniciantes|IA offline
tagkeys: local-llm|beginners
flow: Instale o Ollama>Baixe um modelo>Desligue a nuvem>Desconecte e teste>Chame a API local
glance: Endereço local=127.0.0.1:11434|Precisa de internet=para downloads|Ver a memória=ollama ps
anchors: rodar IA offline|LLM local|Ollama|rodar modelo de IA no computador
sources: Início rápido do Ollama|https://docs.ollama.com/quickstart;;FAQ do Ollama|https://docs.ollama.com/faq;;Referência da CLI do Ollama|https://docs.ollama.com/cli;;API do Ollama: generate|https://docs.ollama.com/api/generate;;API do Ollama: listar modelos|https://docs.ollama.com/api/tags;;API do Ollama: autenticação|https://docs.ollama.com/api/authentication;;Ollama: tamanho de contexto|https://docs.ollama.com/context-length;;Ollama no GitHub|https://github.com/ollama/ollama
related: llm-explained, choosing-an-ai-model, ai-glossary, context, safety
level: Iniciante
value: Um cliente Python só com a biblioteca padrão que recusa modelos remotos e mede a velocidade, mais uma estimativa de memória e um teste que prova o funcionamento offline.
format: mini-project
opening: direct-answer
date: 2027-01-28
publish_at: 2027-01-28T12:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Para rodar um modelo de IA offline, **instale o Ollama, baixe um modelo enquanto estiver online, desligue os recursos de nuvem e depois converse com esse modelo no seu próprio computador**. O download precisa de internet. Rodar um modelo local já baixado não envia seus prompts ao Ollama, segundo o [FAQ](https://docs.ollama.com/faq) dele. O restante desta página mostra os passos, como provar que funciona offline e onde um modelo local vai decepcionar.

A ideia de modelo é nova para você? Leia antes [o que é um grande modelo de linguagem](@guide:llm-explained). Ele explica por que um arquivo no disco consegue responder perguntas.

## Quando um modelo local é a escolha certa

Um modelo local é uma escolha com prós e contras. Você ganha controle sobre para onde o texto vai. Abre mão de comodidade e, muitas vezes, de qualidade de resposta.

| Sua situação | Modelo local | Assistente hospedado |
| --- | --- | --- |
| Sem conexão confiável | Funciona depois de configurado | Não funciona |
| O texto precisa ficar na máquina | Boa opção, com a nuvem desligada | Exige um acordo aprovado |
| Você precisa das respostas mais fortes | Muitas vezes mais fraco | Geralmente a melhor aposta |
| Computador antigo ou fraco | Pode ficar lento ou nem carregar | Roda bem |
| Você quer notícias atuais | Sozinho não sabe nada novo | Depende do produto |

Bons primeiros trabalhos são reescrever um parágrafo, resumir notas curtas, rascunhar uma mensagem de commit ou explicar um trecho de código. São tarefas em que você mesmo consegue conferir o resultado. Para uma comparação mais ampla, veja [qual modelo de IA usar](@guide:choosing-an-ai-model).

## Instale o Ollama e baixe um modelo

1. Baixe o aplicativo para macOS, Windows ou Linux seguindo o [início rápido](https://docs.ollama.com/quickstart). O [repositório no GitHub](https://github.com/ollama/ollama) também lista comandos de instalação pelo terminal. Leia qualquer script de instalação antes de passá-lo para um shell.
2. Abra o aplicativo ou inicie pelo terminal.
3. Escolha um modelo na biblioteca do Ollama. Comece com um pequeno.
4. Baixe e execute. Substitua `MODEL_NAME` pelo nome exato da biblioteca.

```bash
ollama pull MODEL_NAME
ollama run MODEL_NAME
```

Digite `/bye` para sair do chat. Estes comandos ajudam a gerenciar o que você tem:

```bash
ollama ls
ollama ps
ollama stop MODEL_NAME
ollama rm MODEL_NAME
```

`ls` lista os modelos instalados. `ps` mostra os modelos carregados na memória agora. `stop` tira um da memória, e `rm` o apaga do disco. A lista completa está na [referência da CLI](https://docs.ollama.com/cli).

Cada modelo tem sua própria licença. O Ollama ser de código aberto não decide o que você pode fazer com a saída de um modelo. Leia a licença do modelo antes de qualquer uso no trabalho.

## Vai caber no seu computador?

Uma estimativa aproximada precisa de dois números: quantos parâmetros o modelo tem e quantos bits armazenam cada um. Os pesos ocupam cerca de `parâmetros × bits ÷ 8` bytes.

Como exemplo, pegue 7 bilhões de parâmetros armazenados com 4 bits cada. São 7.000.000.000 × 4 ÷ 8, ou cerca de 3,5 GB. Com 8 bits, o mesmo modelo precisa de cerca de 7 GB. Isso é aritmética, não uma medição. O uso real é maior, porque o programa em execução e a conversa também precisam de memória.

Usar menos bits se chama quantização. Ela encolhe o arquivo e pode custar um pouco de precisão. Compare as respostas nas suas próprias tarefas antes de escolher.

Depois de carregar um modelo, rode `ollama ps` e leia a coluna do processador. O FAQ explica: tudo em GPU significa que o modelo está inteiro na memória gráfica, tudo em CPU significa que está na memória do sistema, e uma divisão significa os dois. Uma execução dividida ou em CPU costuma ser mais lenta.

## Desligue a nuvem e depois prove

O Ollama também pode rodar modelos na nuvem. Esses não são offline, e seu prompt sai do computador. Para usar o modo somente local, o FAQ dá duas opções. Defina `OLLAMA_NO_CLOUD=1` ou coloque isto em `~/.ollama/server.json`:

```json
{
  "disable_ollama_cloud": true
}
```

Se o arquivo já tiver configurações, acrescente a chave em vez de substituir o arquivo. Reinicie o Ollama depois. Você perde os modelos na nuvem e a busca na web.

Definir uma variável em um terminal nem sempre chega a um aplicativo iniciado por um menu ou como serviço. Siga as instruções do FAQ para o seu sistema operacional.

Agora teste a afirmação você mesmo:

- Baixe o modelo enquanto estiver online e execute-o uma vez.
- Feche o Ollama por completo, desligue o Wi-Fi e desconecte qualquer cabo de rede.
- Inicie o Ollama de novo e rode `ollama ls`. Seu modelo deve aparecer.
- Faça uma pergunta com `ollama run`. Uma resposta significa que esta configuração funciona sem rede.
- Reconecte só depois de conferir cada recurso que pretende usar.

Local não significa secreto. Outros programas no computador, backups e o histórico do shell ainda podem guardar seu texto. Os hábitos de [usar IA com segurança](@guide:safety) e o [checklist de uso seguro de IA](@res:safety) continuam valendo.

## Chame o modelo local pelo Python

O Ollama oferece uma API HTTP na sua máquina. Por padrão, ele escuta em `127.0.0.1`, porta `11434`. O script abaixo usa só a biblioteca padrão. Ele lista os modelos locais, ignora entradas que apontam para um host remoto, faz uma pergunta e informa a velocidade.

Salve como `local_llm.py`.

```python
import json, sys, urllib.error, urllib.request

BASE = "http://127.0.0.1:11434"  # this computer only

def http(path, payload=None):
    data = None if payload is None else json.dumps(payload).encode()
    req = urllib.request.Request(BASE + path, data=data, headers={"Content-Type": "application/json"})
    # An empty ProxyHandler keeps the request away from any system proxy.
    opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))
    with opener.open(req, timeout=600) as r:
        return json.load(r)

def local_models(call=http):
    """Installed models that run here: entries pointing at a remote host are skipped."""
    found = call("/api/tags").get("models", [])
    return [(m["name"], m.get("size", 0)) for m in found
            if not m.get("remote_host") and not m.get("remote_model")]

def ask(model, prompt, call=http):
    names = [name for name, _ in local_models(call)]
    if model not in names and model + ":latest" in names:
        model += ":latest"  # a name typed without a tag means ":latest"
    if model not in names:
        raise ValueError("not an installed local model: " + model)
    r = call("/api/generate", {"model": model, "prompt": prompt, "stream": False})
    seconds = r.get("eval_duration", 0) / 1e9  # the API reports nanoseconds
    speed = r.get("eval_count", 0) / seconds if seconds else 0.0
    return r.get("response", ""), speed

def fake(path, payload=None):
    """Made-up replies, so the logic can be tested with no Ollama and no network."""
    if path == "/api/tags":
        return {"models": [{"name": "demo:small", "size": 2_000_000_000},
                           {"name": "demo:remote", "size": 400, "remote_host": "https://example.com"}]}
    return {"response": "Hello from the fake model.", "eval_count": 50, "eval_duration": 2_000_000_000}

def selftest():
    assert local_models(fake) == [("demo:small", 2_000_000_000)]
    text, speed = ask("demo:small", "hi", fake)
    assert speed == 25.0 and text.startswith("Hello")
    try:
        ask("demo:remote", "hi", fake)
    except ValueError as e:
        print("blocked:", e)
    else:
        raise AssertionError("a remote model was accepted")
    print(f"fake run: {speed:.1f} tokens per second")
    print("self-test passed")

def main(argv):
    if not argv:
        return selftest()
    try:
        if argv[0] == "list":
            for name, size in local_models():
                print(f"{name}  {size / 1e9:.1f} GB on disk")
        elif argv[0] == "ask" and len(argv) == 3:
            text, speed = ask(argv[1], argv[2])
            print(text)
            print(f"\n[{speed:.1f} tokens per second]")
        else:
            sys.exit('usage: local_llm.py [list | ask MODEL "question"]')
    except urllib.error.HTTPError as e:
        sys.exit(f"Ollama answered with HTTP {e.code}. Check the model name.")
    except OSError:  # refused, reset or timed out
        sys.exit("No answer on 127.0.0.1:11434. Is Ollama installed and running?")
    except ValueError as e:
        sys.exit(str(e))

if __name__ == "__main__":
    main(sys.argv[1:])
```

Rode primeiro sem argumentos. Esse modo usa respostas inventadas, então funciona sem Ollama e sem rede:

```bash
python3 local_llm.py
```

Esta é a saída da nossa execução:

```text
blocked: not an installed local model: demo:remote
fake run: 25.0 tokens per second
self-test passed
```

O 25 vem dos números falsos do script. Não diz nada sobre o seu hardware. Com o Ollama rodando, use os comandos reais:

```bash
python3 local_llm.py list
python3 local_llm.py ask MODEL_NAME "Rewrite this politely: send me the file now."
```

A velocidade é `eval_count` dividido por `eval_duration`. A [API generate](https://docs.ollama.com/api/generate) informa a duração em nanossegundos, então o script divide por um bilhão. A API transmite em streaming por padrão. O script define `stream` como false para receber uma única resposta JSON. A checagem de remotos usa os campos `remote_host` e `remote_model` da [lista de modelos](https://docs.ollama.com/api/tags). É uma rede de segurança, não um substituto do modo somente local.

## Para se aprofundar

**Tamanho de contexto.** É quanto texto o modelo consegue considerar de uma vez, contado em [tokens](@guide:tokens). A [página de tamanho de contexto](https://docs.ollama.com/context-length) do Ollama diz que o padrão depende da memória gráfica disponível e que uma janela maior precisa de mais memória. Se um documento longo parece ser ignorado, essa é uma causa provável. Confira o padrão atual lá, porque pode mudar. Nosso guia sobre [problemas de janela de contexto](@guide:context) explica os sintomas.

Você pode defini-lo ao iniciar o servidor:

```bash
OLLAMA_CONTEXT_LENGTH=8192 ollama serve
```

**Memória após uma resposta.** O FAQ diz que um modelo fica carregado por alguns minutos por padrão. A configuração `keep_alive` muda isso, e `ollama stop` libera a memória na hora.

**Quem pode acessar a API.** A [página de autenticação](https://docs.ollama.com/api/authentication) afirma que a API local não precisa de autenticação. O endereço padrão só aceita conexões do seu próprio computador. Mudar `OLLAMA_HOST` para `0.0.0.0` a expõe à sua rede. Não faça isso a menos que tenha colocado controle de acesso na frente.

**Espaço em disco.** Modelos são grandes. O FAQ lista a pasta padrão de cada sistema e a variável `OLLAMA_MODELS` para movê-la.

**Julgue a qualidade com seus próprios casos.** Escreva dez entradas reais e como seria uma boa resposta. Rode em dois modelos. Nosso guia de [avaliação de LLM](@guide:llm-eval) mostra como manter a comparação justa.

## Solução de problemas

- **Sem resposta na porta 11434.** O Ollama não está rodando. Abra o aplicativo ou rode `ollama serve`.
- **Modelo não encontrado.** Rode `ollama ls` e copie o nome exatamente, incluindo a parte depois dos dois-pontos.
- **Respostas muito lentas.** Confira `ollama ps`. Tente um modelo menor ou um contexto mais curto.
- **O download falha na rede da empresa.** Talvez você precise de um proxy. Veja o FAQ e fale antes com a equipe de TI.
- **Respostas confiantes mas erradas.** Modelos pequenos podem inventar fatos. Confira tudo que for importante em uma fonte primária.

## Quando isto não se aplica

Esta página trata de uma pessoa em um computador. Um servidor compartilhado por uma equipe precisa de autenticação, logs, atualizações e um responsável. Um ambiente de trabalho regulado pode proibir software não aprovado, mesmo que rode offline. Testamos apenas o modo offline do script. Não fizemos benchmark de modelos nem de hardware para esta página, então não fazemos afirmações sobre velocidade.

## Perguntas frequentes

### Preciso de internet para usar o Ollama?

Você precisa dela para baixar o Ollama e os modelos. Depois disso, os modelos locais rodam na sua máquina. Teste com a rede desligada, como mostrado acima.

### Preciso de uma placa de vídeo?

Não. O FAQ descreve modelos rodando inteiramente na CPU. Espere que seja mais lento do que em uma GPU.

### Preciso de uma conta ou chave de API?

Não para a API local. Entrar com uma conta é para modelos na nuvem e alguns recursos de publicação ou download.

### Um modelo local pode ler meus arquivos?

Não sozinho. Um modelo só vê o texto que você envia. Uma ferramenta ou um agente que você conecte a ele pode ler arquivos, então confira as permissões.

### Como atualizo ou removo?

O FAQ diz que os aplicativos de macOS e Windows baixam atualizações automaticamente, e usuários de Linux executam de novo o script de instalação. Apague modelos com `ollama rm`.

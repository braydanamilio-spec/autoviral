---
id: local-llm
title: Faire tourner une IA hors ligne avec Ollama
description: Fais tourner une IA hors ligne avec Ollama : installe, télécharge un modèle, coupe le cloud, vérifie la mémoire et appelle l'API en Python.
order: 210
category: basics
tags: Ollama|Débutants|IA hors ligne
tagkeys: local-llm|beginners
flow: Installer Ollama>Télécharger un modèle>Couper le cloud>Déconnecter et tester>Appeler l'API locale
glance: Adresse locale=127.0.0.1:11434|Internet nécessaire=pour les téléchargements|Vérifier la mémoire=ollama ps
anchors: faire tourner une IA hors ligne|LLM local|Ollama|exécuter un modèle d'IA sur son ordinateur
sources: Démarrage rapide d'Ollama|https://docs.ollama.com/quickstart;;FAQ d'Ollama|https://docs.ollama.com/faq;;Référence de la CLI d'Ollama|https://docs.ollama.com/cli;;API Ollama : generate|https://docs.ollama.com/api/generate;;API Ollama : lister les modèles|https://docs.ollama.com/api/tags;;API Ollama : authentification|https://docs.ollama.com/api/authentication;;Ollama : longueur de contexte|https://docs.ollama.com/context-length;;Ollama sur GitHub|https://github.com/ollama/ollama
related: llm-explained, choosing-an-ai-model, ai-glossary, context, safety
level: Débutant
value: Un client Python en bibliothèque standard qui refuse les modèles distants et mesure la vitesse, avec une estimation de mémoire et une preuve de fonctionnement hors ligne.
format: mini-project
opening: direct-answer
date: 2027-01-28
publish_at: 2027-01-28T10:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Pour faire tourner un modèle d'IA hors ligne, **installe Ollama, télécharge un modèle pendant que tu es connecté, désactive ses fonctions cloud, puis discute avec ce modèle sur ton propre ordinateur**. Le téléchargement nécessite internet. Exécuter un modèle local déjà téléchargé n'envoie pas tes prompts à Ollama, d'après sa [FAQ](https://docs.ollama.com/faq). La suite de cette page montre les étapes, comment prouver que cela marche hors ligne et là où un modèle local te décevra.

La notion de modèle est nouvelle pour toi ? Lis d'abord [ce qu'est un grand modèle de langage](@guide:llm-explained). Tu comprendras pourquoi un simple fichier sur disque peut répondre à des questions.

## Quand un modèle local est le bon choix

Un modèle local est un compromis. Tu gagnes le contrôle sur la destination du texte. Tu renonces au confort et souvent à la qualité des réponses.

| Ta situation | Modèle local | Assistant hébergé |
| --- | --- | --- |
| Pas de connexion fiable | Fonctionne après installation | Ne fonctionne pas |
| Le texte doit rester sur la machine | Bon choix, si le cloud est coupé | Nécessite un accord approuvé |
| Tu as besoin des meilleures réponses | Souvent plus faible | En général le meilleur pari |
| Ordinateur ancien ou modeste | Peut être lent ou ne pas charger | Tourne bien |
| Tu veux l'actualité | Ne sait rien de neuf par lui-même | Dépend du produit |

De bonnes premières tâches : réécrire un paragraphe, résumer de courtes notes, rédiger un message de commit ou expliquer un extrait de code. Ce sont des tâches dont tu peux vérifier le résultat. Pour une comparaison plus large, vois [quel modèle d'IA utiliser](@guide:choosing-an-ai-model).

## Installer Ollama et télécharger un modèle

1. Télécharge l'application pour macOS, Windows ou Linux en suivant le [démarrage rapide](https://docs.ollama.com/quickstart). Le [dépôt GitHub](https://github.com/ollama/ollama) liste aussi des commandes d'installation en terminal. Lis tout script d'installation avant de l'envoyer dans un shell.
2. Ouvre l'application ou démarre-la depuis ton terminal.
3. Choisis un modèle dans la bibliothèque Ollama. Commence par un petit.
4. Télécharge-le et lance-le. Remplace `MODEL_NAME` par le nom exact de la bibliothèque.

```bash
ollama pull MODEL_NAME
ollama run MODEL_NAME
```

Tape `/bye` pour quitter la discussion. Ces commandes aident à gérer ce que tu as :

```bash
ollama ls
ollama ps
ollama stop MODEL_NAME
ollama rm MODEL_NAME
```

`ls` liste les modèles installés. `ps` montre les modèles chargés en mémoire à cet instant. `stop` en décharge un et `rm` le supprime du disque. La liste complète est dans la [référence de la CLI](https://docs.ollama.com/cli).

Chaque modèle a sa propre licence. Qu'Ollama soit open source ne décide pas de ce que tu peux faire de la sortie d'un modèle. Lis la licence du modèle avant tout usage professionnel.

## Est-ce que ça tiendra sur ton ordinateur ?

Une estimation grossière demande deux nombres : le nombre de paramètres du modèle et le nombre de bits stockant chacun. Les poids occupent environ `paramètres × bits ÷ 8` octets.

Prenons 7 milliards de paramètres stockés sur 4 bits chacun. Cela fait 7 000 000 000 × 4 ÷ 8, soit environ 3,5 Go. Sur 8 bits, le même modèle demande environ 7 Go. C'est de l'arithmétique, pas une mesure. L'usage réel est supérieur, car le programme en cours et la conversation ont aussi besoin de mémoire.

Réduire le nombre de bits s'appelle la quantification. Elle rétrécit le fichier et peut coûter un peu de précision. Compare les réponses sur tes propres tâches avant de choisir.

Après avoir chargé un modèle, lance `ollama ps` et lis la colonne du processeur. La FAQ l'explique : tout GPU signifie que le modèle est entièrement en mémoire graphique, tout CPU qu'il est en mémoire système, et une répartition qu'il est partagé entre les deux mémoires. Une exécution répartie ou sur CPU est en général plus lente.

## Couper le cloud, puis le prouver

Ollama peut aussi exécuter des modèles cloud. Ceux-là ne sont pas hors ligne et ton prompt quitte ton ordinateur. Pour utiliser le mode local uniquement, la FAQ propose deux options. Définis `OLLAMA_NO_CLOUD=1`, ou mets ceci dans `~/.ollama/server.json` :

```json
{
  "disable_ollama_cloud": true
}
```

Si le fichier contient déjà des réglages, ajoute la clé à ceux-ci au lieu de remplacer le fichier. Redémarre Ollama ensuite. Tu perds les modèles cloud et la recherche web.

Définir une variable dans un terminal n'atteint pas toujours une application lancée depuis un menu ou comme service. Suis les instructions de la FAQ pour ton système d'exploitation.

Vérifie maintenant l'affirmation par toi-même :

- Télécharge le modèle en étant connecté et lance-le une fois.
- Quitte complètement Ollama, coupe le Wi-Fi et débranche tout câble réseau.
- Redémarre Ollama et lance `ollama ls`. Ton modèle doit apparaître.
- Pose une question avec `ollama run`. Une réponse signifie que cette installation fonctionne sans réseau.
- Ne te reconnecte qu'après avoir vérifié chaque fonction que tu comptes utiliser.

Local ne veut pas dire secret. D'autres logiciels de ton ordinateur, les sauvegardes et l'historique du shell peuvent encore conserver ton texte. Les habitudes pour [utiliser l'IA en sécurité](@guide:safety) et la [checklist d'usage sûr de l'IA](@res:safety) restent valables.

## Appeler le modèle local depuis Python

Ollama sert une API HTTP sur ta machine. Par défaut, il écoute sur `127.0.0.1`, port `11434`. Le script ci-dessous n'utilise que la bibliothèque standard. Il liste les modèles locaux, ignore les entrées qui pointent vers un hôte distant, pose une question et indique la vitesse.

Enregistre-le sous `local_llm.py`.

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

Lance-le d'abord sans argument. Ce mode utilise des réponses inventées, il fonctionne donc sans Ollama et sans réseau :

```bash
python3 local_llm.py
```

Voici la sortie de notre exécution :

```text
blocked: not an installed local model: demo:remote
fake run: 25.0 tokens per second
self-test passed
```

Le 25 vient des nombres factices du script. Il ne dit rien sur ton matériel. Avec Ollama en route, utilise les vraies commandes :

```bash
python3 local_llm.py list
python3 local_llm.py ask MODEL_NAME "Rewrite this politely: send me the file now."
```

La vitesse est `eval_count` divisé par `eval_duration`. L'[API generate](https://docs.ollama.com/api/generate) donne la durée en nanosecondes, donc le script divise par un milliard. L'API diffuse en continu par défaut. Le script met `stream` à false pour obtenir une seule réponse JSON. Le contrôle des modèles distants s'appuie sur les champs `remote_host` et `remote_model` de la [liste des modèles](https://docs.ollama.com/api/tags). C'est un filet de sécurité, pas un remplacement du mode local uniquement.

## Pour aller plus loin

**Longueur de contexte.** C'est la quantité de texte que le modèle peut considérer d'un coup, comptée en [tokens](@guide:tokens). La [page sur la longueur de contexte](https://docs.ollama.com/context-length) d'Ollama indique que la valeur par défaut dépend de la mémoire graphique disponible et qu'une fenêtre plus grande demande plus de mémoire. Si un long document semble ignoré, c'est une cause probable. Vérifie-y la valeur actuelle, car elle peut changer. Notre guide sur les [problèmes de fenêtre de contexte](@guide:context) explique les symptômes.

Tu peux la définir au démarrage du serveur :

```bash
OLLAMA_CONTEXT_LENGTH=8192 ollama serve
```

**Mémoire après une réponse.** La FAQ indique qu'un modèle reste chargé quelques minutes par défaut. Le réglage `keep_alive` change cela, et `ollama stop` le décharge immédiatement.

**Qui peut atteindre l'API.** La [page d'authentification](https://docs.ollama.com/api/authentication) précise que l'API locale ne demande aucune authentification. L'adresse par défaut n'accepte que les connexions venant de ton propre ordinateur. Passer `OLLAMA_HOST` à `0.0.0.0` l'expose à ton réseau. Ne le fais pas sans avoir placé un contrôle d'accès devant.

**Espace disque.** Les modèles sont volumineux. La FAQ liste le dossier par défaut de chaque système et la variable `OLLAMA_MODELS` pour le déplacer.

**Juge la qualité avec tes propres cas.** Écris dix entrées réelles et ce à quoi ressemble une bonne réponse. Exécute-les sur deux modèles. Notre guide sur l'[évaluation de LLM](@guide:llm-eval) montre comment comparer équitablement.

## Dépannage

- **Aucune réponse sur le port 11434.** Ollama ne tourne pas. Ouvre l'application ou lance `ollama serve`.
- **Modèle introuvable.** Lance `ollama ls` et copie le nom exact, y compris la partie après les deux-points.
- **Réponses très lentes.** Vérifie `ollama ps`. Essaie un modèle plus petit ou un contexte plus court.
- **Le téléchargement échoue derrière le réseau d'une entreprise.** Il te faut peut-être un proxy. Consulte la FAQ et demande d'abord à ton service informatique.
- **Réponses assurées mais fausses.** Les petits modèles peuvent inventer des faits. Vérifie tout ce qui compte dans une source primaire.

**Quand ce conseil ne s'applique pas :** Cette page traite d'une personne sur un ordinateur. Un serveur partagé par une équipe a besoin d'authentification, de journaux, de mises à jour et d'un responsable. Un environnement de travail réglementé peut interdire les logiciels non approuvés, même s'ils tournent hors ligne. Nous n'avons testé que le mode hors ligne du script. Nous n'avons mesuré ni modèles ni matériel pour cette page, nous n'affirmons donc rien sur la vitesse.

## Questions fréquentes

### Ai-je besoin d'internet pour utiliser Ollama ?

Il en faut pour télécharger Ollama et les modèles. Ensuite, les modèles locaux tournent sur ta machine. Teste réseau coupé, comme montré plus haut.

### Ai-je besoin d'une carte graphique ?

Non. La FAQ décrit des modèles tournant entièrement sur le CPU. Attends-toi à ce que ce soit plus lent qu'avec un GPU.

### Ai-je besoin d'un compte ou d'une clé d'API ?

Pas pour l'API locale. La connexion à un compte sert aux modèles cloud et à certaines fonctions de publication ou de téléchargement.

### Un modèle local peut-il lire mes fichiers ?

Pas par lui-même. Un modèle ne voit que le texte que tu lui envoies. Un outil ou un agent que tu lui connectes peut lire des fichiers, alors vérifie ses permissions.

### Comment le mettre à jour ou le supprimer ?

La FAQ indique que les applications macOS et Windows téléchargent les mises à jour automatiquement, et que les utilisateurs Linux relancent le script d'installation. Supprime les modèles avec `ollama rm`.

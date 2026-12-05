---
id: mcp-config-errors
title: Serveur MCP non connecté : corriger le JSON de config
description: Serveur MCP qui ne se connecte pas ? Vérifie le chemin du fichier, les champs JSON et les journaux, puis lance un vérificateur Python sur ta configuration.
order: 206
category: agents-tools
tags: MCP|dépannage|Claude Code
tagkeys: mcp|ai-agent
flow: Lire le statut>Trouver le bon fichier>Vérifier le JSON>Lancer la commande>Lire les journaux
glance: Premier contrôle=claude mcp list|Piège classique=url sans type|Après modification=redémarrer le client
anchors: serveur MCP ne se connecte pas|MCP failed to connect|configuration mcp json|claude_desktop_config.json
sources: MCP: Connect to local servers|https://modelcontextprotocol.io/docs/develop/connect-local-servers;;MCP: Debugging|https://modelcontextprotocol.io/docs/tools/debugging;;MCP Inspector|https://modelcontextprotocol.io/docs/tools/inspector;;Claude Code: MCP quickstart and troubleshooting|https://code.claude.com/docs/en/mcp-quickstart;;Claude Code: MCP reference|https://code.claude.com/docs/en/mcp
related: mcp, mcp-server-tutorial, claude-code, prompt-injection
level: Intermédiaire
value: Un vérificateur Python en bibliothèque standard pour les fichiers de configuration MCP, qui n'affiche jamais tes valeurs, avec un exemple cassé exécutable et un tableau des symptômes.
format: troubleshooting
opening: mistake
date: 2027-01-25
publish_at: 2027-01-25T10:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Si ton serveur MCP ne se connecte pas, l'erreur se trouve généralement à l'un de quatre endroits : **le mauvais fichier de configuration, un JSON cassé ou un champ erroné, une commande de lancement qui échoue, ou un client que tu n'as pas redémarré**. Vérifie-les dans cet ordre. Dans Claude Code, commence par `claude mcp list`. Dans Claude Desktop, ouvre la configuration depuis Settings, Developer, Edit Config, puis lis les journaux.

Cette page ne traite que de la réparation. Pour le concept, lis [ce qu'est MCP](@guide:mcp). Pour construire un serveur de zéro, suis le [tutoriel serveur MCP](@guide:mcp-server-tutorial).

## Commence par identifier le symptôme

| Ce que tu vois | Cause probable | Première action |
| --- | --- | --- |
| Claude Code n'affiche aucun serveur MCP | Mauvais dossier, portée ou fichier | Consulte le tableau des fichiers ci-dessous |
| `Failed to connect` | La commande échoue ou l'URL ne répond pas | `claude mcp get <name>`, puis lance la commande toi-même |
| `Pending approval` | Serveur de projet pas encore approuvé | Lance `claude` et approuve |
| `has a "url" but no "type"` | Entrée distante sans type | Ajoute `"type": "http"` (ou `sse`, `ws`) |
| Délai dépassé au démarrage | Première exécution lente, par exemple le téléchargement d'un paquet | Réessaie, ou augmente `MCP_TIMEOUT` |
| Connecté, mais aucun outil | Souvent une variable d'environnement manquante | Lis la documentation du serveur et remplis `env` |
| Serveur absent de Claude Desktop | Syntaxe JSON, mauvais chemin, pas de redémarrage complet | Vérifie la syntaxe, quitte complètement, lis les journaux |

Les lignes concernant Claude Code suivent son [guide de dépannage](https://code.claude.com/docs/en/mcp-quickstart). Les statuts et messages changent d'une version à l'autre : mets d'abord à jour si les tiens diffèrent.

## Modifies-tu le bon fichier ?

| Client et portée | Fichier |
| --- | --- |
| Claude Desktop, macOS | `~/Library/Application Support/Claude/claude_desktop_config.json` |
| Claude Desktop, Windows | `%APPDATA%\Claude\claude_desktop_config.json` |
| Claude Desktop, Linux | `~/.config/Claude/claude_desktop_config.json` |
| Claude Code, local (par défaut) | `~/.claude.json`, sous l'entrée du projet |
| Claude Code, projet | `.mcp.json` à la racine du projet |
| Claude Code, utilisateur | `~/.claude.json`, `mcpServers` au niveau supérieur |

Claude Desktop et Claude Code ne partagent pas ces fichiers. La documentation de Claude Code liste aussi des chemins qu'il ne lit **pas**, notamment `~/.claude/mcp.json` et `~/.claude/.mcp.json`. Un serveur de portée locale appartient au projet où tu l'as ajouté : il semble donc disparaître dans un autre dossier. Ajoute-le de nouveau là-bas, ou utilise `--scope user`.

Tu découvres l'outil ? Vois la [première session avec Claude Code](@guide:claude-code). Note que [CLAUDE.md](@guide:claude-md-project-setup) contient des instructions, pas des définitions de serveurs.

## À quoi ressemble un fichier correct

Ce `.mcp.json`, tiré du guide de démarrage officiel, comporte un serveur distant et un serveur local :

```json
{
  "mcpServers": {
    "claude-code-docs": {
      "type": "http",
      "url": "https://code.claude.com/docs/mcp"
    },
    "playwright": {
      "type": "stdio",
      "command": "npx",
      "args": ["-y", "@playwright/mcp@latest"]
    }
  }
}
```

Les entrées distantes ont besoin de `type` et `url`. Les entrées locales (stdio) ont besoin de `command`, généralement avec `args`, et éventuellement `env`. Claude Code lit une entrée sans `type` comme stdio, d'où l'échec d'une `url` seule. Le guide officiel de Claude Desktop montre des entrées locales avec `command` et `args` : ne présume donc pas qu'une entrée distante copiée de Claude Code y fonctionne.

Erreurs typiques à rechercher :

- Une virgule après le dernier élément, ou des commentaires. Le JSON standard n'autorise ni l'un ni l'autre.
- Des barres obliques inverses simples dans les chemins Windows. Écris `C:\\Users\\name\\data` dans le JSON.
- Toute la ligne de commande dans `command`. Mets-y le programme et chaque argument dans `args`.
- Des chemins relatifs comme `./data`. Le [guide de débogage](https://modelcontextprotocol.io/docs/tools/debugging) prévient que le répertoire de travail peut être indéfini : utilise des chemins absolus.
- La même clé deux fois. L'analyseur de Python ne garde que la dernière, et d'autres analyseurs peuvent faire de même sans rien dire.

Tu préfères ne pas taper le JSON à la main ? Le [générateur de configuration MCP](/fr/apps/mcp-config-generator/) construit le bloc pour ton client.

## Lance le script de diagnostic

Enregistre ceci sous `mcp_check.py`. Il n'utilise que la bibliothèque standard, s'exécute sur ta machine, n'ouvre aucune connexion réseau et ne démarre aucun serveur. Il signale les noms de champs, les noms de serveurs et les numéros de ligne, jamais les valeurs.

```python
import json, os, re, sys

TYPES = {"stdio", "http", "streamable-http", "sse", "ws"}
VAR = re.compile(r"\$\{([A-Za-z_][A-Za-z0-9_]*)(:-[^}]*)?\}")

def check(text, client="code", env=None):
    """client: 'code' (.mcp.json) or 'desktop'. Never returns config values."""
    env = os.environ if env is None else env
    out, dups = [], []

    def pairs(items):
        seen = {}
        for key, value in items:
            if key in seen:
                dups.append(key)
            seen[key] = value
        return seen

    try:
        data = json.loads(text, object_pairs_hook=pairs)
    except json.JSONDecodeError as e:
        return [f"ERROR json: line {e.lineno} column {e.colno}: {e.msg}"]
    out += [f"ERROR duplicate key '{k}': only the last one survives" for k in dups]
    servers = data.get("mcpServers") if isinstance(data, dict) else None
    if not isinstance(servers, dict):
        return out + ["ERROR top level: no 'mcpServers' object"]
    for name, s in servers.items():
        def add(level, msg):
            out.append(f"{level} {name}: {msg}")
        if not isinstance(s, dict):
            add("ERROR", "entry is not an object")
            continue
        kind = s.get("type")
        if kind is not None and (not isinstance(kind, str) or kind not in TYPES):
            add("ERROR", "unknown 'type'")
        if "url" in s and kind in (None, "stdio"):
            add("ERROR", "has 'url' but 'type' is missing or stdio")
        elif kind in (None, "stdio"):
            cmd = s.get("command")
            if not isinstance(cmd, str) or not cmd.strip():
                add("ERROR", "stdio server needs a 'command' string")
            elif " " in cmd and not os.path.isabs(cmd):
                add("WARN", "'command' contains spaces: move arguments into 'args'")
        elif not isinstance(s.get("url"), str) or not s["url"].strip():
            add("ERROR", "remote server needs 'url'")
        args = s.get("args", [])
        if not isinstance(args, list) or not all(isinstance(a, str) for a in args):
            add("ERROR", "'args' must be a list of strings")
            args = []
        envmap = s.get("env", {})
        if not isinstance(envmap, dict) or not all(isinstance(v, str) for v in envmap.values()):
            add("ERROR", "'env' must map names to strings")
            envmap = {}
        headers = s.get("headers", {})
        headers = headers if isinstance(headers, dict) else {}
        fields = [("command", s.get("command")), ("url", s.get("url"))]
        fields += [(f"args[{i}]", a) for i, a in enumerate(args)]
        fields += [(f"env.{k}", v) for k, v in envmap.items()]
        fields += [(f"headers.{k}", v) for k, v in headers.items()]
        for field, value in fields:
            if not isinstance(value, str):
                continue
            if value != value.strip():
                add("WARN", f"{field} has leading or trailing whitespace")
            if field.startswith(("command", "args")) and value.startswith(("./", "../", "~", ".\\")):
                add("WARN", f"{field} is not an absolute path")
            for var, default in VAR.findall(value):
                if client == "desktop":
                    add("WARN", f"{field} uses ${{{var}}}: expansion is documented for Claude Code")
                elif not default and var not in env:
                    add("WARN", f"{field}: variable {var} is not set and has no default")
    return out

SAMPLE = r"""{
  "mcpServers": {
    "files": {"command": "npx -y some-server", "args": "./data"},
    "remote": {"url": "https://example.com/mcp"},
    "db": {"type": "stdio", "command": "node", "args": ["./server.js"],
           "env": {"TOKEN": "${DEMO_TOKEN}"}}
  }
}"""

def selftest():
    found = check(SAMPLE, env={})
    for line in found:
        print(line)
    assert len(found) == 5, found
    assert sum(x.startswith("ERROR") for x in found) == 2
    assert check('{"mcpServers": {},}')[0].startswith("ERROR json: line 1")
    assert "duplicate" in check('{"mcpServers": {}, "mcpServers": {}}')[0]
    good = '{"mcpServers": {"a": {"type": "http", "url": "https://example.com/mcp"}}}'
    assert check(good) == []
    secret = '{"mcpServers": {"a": {"command": "x", "env": {"K": " s3cr3t "}}}}'
    assert "s3cr3t" not in " ".join(check(secret))
    print("self-test passed")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        selftest()
    else:
        with open(sys.argv[1], encoding="utf-8-sig") as f:
            result = check(f.read(), sys.argv[2] if len(sys.argv) > 2 else "code")
        print("\n".join(result) or "No problems found by these checks")
        sys.exit(1 if any(x.startswith("ERROR") for x in result) else 0)
```

Lance d'abord `python3 mcp_check.py` sans argument. Il teste un exemple volontairement cassé intégré au script et doit se terminer par `self-test passed`. Voici la sortie de cette exécution :

```text
WARN files: 'command' contains spaces: move arguments into 'args'
ERROR files: 'args' must be a list of strings
ERROR remote: has 'url' but 'type' is missing or stdio
WARN db: args[0] is not an absolute path
WARN db: env.TOKEN: variable DEMO_TOKEN is not set and has no default
self-test passed
```

Deux erreurs et trois avertissements, à partir de trois entrées cassées. Vérifie ensuite ton propre fichier :

```bash
python3 mcp_check.py .mcp.json code
python3 mcp_check.py "$HOME/Library/Application Support/Claude/claude_desktop_config.json" desktop
```

Le code de sortie vaut 1 quand il y a une `ERROR`. Les lignes `WARN` sont des indices qui peuvent être de fausses alertes. Un résultat propre signifie que la forme paraît correcte, **pas** que le serveur fonctionne. Le script ne lit pas les entrées par projet imbriquées dans `~/.claude.json` ; pour celles-là, utilise `claude mcp get <name>`.

Ne colle pas ta configuration dans une conversation ou un ticket public pour demander de l'aide. Elle peut contenir des tokens. Partage plutôt les lignes du vérificateur.

## Teste la commande de lancement elle-même

Copie `command` et `args` dans un terminal. Le [guide des serveurs locaux](https://modelcontextprotocol.io/docs/develop/connect-local-servers) propose exactement cela. Un programme qui démarre puis attend une entrée est bon signe. Une erreur dit généralement ce qui manque, comme Node.js. N'exécute que des paquets de confiance, car ils tournent avec tes droits.

Si cela marche dans le terminal mais pas dans le client, compare l'environnement :

- Un serveur stdio n'hérite que d'un ensemble limité de variables d'environnement. Transmets ce dont il a besoin via `env`.
- Le client peut ne pas trouver le programme. Lance `which npx` (macOS, Linux) et mets le chemin complet dans `command`.
- Vérifie que la commande affichée par `claude mcp get <name>` est bien celle voulue. Lors d'un ajout en ligne de commande, `--` doit séparer les options de Claude de la commande du serveur.

```bash
claude mcp add --env API_KEY=YOUR_KEY --transport stdio myserver -- npx -y your-server-package
```

`your-server-package` et `YOUR_KEY` sont des valeurs à remplacer. Pour un serveur distant, `curl -I` avec son URL montre s'il répond : `401` ou `403` signifie qu'il faut t'authentifier, tandis que `404` ou `405` peuvent encore signifier que le serveur fonctionne, car de nombreux points d'accès n'acceptent que POST. Sous PowerShell, utilise `curl.exe`.

## Applique le changement et lis les journaux

Claude Code lit `.mcp.json` au démarrage de la session : quitte et relance. Si tu as un jour refusé un serveur de projet, lance `claude mcp reset-project-choices`. Dans Claude Desktop, quitte complètement l'application ; fermer la fenêtre ne suffit pas.

Pour un premier démarrage lent dans Claude Code, augmente la limite de démarrage (en millisecondes) :

```bash
MCP_TIMEOUT=60000 claude
```

Claude Desktop écrit les journaux MCP ici :

```bash
# macOS
tail -n 20 -F ~/Library/Logs/Claude/mcp*.log
# Linux
tail -n 20 -F ~/.config/Claude/logs/mcp*.log
```

```powershell
# Windows
type "$env:AppData\Claude\logs\mcp*.log"
```

`mcp.log` contient les événements et échecs de connexion. `mcp-server-NAME.log` contient le stderr de ce serveur, qui ne se limite pas aux erreurs. Les journaux peuvent contenir des données privées : lis-les avant de les partager.

## Pour aller plus loin

**stdout appartient au protocole.** Un serveur stdio ne doit pas journaliser sur stdout ; un `print()` égaré peut perturber les messages. Journalise sur stderr.

**Teste sans ton client.** [MCP Inspector](https://modelcontextprotocol.io/docs/tools/inspector) se connecte directement à un serveur :

```bash
npx @modelcontextprotocol/inspector node /absolute/path/to/server.js
```

Lors de notre vérification, il exigeait Node.js 22.23.4+, 24.22.1+ ou 26.12.1+. Si Inspector se connecte et pas ton client, regarde la configuration, l'environnement et les journaux du client. Si les deux échouent, regarde le serveur. Sa documentation prévient aussi qu'il peut conserver des secrets de `env` : lis d'abord cette note.

**Variables dans `.mcp.json`.** Claude Code développe `${VAR}` et `${VAR:-default}` dans `command`, `args`, `env`, `url` et `headers`. Une équipe peut ainsi versionner le fichier sans versionner de tokens. Une variable non définie sans valeur par défaut reste en texte littéral et produit un avertissement. Vois la [référence MCP](https://code.claude.com/docs/en/mcp).

**Connecté ne veut pas dire sûr.** Les résultats d'outils sont du texte que lit le modèle : examine les risques d'[injection de prompt](@guide:prompt-injection) et les habitudes pour [utiliser l'IA en sécurité](@guide:safety) avant de donner à des [agents](@guide:agents) un accès en écriture.

## Questions fréquentes

### Pourquoi le serveur fonctionne-t-il dans Claude Desktop mais pas dans Claude Code ?

Ils lisent des fichiers différents. Ajoute aussi le serveur à Claude Code. Sur macOS ou WSL, `claude mcp add-from-claude-desktop` peut importer des entrées.

### Pourquoi mes modifications ne changent-elles rien ?

Vérifie le chemin, puis redémarre le client. Dans Claude Code, lance `claude mcp list` et cherche un avertissement d'analyse ; les entrées mal formées sont ignorées tandis que les autres se chargent.

### Une vérification réussie signifie-t-elle que le serveur se connectera ?

Non. Le script lit du texte. Les problèmes d'identifiants, de paquets, de réseau et de protocole demandent le test de la commande, les journaux ou Inspector.

### Où mettre les clés d'API ?

Dans `env`, pour un fichier que toi seul peux lire, ou, dans Claude Code, derrière une référence `${VAR}`, le bon choix pour un `.mcp.json` partagé. Ne versionne jamais une vraie clé, et révoque toute clé partagée par accident.

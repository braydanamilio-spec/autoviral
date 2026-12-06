# Content gaps from real queries (2026-12-06)

Method: `python3 site/qa/query_gaps.py en|vi [out.md]` asks Google autocomplete (public endpoint, no key) for 28 en / 20 vi seed phrases x question modifiers (how to, vs, free, error, not working, for beginners), then drops every suggestion that an existing article already covers (title, tags, anchors, token overlap >= 60%). Result: en 1,315 distinct suggestions, 530 uncovered; vi 354 suggestions, 89 uncovered. Many are noise (RAG -> "ragdoll", "fine tuning argument for god"), and lexical matching also flags topics we do cover (ai-hallucinations-explained, run-ai-model-offline-ollama exist). **Suggestions show what people type, not how often. No traffic is implied.** Run it monthly and read the table by hand.

## Real gaps worth a piece (no existing article; ordered by how many distinct suggestions)
| Cluster | Examples of real suggestions | Angle that adds new value (our own run/calculation) |
|---|---|---|
| vibe coding (53 en) | "vibe coding tools", "vibe coding tutorial", "vibe coding vs prompt engineering" | A checklist plus a script that scores a generated snippet (tests, secrets, dependencies) before you trust it |
| Claude Code vs other coding assistants (25 en, 7 vi) | "claude code vs codex", "so sanh claude code va github copilot" | Decision table from the vendors' own docs only (pricing pages fetched), no benchmark claims |
| Claude / LLM API cost and errors (20 en) | "claude api how to check usage", "claude api error 400/403", "claude api vs openai api pricing" | Error-code table from the official docs + cost calculator (extends `ai-agent-running-cost`) |
| n8n beyond the basics (41 en, 14 vi) | "n8n pricing", "n8n api", "n8n template", "n8n community edition" | Plan comparison from the n8n pricing page; webhook + API recipe tested locally |
| LLM tokens per second (27 en) | "llm tokens per second", "llm tokens counter" | Local timing script (stdlib) the reader runs on their own machine; we publish only the method |
| system prompt vs user prompt (45 en) | "system prompt vs user prompt", "system prompt claude code" | Side-by-side messages array, runnable role-order demo (extends `system-prompts-explained`) |
| Claude Code habits (25 en) | "claude code best practice", "claude code how to check token usage" | Section of the official docs mapped to our guide; command list checked against `claude --help` |
| vi only: "ai agentic la gi", "ai bi ao giac", "so sanh claude code" | see `site/qa/query_gaps.py vi` | Write natively in vi, not a translation of en |

Held back on purpose: "system prompt leaks / github" (low value, policy risk), anything about money-making with AI (YMYL-ish, no verifiable test).

Pipeline: these rows are seeds for new drafts under `site/drafts/<lang>/` (gate: `seo_gate` >= 85, `article_qa`, `web_gate`). Nothing here is published automatically.

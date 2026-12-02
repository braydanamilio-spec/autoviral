"""Fixture scenes for every template (normal + stress text). Used by render.py --check/--sheet; also the schema reference."""
LONG = "Ein sehr langer Satz mit vielen Wörtern, der trotzdem sauber umbrechen und im Rahmen bleiben muss"
def _sc(v, **k):
    d = dict(v=v, step=2, say="Sample narration for this scene, kept short.", sub="Sample subtitle line for the preview"); d.update(k); return d
SAMPLES = {
 "hookq": [_sc("hookq", text="Why does your AI forget the start of the chat?"), _sc("hookq", text=LONG)],
 "shock": [_sc("shock", word="STOP!", sub="the secret is called TOKENS"), _sc("shock", value="-90%", label="cost with prompt caching", color="green"), _sc("shock", lines=["Your AI forgot", "the start of the chat?"])],
 "versus": [_sc("versus", a=dict(title="Without caching", color="red", items=["Pay full price every time", "Slow answers", "Same text re-read"]),
                b=dict(title="With caching", color="green", items=["Pay ~10% for repeats", "Fast answers", "Reuse the prefix", "Cheaper at scale"])),
            _sc("versus", a=dict(title=LONG[:40], items=[LONG, LONG]), b=dict(title="B", items=[LONG, LONG, "x", "y"]))],
 "beforeafter": [_sc("beforeafter", before=dict(label="BEFORE", text="One huge chat, 180K tokens, slow and costly"), after=dict(label="AFTER", text="Short chats with a summary, 20K tokens, fast")),
                 _sc("beforeafter", before=dict(text=LONG), after=dict(text=LONG))],
 "mythfact": [_sc("mythfact", myth="More words always means a better answer", fact="Clear, short prompts usually win"), _sc("mythfact", myth=LONG, fact=LONG)],
 "steps": [_sc("steps", title="3 STEPS", items=["Open a new chat per task", "Ask for a summary first", "Write short, clear prompts"]),
           _sc("steps", title="RECAP", items=["Text becomes tokens", "The desk has a limit", "The start goes first", "You control it", "Practice daily"], show=3),
           _sc("steps", title=LONG[:30], items=[LONG, LONG, LONG, LONG], check=True, show=2)],
 "code": [_sc("code", title="bash", lines=["$ claude", "> summarize this repo", "# 12 files, 4 modules", "Reading README.md ...", "Done in 3.2s"]),
          _sc("code", title="x", lines=["$ " + "very_long_command_name --with --many --flags --and-options-that-keep-going", "ok"])],
 "race": [_sc("race", title="Tokens per task", unit="K", items=[dict(label="Long chat", value=180), dict(label="Chat + summary", value=40), dict(label="New chat", value=12), dict(label="Cached", value=6)]),
          _sc("race", title="", unit="%", items=[dict(label=LONG[:60], value=88), dict(label="B", value=3), dict(label="C", value=45), dict(label="D", value=45), dict(label="E", value=12), dict(label="F", value=2)])],
 "quote": [_sc("quote", text="Tokens are the currency of every AI conversation.", who="AI Step by Step"), _sc("quote", text=LONG + " " + LONG, who=LONG[:50])],
 "timeline": [_sc("timeline", items=[dict(t="2017", label="Transformers appear"), dict(t="2020", label="GPT-3 scales up"), dict(t="2022", label="Chat goes mainstream"), dict(t="2024", label="Agents take off")]),
              _sc("timeline", items=[dict(t="Mon 10:00", label=LONG), dict(t="Tue", label=LONG), dict(t="Wed", label=LONG), dict(t="Thu", label="x"), dict(t="Fri", label="y")])],
 "flow": [_sc("flow", title="HOW RAG WORKS", nodes=["Question", "Search docs", "Add context", "Answer"]), _sc("flow", nodes=[LONG[:40], LONG[:40], LONG[:40], LONG[:40], LONG[:40]])],
 "mascot": [_sc("mascot", mood="happy", text="Tip: one new chat per task keeps me sharp!"), _sc("mascot", mood="shock", text=LONG), _sc("mascot", mood="think", text="Hmm, what if the desk is full?")],
 "cta": [_sc("cta", title="NEXT EPISODE", hint="Prompt caching: pay less", buttons=["Like", "Comment", "Follow"]), _sc("cta", title=LONG[:30], hint=LONG)],
 "donut": [_sc("donut", pct=68, color="green", label="of the context window is used"), _sc("donut", pct=100, color="red", label=LONG)],
 "gauge": [_sc("gauge", pct=72, color="yellow", label="DESK ALMOST FULL"), _sc("gauge", pct=5, label=LONG)],
 "statgrid": [_sc("statgrid", items=[dict(value="200K", label="tokens of space"), dict(value="~4", label="characters per token"), dict(value="150K", label="words, roughly")]),
              _sc("statgrid", items=[dict(value="1,000,000", label=LONG), dict(value="2", label="b"), dict(value="3", label="c"), dict(value="4", label="d")]),
              _sc("statgrid", items=[dict(value="10x", label="cheaper"), dict(value="5x", label="faster")])],
 "counter": [_sc("counter", value="200,000", label="tokens of space (example)"), _sc("counter", value="≈ 150,000", label=LONG, color="yellow")],
 "chat": [_sc("chat", msgs=[dict(who="user", text="Summarize our chat so far"), dict(who="ai", text="Sure! You asked about tokens, the context window and three tips to save them."), dict(who="user", text="Great, continue")]),
          _sc("chat", msgs=[dict(who="user", text=LONG), dict(who="ai", text=LONG), dict(who="user", text=LONG), dict(who="ai", text=LONG)])],
 "table": [_sc("table", title="MODEL SIZES", cols=["Model", "Context", "Speed"], rows=[["Small", "200K", "Fast"], ["Medium", "200K", "Medium"], ["Large", "1M", "Slow"]]),
           _sc("table", cols=["A", "B", "C", "D"], rows=[[LONG[:20], "2", "3", "4"], ["x", "y", "z", "w"]])],
 "tipcard": [_sc("tipcard", n=1, title="New chat per task", text="Start fresh so old messages do not crowd the desk."), _sc("tipcard", n=3, title=LONG[:50], text=LONG, color="green")],
 "chips": [_sc("chips", words=["I", "love", "arti", "ficial", "intel", "ligence"], label="= 6 TOKENS"), _sc("chips", words=["tokenization", "is", "not", "word", "splitting", "really", "so", "careful"], label="")],
 "iconrow": [_sc("iconrow", title="WHY IT MATTERS", items=[dict(icon="dollar", label="Costs less"), dict(icon="bolt", label="Answers faster"), dict(icon="shield", label="Safer results")]),
             _sc("iconrow", items=[dict(icon="clock", label=LONG[:40]), dict(icon="gear", label="b"), dict(icon="lock", label="c"), dict(icon="doc", label="d"), dict(icon="star", label="e")])],
}
def sample_script(sc_list):
    return {"lang": "en", "series": "AI STEP BY STEP", "ep": "EP 1", "steps": ["ONE", "TWO", "THREE", "FOUR"], "scenes": sc_list}

# ---- illustration kit: scene {"v":"vis","visual":{kind,...},"caption":..,"headline":..}
def _v(kind, cap="KEY PHRASE HERE", head=None, tone="yellow", **p):
    d = _sc("vis", visual=dict(kind=kind, **p), caption=cap, tone=tone)
    if head: d["headline"] = head
    return d
_SEG = [dict(label="Rules", count=8, color="cyan"), dict(label="Chat history", count=30, color="yellow"), dict(label="Your message", count=6, color="green")]
SAMPLES.update({
 "vis_laptop": [_v("laptop", head=["Your AI forgot", "the start of the chat?"], lines=["$ claude", "> what was my first question?", "AI: I can't see it...", "! context full"], status="error", progress=100),
                _v("laptop", lines=["$ " + LONG, "> " + LONG, "ok"], status="ok", title="bash", cap=LONG)],
 "vis_editor": [_v("editor", file="prompt.py", hl=2, lines=["import anthropic", "client = anthropic.Anthropic()", 'msg = client.messages.create(model="claude", max_tokens=200)', "print(msg.content)  # 124 tokens"]),
                _v("editor", lines=["x = " + LONG, "y = 3"])],
 "vis_membar": [_v("membar", label="CONTEXT WINDOW", total=200000, unit=" tok", segments=[dict(label="Rules", value=12000, color="cyan"), dict(label="History", value=110000, color="yellow"), dict(label="You", value=30000, color="green")]),
                _v("membar", label="RAM", total=16, unit=" GB", segments=[dict(label="Model 32 GB", value=32, color="red")])],
 "vis_ctxgrid": [_v("ctxgrid", cells=60, segments=_SEG), _v("ctxgrid", cells=60, drop=12, drop_label="FORGOTTEN", segments=[dict(label="Old messages", count=20, color="yellow"), dict(label="Newer", count=40, color="green")]),
                 _v("ctxgrid", cells=40, cols=20, segments=_SEG[:2])],
 "vis_tokenize": [_v("tokenize", pieces=["I", "love", "arti", "ficial", "intel", "ligence"], text="I love artificial intelligence"), _v("tokenize", pieces=["tokenization", "is", "not", "word", "splitting", "really", "so", "careful", "okay"], count_label=LONG[:30])],
 "vis_bits": [_v("bits", token="arti", id=5699, bits="0001011001000011"), _v("bits", token="intelligence", id=123456, bits="01" * 12, label=LONG[:40])],
 "vis_network": [_v("network", layers=[3, 5, 5, 2], **{"in": "TOKENS IN", "out": "NEXT TOKEN"}), _v("network", layers=[4, 6, 6, 6, 3], **{"in": LONG[:30], "out": LONG[:30]})],
 "vis_cpugpu": [_v("cpugpu", a=dict(name="CPU", cores=8, color="orange", note="few strong cores"), b=dict(name="GPU", cores=2000, color="green", note="thousands of tiny cores")), _v("cpugpu", a=dict(name="A", cores=4, note=LONG), b=dict(name="B", cores=22000, note=LONG))],
 "vis_flowicons": [_v("flowicons", nodes=[dict(icon="user", label="Your message"), dict(icon="tokens", label="Tokens"), dict(icon="brain", label="Model"), dict(icon="file", label="Answer")]),
                   _v("flowicons", nodes=[dict(icon="api", label=LONG[:30]), dict(icon="agent", label="Agent"), dict(icon="db", label="Database"), dict(icon="cloud", label="Cloud"), dict(icon="key", label="Key")])],
 "vis_bars": [_v("bars", unit=" tok", log=True, items=[dict(label="Hi", value=1), dict(label="A tweet", value=70), dict(label="A page", value=500), dict(label="A book", value=120000)]),
              _v("bars", unit=" GB", limit=dict(value=16, label="RAM 16 GB"), items=[dict(label="32-bit", value=32, color="red", note="4 bytes each"), dict(label="16-bit", value=16), dict(label="8-bit", value=8), dict(label=LONG[:50], value=4)])],
 "vis_equation": [_v("equation", terms=[dict(t="8B", s="weights"), "×", dict(t="4 bytes", s="each"), "=", dict(t="32 GB")]), _v("equation", terms=["1 token", "≈", "4 chars", "≈", "0.75 word", "=", LONG[:20]])],
 "vis_cache": [_v("cache", unit="$", saved="-90%", rows=[dict(label="System prompt + docs", hit=False, cost="0.30"), dict(label="Same prompt again", hit=True, cost="0.03"), dict(label=LONG[:40], hit=True, cost="0.03")]),
               _v("cache", rows=[dict(label="a", hit=False, cost="1"), dict(label="b", hit=True, cost="2"), dict(label="c", hit=True, cost="3"), dict(label="d", hit=True, cost="4")])],
 "vis_agent": [_v("agent_loop", nodes=["THINK", "USE TOOL", "OBSERVE", "ANSWER"], center="AGENT"), _v("agent_loop", nodes=[LONG[:20], "B", "C"], center="X")],
 "vis_donut": [_v("donut", pct=68, label="of the desk is used", color="green"), _v("counter", value="200,000", label="tokens of space")],
})

# ---- brand logos / honest mockups
def _b(kind, say, cap="KEY PHRASE HERE", **p):
    d = _sc("vis", visual=dict(kind=kind, **p), caption=cap); d["say"] = say; d["sub"] = say; return d
SAMPLES.update({
 "vis_brands": [_b("brands", "It happens in ChatGPT, Claude, Gemini.", items=["chatgpt", "claude", "gemini"]), _b("brands", "Cursor, VS Code, Hugging Face, NVIDIA.", items=["cursor", "vscode", "huggingface", "nvidia"]),
                _b("brands", LONG, items=["groq", "xai", "openrouter", "lmstudio", "cloudflare"])],
 "vis_chatui": [_b("chatui", "Ask ChatGPT.", brand="chatgpt", msgs=[dict(who="user", text="Summarize our chat in 5 bullets."), dict(who="ai", text="Goals, decisions, files, open tasks, next step.")]),
                _b("chatui", "Ask.", msgs=[dict(who="user", text=LONG), dict(who="ai", text=LONG), dict(who="user", text=LONG)])],
 "vis_cliagent": [_b("cli_agent", "Open Claude Code in your terminal.", brand="claude-code", prompt="fix the login bug", steps=["Read(login.py)", "Edit(login.py)", "Run tests: 12 passed"]),
                  _b("cli_agent", "x", prompt=LONG, steps=[LONG, "b", "c", "d"])],
 "vis_strip": [_b("laptop", "Docker, Python, GitHub and Claude Code.", lines=["$ docker compose up", "ok"], status="ok"), _b("editor", "Python in Cursor and VS Code, with GitHub Copilot.", lines=["print('hi')"])],
})

# ---- real screenshots (assets/shots)
def _s(sid, cap="KEY PHRASE HERE", **p):
    d = _sc("vis", shot=dict(id=sid, **p)); d["caption"] = cap; return d
SAMPLES.update({
 "vis_shot": [_s("ep1-context-window-docs"), _s("ep2-caching-pricing-docs", zoom=1.6), _s("gh-claude-code-repo"), _s("ep3-claudemd-real-excerpt", frame="none"), _s("setup-github-api-repo"),
              _s("ep4-agents-effective-agents", cap=LONG, zoom=2.2), _s("does-not-exist")],
})

SAMPLES.update({"vis_sources": [_sc("vis", visual=dict(kind="sources", items=[dict(shot="ep1-context-window-docs"), dict(label="Our own measurement", publisher="AutoViral", host="repo/benchmarks", date="2026-12-02")]), caption="SOURCES"),
                                _sc("vis", visual=dict(kind="sources", items=[dict(label=LONG, publisher=LONG, host=LONG, date="2026-12-02")] * 3), caption=LONG)]})

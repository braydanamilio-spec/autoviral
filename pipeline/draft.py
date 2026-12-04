#!/usr/bin/env python3
"""Content drafter: story -> fact sheet (1 LLM call, English) -> per-language package (1 call/lang: blog JSON + Short scene JSON + Long scene JSON + metadata).
Providers: fixture (offline tests), gemini (recommended, free key), openai_compat (Groq/OpenRouter/Mistral free tiers), inbox (Claude routine/session via files).
Usage: draft.py --story <id> [--provider gemini] [--langs en,vi] | draft.py --auto [--max 1] | draft.py --selftest"""
from __future__ import annotations
import json, os, re, string, sys, time, urllib.request, urllib.error
import common as C
import keywords as K
import gates as GT
import state as ST

G = K.G
PROMPTS = os.path.join(C.ROOT, "prompts")
LANG_NAME = {"en": "English", "vi": "Vietnamese", "pt-BR": "Brazilian Portuguese", "de": "German", "fr": "French"}


class DraftError(Exception):
    pass


class Pending(Exception):
    """Provider has no answer yet (inbox provider): leave the story queued."""


def _tpl(name, **kw):
    return string.Template(open(os.path.join(PROMPTS, name), encoding="utf-8").read()).safe_substitute(**kw)


def parse_json(raw: str):
    s = raw.strip()
    s = re.sub(r"^```(?:json)?\s*|\s*```$", "", s)
    try:
        return json.loads(s)
    except ValueError:
        a, b = s.find("{"), s.rfind("}")
        if a >= 0 and b > a:
            try:
                return json.loads(s[a:b + 1])
            except ValueError:
                pass
        raise DraftError("provider returned invalid/truncated JSON")


# ------------------------------------------------------------------ providers
class Provider:
    name = "base"
    def complete(self, system, prompt, kind, key, ctx=None) -> str:
        raise NotImplementedError


class QuotaExhausted(DraftError):
    """Daily free-tier quota is gone: abort the whole run (retrying only burns minutes)."""


def _post_json(url, body, headers, timeout=180, retries=4):
    import budget
    for i in range(retries):
        budget.note_llm(1)                                   # count real HTTP requests, not estimates
        req = urllib.request.Request(url, json.dumps(body).encode(), {"Content-Type": "application/json", "User-Agent": C.UA, **headers})
        try:
            with urllib.request.urlopen(req, timeout=timeout) as r:
                return json.load(r)
        except urllib.error.HTTPError as e:
            txt = e.read()[:400].decode("utf-8", "replace")
            if e.code == 429 and re.search(r"(?i)per.?day|daily|PerDay", txt):
                raise QuotaExhausted("LLM daily quota exhausted: " + txt[:120])
            if e.code in (429, 500, 502, 503, 504) and i < retries - 1:
                ra = e.headers.get("Retry-After", "")
                time.sleep(min(120, max(int(ra) if ra.isdigit() else 0, 60 if e.code == 429 else 10 * (i + 1))))
                continue
            raise DraftError("LLM HTTP %s %s" % (e.code, txt[:160]))
        except (urllib.error.URLError, TimeoutError) as e:
            if i == retries - 1: raise DraftError("LLM network error %s" % e)
            time.sleep(5 * (i + 1))


class GeminiProvider(Provider):
    """Google AI Studio free tier. Key from env GEMINI_API_KEY (sent in a header, never in the URL). Paces calls (default 7 s => <=8 RPM)."""
    name = "gemini"
    def __init__(self, model=None, gap=7.0):
        self.key = os.environ.get("GEMINI_API_KEY")
        if not self.key: raise DraftError("GEMINI_API_KEY not set")
        self.model, self.gap, self.last = model or os.environ.get("GEMINI_MODEL", "gemini-2.5-flash"), gap, 0.0
    def complete(self, system, prompt, kind, key, ctx=None):
        wait = self.last + self.gap - time.time()
        if wait > 0: time.sleep(wait)
        self.last = time.time()
        r = _post_json("https://generativelanguage.googleapis.com/v1beta/models/%s:generateContent" % self.model,
                       {"systemInstruction": {"parts": [{"text": system}]}, "contents": [{"role": "user", "parts": [{"text": prompt}]}],
                        "generationConfig": {"temperature": 0.4, "responseMimeType": "application/json", "maxOutputTokens": 16000}},
                       {"x-goog-api-key": self.key})
        try:
            if r["candidates"][0].get("finishReason") not in (None, "STOP"):
                raise DraftError("Gemini finishReason=%s (truncated/blocked output)" % r["candidates"][0].get("finishReason"))
            return "".join(p.get("text", "") for p in r["candidates"][0]["content"]["parts"])
        except (KeyError, IndexError):
            raise DraftError("Gemini returned no candidates (safety block or quota): %s" % json.dumps(r)[:200])


class OpenAICompatProvider(Provider):
    """Any OpenAI-compatible free tier (Groq, OpenRouter ':free' models, Mistral La Plateforme, local Ollama). Env: LLM_BASE_URL, LLM_API_KEY, LLM_MODEL."""
    name = "openai_compat"
    def __init__(self, gap=4.0):
        self.base, self.key, self.model = os.environ.get("LLM_BASE_URL", "").rstrip("/"), os.environ.get("LLM_API_KEY", ""), os.environ.get("LLM_MODEL", "")
        if not (self.base and self.model): raise DraftError("LLM_BASE_URL / LLM_MODEL not set")
        self.gap, self.last = gap, 0.0
    def complete(self, system, prompt, kind, key, ctx=None):
        wait = self.last + self.gap - time.time()
        if wait > 0: time.sleep(wait)
        self.last = time.time()
        r = _post_json(self.base + "/chat/completions", {"model": self.model, "temperature": 0.4, "response_format": {"type": "json_object"},
                       "messages": [{"role": "system", "content": system}, {"role": "user", "content": prompt}]},
                       {"Authorization": "Bearer " + self.key})
        return r["choices"][0]["message"]["content"]


class InboxProvider(Provider):
    """File hand-off for a Claude scheduled routine / session: writes pipeline/inbox/<key>.prompt.md, reads pipeline/inbox/<key>.response.json."""
    name = "inbox"
    def __init__(self, folder=None):
        self.dir = folder or os.path.join(C.ROOT, "inbox")
    def complete(self, system, prompt, kind, key, ctx=None):
        os.makedirs(self.dir, exist_ok=True)
        resp = os.path.join(self.dir, key + ".response.json")
        if os.path.exists(resp):
            return open(resp, encoding="utf-8").read()
        p = os.path.join(self.dir, key + ".prompt.md")
        if not os.path.exists(p):
            open(p, "w", encoding="utf-8").write("# SYSTEM\n" + system + "\n\n# USER\n" + prompt + "\n\n# Reply with ONE JSON object saved as %s.response.json\n" % key)
        raise Pending(key)


# ------------------------------------------------------------------ fixture (offline)
FIXTURE_STORY = {"id": "s-fixture01", "title": "Acme releases Model X with a huge context window", "url": "https://example.com/news/model-x", "score": 80, "priority": "breaking", "breaking": True}
FIXTURE_ITEMS = [
    {"id": "i1", "source": "t", "org": "acme", "category": "official_blog", "lang": "en", "title": "Acme releases Model X with a huge context window", "url": "https://example.com/news/model-x",
     "summary": "Acme today announced Model X, a new language model for developers.", "published": "2026-12-01T10:00:00Z", "first_seen": "2026-12-01T10:05:00Z"},
    {"id": "i2", "source": "t", "org": "acme", "category": "official_blog", "lang": "en", "title": "Model X is now available in the Acme API", "url": "https://example.com/news/model-x-api",
     "summary": "Developers can try Model X in the API starting today.", "published": "2026-12-01T11:00:00Z", "first_seen": "2026-12-01T11:05:00Z"}]

FX = {  # per-language canned sentences (test-only content; every bundle is flagged fixture=true and can never be published)
 "en": dict(intro="This guide explains a new release in plain language so that you can decide quickly whether it matters for your own work.", new="The company announced the new model and made it available for developers through its programming interface [c1][c2].", why="For beginners this matters because larger working memory means the assistant can read longer documents in one go [c3].", try_="You can open the developer console, pick the new model from the list and test it with a short document of your own.", faq_q="Is it free to use?", faq_a="Check the official pricing page, because limits and prices can change at any time.", hook=["The new model is out.", "What changes for you?"], hook_say="A new model just landed, and here is what it means for you.", stamp_word="NEW!", stamp_sub="Model X is available today", big_label="the new release", big_say="The company says the model is now available in its programming interface.", q_text="WHY CARE?", q_say="So why should a beginner care about this release?", c_title="TRY IT", c_items=["Open the console", "Pick Model X", "Test a short file"], c_say="Try it in three steps, and start with a short file of your own.", r_title="RECAP", r_items=["New model is out", "It is in the API", "Test it small"], r_say="To recap, the model is new, it is available now, and you can test it with a small file.", n_title="FOLLOW US", n_hint="More AI news weekly", n_say="Follow the channel to get the next update as soon as it is out."),
 "vi": dict(intro="Bài này giải thích một bản phát hành mới bằng ngôn ngữ dễ hiểu để bạn nhanh chóng biết nó có liên quan đến công việc của mình hay không.", new="Công ty đã công bố mô hình mới và cho các nhà phát triển dùng qua giao diện lập trình của họ [c1][c2].", why="Với người mới, điều này quan trọng vì bộ nhớ làm việc lớn hơn giúp trợ lý đọc được tài liệu dài hơn trong một lần [c3].", try_="Bạn có thể mở bảng điều khiển dành cho nhà phát triển, chọn mô hình mới trong danh sách và thử với một tài liệu ngắn của mình.", faq_q="Có miễn phí không?", faq_a="Hãy xem trang giá chính thức, vì giới hạn và giá có thể thay đổi bất cứ lúc nào.", hook=["Mô hình mới đã ra mắt.", "Bạn được gì từ nó?"], hook_say="Một mô hình mới vừa ra mắt, và đây là điều nó có nghĩa với bạn.", stamp_word="MỚI!", stamp_sub="Model X có từ hôm nay", big_label="bản phát hành mới", big_say="Công ty cho biết mô hình đã có sẵn trong giao diện lập trình của họ.", q_text="VÌ SAO QUAN TRỌNG?", q_say="Vậy vì sao người mới nên quan tâm đến bản phát hành này?", c_title="DÙNG THỬ", c_items=["Mở bảng điều khiển", "Chọn Model X", "Thử một tệp ngắn"], c_say="Hãy thử qua ba bước và bắt đầu với một tệp ngắn của riêng bạn.", r_title="TÓM TẮT", r_items=["Mô hình mới ra mắt", "Đã có trong API", "Thử từ nhỏ"], r_say="Tóm lại, mô hình này mới, đã có sẵn và bạn có thể thử với một tệp nhỏ.", n_title="THEO DÕI", n_hint="Tin AI mỗi tuần", n_say="Hãy theo dõi kênh để nhận bản tin tiếp theo ngay khi có."),
 "pt-BR": dict(intro="Este guia explica um lançamento novo em linguagem simples para que você decida rapidamente se ele importa para o seu trabalho.", new="A empresa anunciou o novo modelo e o disponibilizou para desenvolvedores por meio da sua interface de programação [c1][c2].", why="Para quem está começando, isso importa porque uma memória de trabalho maior permite que o assistente leia documentos mais longos de uma só vez [c3].", try_="Você pode abrir o console de desenvolvedor, escolher o novo modelo na lista e testar com um documento curto que seja seu.", faq_q="É grátis?", faq_a="Veja a página oficial de preços, porque os limites e os valores podem mudar a qualquer momento.", hook=["O novo modelo chegou.", "O que muda para você?"], hook_say="Um novo modelo acabou de chegar, e veja o que isso significa para você.", stamp_word="NOVO!", stamp_sub="Model X disponível hoje", big_label="o novo lançamento", big_say="A empresa diz que o modelo já está disponível na sua interface de programação.", q_text="POR QUE IMPORTA?", q_say="Então por que um iniciante deveria se importar com este lançamento?", c_title="TESTE", c_items=["Abra o console", "Escolha o Model X", "Teste um arquivo curto"], c_say="Teste em três passos e comece com um arquivo curto que seja seu.", r_title="RESUMO", r_items=["Modelo novo no ar", "Já está na API", "Teste pequeno"], r_say="Resumindo, o modelo é novo, já está disponível e você pode testar com um arquivo pequeno.", n_title="SIGA O CANAL", n_hint="Notícias de IA toda semana", n_say="Siga o canal para receber a próxima novidade assim que ela sair."),
 "de": dict(intro="Dieser Beitrag erklärt eine neue Veröffentlichung in einfacher Sprache, damit du schnell entscheiden kannst, ob sie für deine Arbeit wichtig ist.", new="Das Unternehmen hat das neue Modell angekündigt und für Entwickler über seine Programmierschnittstelle bereitgestellt [c1][c2].", why="Für Einsteiger ist das wichtig, weil ein größeres Arbeitsgedächtnis dem Assistenten erlaubt, längere Dokumente auf einmal zu lesen [c3].", try_="Du kannst die Entwicklerkonsole öffnen, das neue Modell aus der Liste wählen und es mit einem kurzen eigenen Dokument testen.", faq_q="Ist es kostenlos?", faq_a="Schau auf die offizielle Preisseite, denn Grenzen und Preise können sich jederzeit ändern.", hook=["Das neue Modell ist da.", "Was ändert sich für dich?"], hook_say="Ein neues Modell ist gerade erschienen, und das bedeutet es für dich.", stamp_word="NEU!", stamp_sub="Model X ist heute verfügbar", big_label="die neue Version", big_say="Das Unternehmen sagt, dass das Modell jetzt in seiner Programmierschnittstelle verfügbar ist.", q_text="WARUM WICHTIG?", q_say="Warum sollte sich ein Einsteiger für diese Veröffentlichung interessieren?", c_title="AUSPROBIEREN", c_items=["Konsole öffnen", "Model X wählen", "Kurze Datei testen"], c_say="Probiere es in drei Schritten aus und beginne mit einer kurzen eigenen Datei.", r_title="FAZIT", r_items=["Neues Modell ist da", "Schon in der API", "Klein testen"], r_say="Kurz gesagt, das Modell ist neu, ist jetzt verfügbar und du kannst es mit einer kleinen Datei testen.", n_title="FOLGE UNS", n_hint="KI-News jede Woche", n_say="Folge dem Kanal, damit du das nächste Update sofort bekommst."),
 "fr": dict(intro="Ce guide explique une nouveauté en langage simple pour que vous puissiez décider rapidement si elle compte pour votre travail.", new="L'entreprise a annoncé le nouveau modèle et l'a mis à la disposition des développeurs par le biais de son interface de programmation [c1][c2].", why="Pour les débutants, cela compte parce qu'une mémoire de travail plus grande permet à l'assistant de lire des documents plus longs en une seule fois [c3].", try_="Vous pouvez ouvrir la console développeur, choisir le nouveau modèle dans la liste et le tester avec un court document à vous.", faq_q="Est-ce gratuit ?", faq_a="Consultez la page officielle des tarifs, car les limites et les prix peuvent changer à tout moment.", hook=["Le nouveau modèle est là.", "Ce qui change pour vous"], hook_say="Un nouveau modèle vient de sortir, et voici ce que cela signifie pour vous.", stamp_word="NOUVEAU !", stamp_sub="Model X disponible aujourd'hui", big_label="la nouvelle version", big_say="L'entreprise indique que le modèle est désormais disponible dans son interface de programmation.", q_text="POURQUOI C'EST UTILE ?", q_say="Alors pourquoi un débutant devrait-il s'intéresser à cette sortie ?", c_title="ESSAYER", c_items=["Ouvrir la console", "Choisir Model X", "Tester un petit fichier"], c_say="Essayez en trois étapes et commencez avec un petit fichier à vous.", r_title="RÉSUMÉ", r_items=["Nouveau modèle sorti", "Déjà dans l'API", "Tester en petit"], r_say="En résumé, le modèle est nouveau, il est disponible et vous pouvez le tester avec un petit fichier.", n_title="SUIVEZ-NOUS", n_hint="Actu IA chaque semaine", n_say="Suivez la chaîne pour recevoir la prochaine actualité dès sa sortie.")}


def fixture_bundle(story, items, fs, lang):
    t, g = FX[lang], G["sections"][lang]
    urls = [i["url"] for i in items]
    body = "\n\n".join([t["intro"], "## " + g["new"], t["new"], "## " + g["why"], t["why"], "## " + g["deeper"], "### " + t["c_title"] + "\n\n" + t["why"] + " 3.", "### " + t["r_title"] + "\n\n" + t["why"], "## " + g["try"], t["try_"], "## " + g["week"], "\n".join("- [ ] " + x for x in t["c_items"]), "## " + g["unknown"], t["faq_a"], "## " + g["faq"], "### " + t["faq_q"], t["faq_a"],
                        "## " + g["sources"], "\n".join("- " + u for u in urls), G["article_note"][lang]])
    st = G["steps"][lang]
    sc = [{"v": "hook", "step": 0, "lines": t["hook"], "say": t["hook_say"]},
          {"v": "stamp", "step": 0, "word": t["stamp_word"], "sub": t["stamp_sub"], "say": t["new"].split(" [")[0] + "."},
          {"v": "big", "step": 1, "value": "NEW", "label": t["big_label"], "sub": t["stamp_sub"], "say": t["big_say"]},
          {"v": "question", "step": 1, "text": t["q_text"], "sub": t["stamp_sub"], "say": t["q_say"]},
          {"v": "checklist", "step": 2, "show": 1, "title": t["c_title"], "items": t["c_items"], "sub": t["c_items"][0], "say": t["c_say"]},
          {"v": "recap", "step": 3, "title": t["r_title"], "items": t["r_items"], "sub": t["r_title"], "say": t["r_say"]},
          {"v": "stamp", "step": 3, "word": g["sources"].upper()[:12], "sub": "example.com", "say": t["r_say"]},
          {"v": "next", "step": 3, "title": t["n_title"], "hint": t["n_hint"], "sub": t["n_hint"], "say": t["n_say"]}]
    chap = [{"title": "Intro", "intro": True, "scenes": [{"v": "title", "lines": ["NEW", "RELEASE"], "tag": t["stamp_sub"][:30], "say": t["hook_say"]}, {"v": "quote", "tag": g["new"].upper()[:20], "text": t["stamp_sub"], "say": t["intro"]}]},
            {"title": g["new"], "scenes": [{"v": "points", "title": g["new"][:24], "items": t["r_items"], "say": t["new"].replace("[c1][c2]", "")}]},
            {"title": g["why"], "scenes": [{"v": "flow", "title": g["why"][:24], "nodes": t["c_items"], "caption": t["stamp_sub"], "say": t["why"].replace("[c3]", "")}]},
            {"title": g["try"], "scenes": [{"v": "stat", "value": "3", "label": t["c_title"], "say": t["try_"]}]},
            {"title": t["r_title"], "scenes": [{"v": "points", "title": t["r_title"], "items": t["r_items"], "say": t["r_say"] + " " + t["n_say"]}]}]
    meta = build_meta_fields(story, items, lang, {"yt_title": G["title_templates"][lang].format(E="Model X"), "seo_title": G["title_templates"][lang].format(E="Model X")[:60], "meta_description": t["intro"][:158].rsplit(" ", 1)[0] + "."}, urls)
    return {"fixture": True, "claims": fs["claims"], "article": {"title": meta["seo_title"], "description": meta["meta_description"][:160], "slug": "model-x-whats-new-" + lang.lower().replace("-", ""), "body_md": body},
            "value": {"format": "qa", "elements": ["table"], "notes": "fixture", "limits": t["faq_a"], "tested": "untested template"}, "short": {"title": meta["yt_title"], "steps": st, "scenes": sc}, "long": {"title": meta["yt_title"], "thumb": {"line1": "MODEL X", "line2": "IS HERE", "badge": "!", "tag": "AI NEWS"}, "chapters": chap}, "meta": meta}


class FixtureProvider(Provider):
    name = "fixture"
    def factsheet(self, story, items):
        cl = [{"id": "c%d" % (i + 1), "text": txt, "source_url": it["url"], "section": sec, "verified": "2026-12-02"} for i, (it, txt, sec) in enumerate(
            [(items[0], "Acme announced Model X", "new"), (items[-1], "Model X can be used through the Acme API", "new"), (items[0], "A larger context lets a model read longer documents", "why"), (items[-1], "Developers can test it with a short document", "try")])]
        return {"headline": story["title"], "topic_summary": "Fixture", "claims": cl, "how_to_try": [], "unknowns": []}
    def complete(self, system, prompt, kind, key, ctx=None):
        fs = self.factsheet(ctx["story"], ctx["items"])
        if kind == "critic":
            return json.dumps({"scores": {k: 1 for k in GT.CRITERIA}, "reasons": ["fixture critic: not a real review"]})
        return json.dumps(fs if kind == "master" else {k: v for k, v in fixture_bundle(ctx["story"], ctx["items"], fs, ctx["lang"]).items() if k in ("article", "short", "long", "meta", "value")})


# ------------------------------------------------------------------ pipeline
def build_meta_fields(story, items, lang, given, urls):
    """Complete + sanitise metadata: deterministic fallback for invalid fields, mandatory footer (sources + AI disclosure)."""
    det = K.build_meta(story, items, lang)
    vocab = K.story_vocab(story, items, lang)
    m = dict(given or {})
    m.setdefault("seo_title", det["seo"]["title"]); m.setdefault("yt_title", det["youtube"]["title"])
    m.setdefault("meta_description", ""); m.setdefault("yt_description", "")
    m["yt_tags"], _rej = K.validate_tags(m.get("yt_tags") or [], vocab, lang)
    if len(m["yt_tags"]) < 5: m["yt_tags"] = det["tags"]
    hs = [h for h in (m.get("hashtags") or []) if re.match(r"^#[^\W_]+$", h, re.U)][:3]
    m["hashtags"] = hs or det["youtube"]["hashtags"]
    m["fb_hashtags"] = [h for h in (m.get("fb_hashtags") or []) if re.match(r"^#[^\W_]+$", h, re.U)][:5] or det["facebook"]["hashtags"]
    desc = m["yt_description"].strip()
    if "Sources" not in desc and not any(u in desc for u in urls):
        desc += "\n\n" + G["sections"][lang]["sources"] + ":\n" + "\n".join(urls[:4])
    if G["disclosure"][lang] not in desc:
        desc += "\n\n" + G["disclosure"][lang]
    m["yt_description"] = (desc if len(desc) <= 4900 else desc[:4600].rstrip() + "\n\n" + G["disclosure"][lang])
    m["containsSyntheticMedia"] = True
    m["human_review_required"] = True
    m["language"] = lang
    return m


def validate_factsheet(fs, urls):
    ok = {C.norm_url(u) for u in urls}
    cl = fs.get("claims") if isinstance(fs, dict) else None
    if not cl or len(cl) < 3: raise DraftError("fact sheet needs >=3 claims")
    seen = set()
    for c in cl:
        if C.norm_url(c.get("source_url", "")) not in ok: raise DraftError("claim %s cites a URL outside the story sources" % c.get("id"))
        if not c.get("text") or c["id"] in seen: raise DraftError("bad claim " + str(c.get("id")))
        seen.add(c["id"])
        c.setdefault("verified", C.now().strftime("%Y-%m-%d"))
    return fs


def _is_corroborated(items):
    return len({C.norm_url(i["url"]) for i in items}) >= 2


def draft_story(story, items, provider, langs, fulltexts=None, base=None, cfg=None, sig=None, log=print):
    cfg = cfg or C.load(os.path.join(C.ROOT, "config.json"))
    sid = story["id"]
    urls = sorted({i["url"] for i in items} | {story["url"]})
    ST.ensure_story(story, langs, base)
    for k, a0 in ST.load_story(sid, base)["artifacts"].items():   # retry previously failed artifacts
        if a0["state"] == "failed" and k.split(".")[0] in langs:
            ST.set_state(sid, k, "queued", note="retry", base=base)
    d = ST.dir_for(sid, base)
    system = open(os.path.join(PROMPTS, "system.md"), encoding="utf-8").read()
    fs_path = os.path.join(d, "factsheet.json")
    fs = C.load(fs_path)
    if not fs:
        material = "\n".join("- [%s] %s — %s (%s)" % (i["org"], i["title"], i.get("summary", "")[:300], i["url"]) for i in items[:10])
        raw = provider.complete(system, _tpl("master.md", headline=story["title"], urls="\n".join(urls), material=material), "master", sid + ".master", {"story": story, "items": items})
        fs = validate_factsheet(parse_json(raw), urls)
        C.save_if_changed(fs_path, fs)
    res = {}
    for lang in langs:
        if all(ST.load_story(sid, base)["artifacts"]["%s.%s" % (lang, k)]["state"] != "queued" for k in ST.KINDS):
            continue
        kw = K.build_meta(story, items, lang, sig)
        recent = GT.recent_history(lang, exclude_sid=sid, base=base)
        fmt_hint = GT.suggest_format(recent, sid)
        avoid = "; ".join("%s | %s | opens: %s" % (r.get("format") or "?", r.get("title", "")[:50], r.get("first", "")[:60]) for r in recent) or "(none yet)"
        sec = G["sections"][lang]
        prompt = _tpl("adapt.md", lang=lang, lang_name=LANG_NAME[lang], channel=cfg["channels"][lang], factsheet=json.dumps(fs, ensure_ascii=False),
                      primary=kw["keywords"]["primary"], secondary=", ".join(kw["keywords"]["secondary"][:8]), h_new=sec["new"], h_why=sec["why"], h_try=sec["try"],
                      h_faq=sec["faq"], h_deeper=sec["deeper"], h_week=sec["week"], h_unknown=sec["unknown"], h_sources=sec["sources"], urls="\n".join(urls), article_note=G["article_note"][lang], disclosure=G["disclosure"][lang],
                      formats=", ".join(GT.FORMATS), suggested_format=fmt_hint, cooldown=GT.FORMAT_COOLDOWN, avoid=avoid)
        try:
            raw = provider.complete(system, prompt, "adapt", "%s.%s" % (sid, lang), {"story": story, "items": items, "lang": lang})
            out = parse_json(raw)
        except Pending:
            res[lang] = "pending"; continue
        except QuotaExhausted:
            raise
        except DraftError as e:
            for k in ST.KINDS: ST.set_state(sid, "%s.%s" % (lang, k), "failed", note=str(e)[:150], base=base)
            res[lang] = "failed: %s" % e; continue
        b = {"claims": fs["claims"], "article": out.get("article", {}), "short": out.get("short", {}), "long": out.get("long", {}),
             "value": out.get("value", {}), "meta": build_meta_fields(story, items, lang, out.get("meta"), urls), "fixture": provider.name == "fixture"}
        a = b["article"]
        if a.get("body_md") and G["article_note"][lang] not in a["body_md"]:
            a["body_md"] = a["body_md"].rstrip() + "\n\n" + G["article_note"][lang]
        C.save_if_changed(os.path.join(d, "draft.%s.json" % lang), b)
        critic = None
        if cfg.get("value", {}).get("llm_critic", True):
            try:   # second opinion: other provider if NEWS_CRITIC_PROVIDER is set, else same provider with the adversarial critic prompt
                cp = pick_provider(os.environ["NEWS_CRITIC_PROVIDER"]) if os.environ.get("NEWS_CRITIC_PROVIDER") else provider
                craw = cp.complete("You are a strict reviewer. Output JSON only.", _tpl("critic.md", factsheet=json.dumps(fs, ensure_ascii=False)[:6000], article=a.get("body_md", "")[:12000],
                                   narration=" ".join(GT.narration(b))[:6000]), "critic", "%s.%s.critic" % (sid, lang), {"story": story, "items": items, "lang": lang})
                critic = parse_json(craw)
            except (Pending, DraftError, ValueError, KeyError):
                critic = None
        r = GT.run_gates(b, story, items, lang, fulltexts, critic, cfg.get("value", {}).get("min_total", 11), recent)
        C.save_if_changed(os.path.join(d, "gates.%s.json" % lang), r)
        for k in ST.KINDS:
            key = "%s.%s" % (lang, k)
            title = {"article": a.get("title"), "short": b["short"].get("title"), "long": b["long"].get("title")}[k]
            ST.set_state(sid, key, "drafted", note=provider.name, extra={"title": title, "gates_ok": r["ok"], "value_score": r.get("value_score"), "value_ok": r.get("value_ok"), "path": "pipeline/data/items/%s/draft.%s.json" % (sid, lang)}, base=base)
            if r["ok"]:
                vnote = "value %s/14%s" % (r.get("value_score"), "" if r.get("value_ok") else " BELOW STANDARD: " + "; ".join(r["checks"]["value"]["msgs"])[:150])
                ST.set_state(sid, key, "needs_review", note=vnote, base=base)
                if cfg["auto_approve"].get(k) and r.get("value_ok"):   # low value score => never auto-approved
                    ST.set_state(sid, key, "approved", by="auto", note="auto_approve[%s]" % k, base=base)
            else:
                ST.set_state(sid, key, "blocked", note="; ".join(m for c in r["checks"].values() if not c["ok"] for m in c["msgs"])[:180], base=base)
        res[lang] = "ok" if r["ok"] else "blocked"
        log("  %s: %s" % (lang, res[lang]))
    ST.rebuild_index(base)
    return res


def pick_provider(name=None):
    name = name or os.environ.get("NEWS_LLM_PROVIDER") or ("gemini" if os.environ.get("GEMINI_API_KEY") else "inbox")
    return {"fixture": FixtureProvider, "gemini": GeminiProvider, "openai_compat": OpenAICompatProvider, "inbox": InboxProvider}[name]()


def keep_kinds(sid, kinds, base=None):
    """A request for one content type: expire the other drafts so they never reach review or publishing."""
    st = ST.load_story(sid, base)
    for k, a in st["artifacts"].items():
        if k.split(".")[1] not in kinds and "expired" in ST.NEXT.get(a["state"], set()):
            ST.set_state(sid, k, "expired", note="not requested", base=base)


def run_auto(provider_name=None, max_stories=None, langs=None, log=print, only=None, kinds=None):
    import budget
    cfg = C.load(os.path.join(C.ROOT, "config.json"))
    if cfg["paused"] or os.environ.get("NEWS_PAUSED") == "true":
        log("paused"); return 0
    stories = C.load(os.path.join(C.DATA, "stories.json"), {"stories": []})["stories"]
    items = {i["id"]: i for i in C.load(os.path.join(C.DATA, "items.json"), {"items": []})["items"]}
    langs = langs or cfg["languages"]
    prov = pick_provider(provider_name)
    def needs(s):                      # new story, or one with queued/failed artifacts (master/lang failure) and < 3 attempts
        st = ST.load_story(s["id"])
        return (not st) or (st.get("attempts", 0) < 3 and any(a["state"] in ("queued", "failed") for a in st["artifacts"].values()))
    todo = [s for s in stories if s["priority"] != "skip" and needs(s)]
    if os.environ.get("NEWS_BREAKING_ONLY") == "true": todo = [s for s in todo if s["priority"] == "breaking"]
    todo.sort(key=lambda s: (s["priority"] != "breaking", -s["score"]))
    if only:                            # owner picked one radar row in the admin: same corroboration, budget and gates apply
        import radar
        hit = next((s for s in stories if s["id"] == only), None)
        if not hit:
            got = radar.story_for(only)
            if got:
                hit = got[0]; hit["items"] = [i["id"] for i in got[1]]; items.update({i["id"]: i for i in got[1]})
        todo = [hit] if hit and needs(hit) else []
        if not todo: log("nothing to do for %s (unknown, or already drafted)" % only)
    n = 0
    for s in todo[: (max_stories or cfg["budget"]["max_stories_drafted_per_day"])]:
        calls = 1 + len(langs) * (2 if cfg.get("value", {}).get("llm_critic", True) else 1)
        if not budget.can_draft(calls, s["priority"] == "breaking"):
            log("LLM/day budget reached"); break
        its = [items[i] for i in s["items"] if i in items]
        if not _is_corroborated(its):
            log("skip %s: needs >= 2 distinct source URLs (content standard)" % s["id"]); continue
        import crawl
        ft = [crawl.fetch_article_text(i["url"]) for i in its[:3]] if prov.name != "fixture" else []
        log("drafting %s [%s] %s" % (s["id"], s["priority"], s["title"][:60]))
        ST.ensure_story(s, langs)
        ss = ST.load_story(s["id"]); ss["attempts"] = ss.get("attempts", 0) + 1; C.save_if_changed(ST.path_for(s["id"]), ss)
        try:
            draft_story(s, its, prov, langs, ft, sig=K.Signals(), log=log)
            if only and kinds:
                keep_kinds(s["id"], kinds); ST.rebuild_index()
        except QuotaExhausted as e:
            log("QUOTA EXHAUSTED, aborting run: %s" % e); break
        except (DraftError, Pending) as e:
            log("  stopped: %s" % e)
        n += 1
    return n


def selftest():
    import tempfile, shutil
    GT.LIMITS.update(article_words=60, short_chars=100, long_words=60)
    base = base0 = tempfile.mkdtemp()
    story, items = dict(FIXTURE_STORY), FIXTURE_ITEMS
    sig = K.Signals(online=False, cache_path=os.path.join(base, "sig.json"))
    cfg = C.load(os.path.join(C.ROOT, "config.json"))
    res = draft_story(story, items, FixtureProvider(), C.LANGS, base=base, cfg=cfg, sig=sig, log=lambda *a: None)
    assert set(res.values()) == {"blocked"}, res          # fixture drafts must never reach needs_review
    st = ST.load_story(story["id"], base)
    assert all(a["state"] == "blocked" for a in st["artifacts"].values())
    g = C.load(os.path.join(ST.dir_for(story["id"], base), "gates.vi.json"))
    assert [m for c in g["checks"].values() for m in c["msgs"] if not c["ok"] and c["level"] == "error"] == ["fixture/test draft: never publishable"], g
    # inbox provider: writes prompt, stays pending
    ib = InboxProvider(os.path.join(base, "inbox"))
    try: ib.complete("s", "p", "master", "k1"); raise SystemExit("should be pending")
    except Pending: pass
    open(os.path.join(base, "inbox", "k1.response.json"), "w").write('```json\n{"a": 1}\n```')
    assert parse_json(ib.complete("s", "p", "master", "k1")) == {"a": 1}
    # a 'real' provider answering with the fixture bundle but fixture flag off => passes all gates, reaches needs_review
    class Echo(FixtureProvider):
        name = "echo"
    st2 = {**story, "id": "s-echo0001"}
    r2 = draft_story(st2, items, Echo(), ["en", "vi"], base=base, cfg=cfg, sig=sig, log=lambda *a: None)
    assert r2 == {"en": "ok", "vi": "ok"}, r2
    s2 = ST.load_story("s-echo0001", base)
    assert "BELOW STANDARD" in s2["artifacts"]["en.short"]["history"][-1]["note"], s2["artifacts"]["en.short"]["history"][-1]
    assert s2["artifacts"]["en.short"]["state"] == "needs_review" and s2["artifacts"]["vi.long"]["state"] == "needs_review"
    # auto-approve must NOT fire when value is below standard
    cfg_auto = dict(cfg, auto_approve={"article": True, "short": True, "long": True})
    base_a = tempfile.mkdtemp()   # fresh history: the variety gate would (rightly) block an identical second draft
    draft_story({**story, "id": "s-auto0001"}, items, Echo(), ["en"], base=base_a, cfg=cfg_auto, sig=sig, log=lambda *a: None)
    assert ST.load_story("s-auto0001", base_a)["artifacts"]["en.short"]["state"] == "needs_review", "low value must not auto-approve"
    try: validate_factsheet({"claims": [{"id": "c1", "text": "x", "source_url": "https://evil.example/x"}] * 3}, ["https://example.com/a"]); raise SystemExit("foreign url accepted")
    except DraftError: pass
    try: parse_json('{"a": [1, 2'); raise SystemExit("truncated JSON accepted")
    except DraftError: pass
    # failed artifacts are retried
    class Flaky(FixtureProvider):
        name = "flaky"; n = 0
        def complete(self, system, prompt, kind, key, ctx=None):
            Flaky.n += 1
            if kind == "adapt" and Flaky.n < 3: raise DraftError("boom")
            return super().complete(system, prompt, kind, key, ctx)
    st3 = {**story, "id": "s-flaky001"}; base = tempfile.mkdtemp()
    r3 = draft_story(st3, items, Flaky(), ["en"], base=base, cfg=cfg, sig=sig, log=lambda *a: None)
    assert r3["en"].startswith("failed"), r3
    assert draft_story(st3, items, Flaky(), ["en"], base=base, cfg=cfg, sig=sig, log=lambda *a: None)["en"] == "ok", "retry after failure"
    # variety: the same article drafted again by a 'real' provider is blocked as repeated skeleton/opening/format
    base_v = tempfile.mkdtemp()
    for n in (1, 2, 3):
        rv = draft_story({**story, "id": "s-var%05d" % n, "created": "2026-12-0%d" % n}, items, Echo(), ["en"], base=base_v, cfg=cfg, sig=sig, log=lambda *a: None)
    sv = ST.load_story("s-var00003", base_v)["artifacts"]["en.article"]
    assert rv["en"] == "blocked" and sv["state"] == "blocked" and "variety" in sv["history"][-1]["note"], (rv, sv)
    keep_kinds("s-echo0001", ["article"], base0)
    s2 = ST.load_story("s-echo0001", base0)["artifacts"]
    assert s2["en.article"]["state"] == "needs_review" and s2["en.short"]["state"] == "expired" and s2["vi.long"]["state"] == "expired"
    for p in (base0, base, base_a, base_v): shutil.rmtree(p)
    print("draft selftest OK")


if __name__ == "__main__":
    a = sys.argv[1:]
    if "--selftest" in a: selftest()
    elif "--auto" in a:
        pn = a[a.index("--provider") + 1] if "--provider" in a else None
        mx = int(a[a.index("--max") + 1]) if "--max" in a else None
        ls = a[a.index("--langs") + 1].split(",") if "--langs" in a else None
        print(run_auto(pn, mx, ls), "stories processed")
    else: print(__doc__)

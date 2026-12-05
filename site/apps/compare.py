"""Model comparison pages generated from data/models.json (no invented numbers: every figure is a list price or limit
from the data file, with its verified date and official source link). Imported by build_apps.build()."""
import html, json, os
esc = lambda s: html.escape(str(s), quote=True)

PAIRS = [("claude-sonnet-5-5", "gpt-6.2-sol"), ("claude-sonnet-5-5", "gemini-4-neon"), ("gpt-6.2-sol", "gemini-4-neon"),
         ("claude-opus-5-5", "gpt-6.2-astra"), ("claude-opus-5-5", "gemini-4-carbon"),
         ("claude-haiku-5-5", "gpt-6-luna"), ("claude-haiku-5-5", "gemini-3.5-flash-lite"), ("gpt-6-luna", "gemini-3.5-flash-lite"),
         ("claude-sonnet-5-5", "claude-opus-5-5"), ("claude-haiku-5-5", "claude-sonnet-5-5"), ("claude-sonnet-5-5", "claude-sonnet-4-6"),
         ("gpt-6.1-terra", "gemini-4-hydrogen"), ("gpt-5.4-mini", "gemini-3.8-flash")]
# workloads: (key, requests, input tokens each, output tokens each)
WORK = [("chat", 100000, 2000, 500), ("docs", 1000, 20000, 1000)]

S = {
 "en": {"hub_title": "AI Model Price & Context Comparisons (2026)", "hub_h1": "AI model comparisons", "hub_sub": "Head-to-head list prices, context windows and sample monthly costs for popular Claude, GPT and Gemini models. Every number comes from the provider's official page; see the verified date on each comparison.",
  "vs": "vs", "pair_title": "%s vs %s: Price & Context", "pair_desc": "%s vs %s: API price per 1M tokens, context window and sample monthly cost from official pages. Verified %s.",
  "metric": "Metric", "in": "Input, per 1M tokens", "out": "Output, per 1M tokens", "cr": "Cached input read, per 1M", "ctx": "Context window (tokens)", "max": "Max output (tokens)", "na": "n/a",
  "ex_h": "Example monthly cost", "ex_p": "Computed from the list prices above (no caching, no batch discount, standard tier).", "chat": "Chatbot: %s requests, %s input + %s output tokens each", "docs": "Document summaries: %s docs, %s input + %s output tokens each",
  "cheaper": "%s is cheaper here by %s (%s vs %s).", "same": "Both cost the same for this workload.",
  "sum_h": "Summary", "s_both": "%s has lower list prices than %s on both input ($%s vs $%s) and output ($%s vs $%s) per 1M tokens.", "s_mix": "Prices cross over: %s is cheaper on input ($%s vs $%s) while %s is cheaper on output ($%s vs $%s) per 1M tokens.", "s_eq": "%s and %s have the same input and output list prices.",
  "s_ctx": "Context window: %s tokens vs %s tokens.", "tier_h": "Price tiers to know", "tier_long": "%s: above %s prompt tokens the price changes to $%s input / $%s output per 1M.", "tier_sched": "%s: a scheduled price change takes effect on %s.", "tier_none": "Neither model has a long-context surcharge or scheduled change in our data.",
  "limits_h": "What this does not compare", "limits_p": "Only list prices and published limits. Answer quality, speed, tool support and reliability differ by task: test both on your own prompts. Batch, priority, regional and fast tiers are not modelled here.",
  "faq_h": "FAQ", "q1": "Which is cheaper, %s or %s?", "q2": "Which has the larger context window, %s or %s?", "a2": "%s: %s tokens; %s: %s tokens.", "q3": "When were these prices checked?", "a3": "On %s, from the official pricing pages linked below. Providers change prices without notice, so confirm before you commit.",
  "src": "Sources", "price": "pricing", "limits": "model limits", "verified": "Verified", "tools_h": "Try it with your own numbers", "t_cost": "Token counter and cost calculator", "t_cmp": "Compare all models", "t_cache": "Prompt caching calculator", "all": "All comparisons", "home": "Home", "apps": "Free AI tools"},
 "vi": {"hub_title": "So sánh giá và ngữ cảnh model AI (2026)", "hub_h1": "So sánh model AI", "hub_sub": "So sánh trực tiếp giá niêm yết, cửa sổ ngữ cảnh và chi phí ví dụ mỗi tháng của các model Claude, GPT và Gemini phổ biến. Mọi con số lấy từ trang chính thức của nhà cung cấp; xem ngày xác minh trên từng bài.",
  "vs": "so với", "pair_title": "%s vs %s: giá và ngữ cảnh", "pair_desc": "So sánh giá API mỗi 1M token, ngữ cảnh và chi phí ví dụ của %s và %s. Xác minh %s.",
  "metric": "Chỉ số", "in": "Đầu vào, mỗi 1M token", "out": "Đầu ra, mỗi 1M token", "cr": "Đọc cache đầu vào, mỗi 1M", "ctx": "Cửa sổ ngữ cảnh (token)", "max": "Đầu ra tối đa (token)", "na": "không có",
  "ex_h": "Chi phí ví dụ mỗi tháng", "ex_p": "Tính từ giá niêm yết ở trên (không cache, không giảm giá batch, mức tiêu chuẩn).", "chat": "Chatbot: %s yêu cầu, mỗi yêu cầu %s token vào + %s token ra", "docs": "Tóm tắt tài liệu: %s tài liệu, mỗi tài liệu %s token vào + %s token ra",
  "cheaper": "%s rẻ hơn ở đây %s (%s so với %s).", "same": "Hai model có chi phí bằng nhau cho khối lượng này.",
  "sum_h": "Tóm tắt", "s_both": "%s có giá niêm yết thấp hơn %s ở cả đầu vào ($%s so với $%s) và đầu ra ($%s so với $%s) mỗi 1M token.", "s_mix": "Giá chéo nhau: %s rẻ hơn ở đầu vào ($%s so với $%s) còn %s rẻ hơn ở đầu ra ($%s so với $%s) mỗi 1M token.", "s_eq": "%s và %s có cùng giá niêm yết đầu vào và đầu ra.",
  "s_ctx": "Cửa sổ ngữ cảnh: %s token so với %s token.", "tier_h": "Các mức giá cần biết", "tier_long": "%s: khi prompt vượt %s token, giá đổi thành $%s đầu vào / $%s đầu ra mỗi 1M.", "tier_sched": "%s: có thay đổi giá đã lên lịch, hiệu lực từ %s.", "tier_none": "Trong dữ liệu của chúng tôi, cả hai model đều không có phụ phí ngữ cảnh dài hay thay đổi giá đã lên lịch.",
  "limits_h": "Bài này không so sánh gì", "limits_p": "Chỉ giá niêm yết và giới hạn đã công bố. Chất lượng câu trả lời, tốc độ, hỗ trợ công cụ và độ ổn định khác nhau theo tác vụ: hãy thử cả hai trên prompt của bạn. Các mức batch, ưu tiên, theo vùng và fast chưa được mô hình hóa ở đây.",
  "faq_h": "Câu hỏi thường gặp", "q1": "%s hay %s rẻ hơn?", "q2": "%s hay %s có cửa sổ ngữ cảnh lớn hơn?", "a2": "%s: %s token; %s: %s token.", "q3": "Giá được kiểm tra khi nào?", "a3": "Vào %s, từ các trang giá chính thức có link bên dưới. Nhà cung cấp có thể đổi giá không báo trước, nên hãy xác nhận lại trước khi quyết định.",
  "src": "Nguồn", "price": "bảng giá", "limits": "giới hạn model", "verified": "Xác minh", "tools_h": "Thử với số liệu của bạn", "t_cost": "Đếm token và tính chi phí", "t_cmp": "So sánh tất cả model", "t_cache": "Tính tiết kiệm prompt caching", "all": "Tất cả so sánh", "home": "Trang chủ", "apps": "Công cụ AI miễn phí"}}


def money(n):
    return "$" + ("{:,.0f}".format(n) if n >= 100 else "{:,.2f}".format(n))


def eff_price(m):
    return m["in"], m["out"]


def cost(m, reqs, i, o):
    return reqs * (i * m["in"] + o * m["out"]) / 1e6


DOT = {"vi", "de", "es", "it", "pt", "id", "tr"}
SPACE = {"fr", "ru"}


def num(n, lang):
    s = "{:,}".format(int(n))
    return s.replace(",", ".") if lang in DOT else s.replace(",", "\u202f") if lang in SPACE else s


def slug(a, b):
    return "%s-vs-%s" % (a["id"], b["id"])


def build(models_json, langs, prefix, base, out_dir, page, header_fn, footer_fn, ap, head_extra, ui_for, og_for, script_for=lambda ui: ""):
    """returns list of built urls"""
    d = models_json
    M = {m["id"]: m for m in d["models"]}
    built = []
    pairs = [(M[a], M[b]) for a, b in PAIRS if a in M and b in M]
    for lang in langs:
        s = S[lang]; ui = ui_for(lang); P = prefix[lang]
        # hub
        top = max(max(a["out"], b["out"]) for a, b in pairs) or 1

        def bars(m):   # list prices from data/models.json; bar length is the price on one shared scale
            return '<span class="pm"><em>%s</em>%s</span>' % (esc(m["n"]), "".join(
                '<span class="pbar cmp%.1s"><i style="width:%.1f%%"></i><small>$%s</small></span>' % (k, max(2, 100.0 * m[k] / top), m[k]) for k in ("in", "out")))
        legend = '<p class="plegend"><span class="cmpi">%s</span><span class="cmpo">%s</span></p>' % (esc(s["in"]), esc(s["out"]))
        items = "".join('<li><a href="%s/apps/compare/%s/"><b>%s %s %s</b>%s%s</a></li>' % (P, slug(a, b), esc(a["n"]), esc(s["vs"]), esc(b["n"]), bars(a), bars(b)) for a, b in pairs)
        body = ('<nav class="crumbs" aria-label="Breadcrumb"><a href="%s/">%s</a> / <a href="%s/apps/">%s</a> / %s</nav><h1>%s</h1><p class="sub">%s</p><p><span class="badge free">%s: %s</span> <span data-fresh-date="%s"></span></p>%s<ul class="tools-grid prices">%s</ul>'
                % (P or "/", esc(s["home"]), P, esc(s["apps"]), esc(s["hub_h1"]), esc(s["hub_h1"]), esc(s["hub_sub"]), esc(s["verified"]), d["updated"], min(m["verified"] for p in pairs for m in p), legend, items))
        url = P + "/apps/compare/"
        alts = {l: prefix[l] + "/apps/compare/" for l in langs}
        ld = [{"@context": "https://schema.org", "@type": "CollectionPage", "name": s["hub_h1"], "description": s["hub_sub"], "url": base + url, "dateModified": d["updated"]}]
        dd = os.path.join(out_dir, P.lstrip("/"), "apps", "compare"); os.makedirs(dd, exist_ok=True)
        open(os.path.join(dd, "index.html"), "w", encoding="utf-8").write(page(lang, base, s["hub_title"], s["hub_sub"][:155], url, alts, ld, body, ui, header_fn, footer_fn, script=script_for(ui), ap=ap, head_extra=head_extra, og=og_for("compare", lang)))
        built.append(url)
        for a, b in pairs:
            sl = slug(a, b); url = P + "/apps/compare/%s/" % sl
            pa, pb = d["providers"][a["p"]], d["providers"][b["p"]]
            ver = max(a.get("verified", pa["verified"]), b.get("verified", pb["verified"]))
            title = s["pair_title"] % (a["n"], b["n"])
            if len(title) > 60:
                title = ("%s %s %s" % (a["n"], s["vs"] if lang == "vi" else "vs", b["n"]))[:60]
            desc = s["pair_desc"] % (a["n"], b["n"], ver)
            rows = [(s["in"], "$%s" % a["in"], "$%s" % b["in"]), (s["out"], "$%s" % a["out"], "$%s" % b["out"]),
                    (s["cr"], ("$%s" % a["cr"]) if a.get("cr") is not None else s["na"], ("$%s" % b["cr"]) if b.get("cr") is not None else s["na"]),
                    (s["ctx"], num(a["ctx"], lang), num(b["ctx"], lang)), (s["max"], num(a["max"], lang), num(b["max"], lang))]
            tbl = '<div class="scroll"><table><caption class="sr">%s</caption><thead><tr><th scope="col">%s</th><th scope="col" class="n">%s</th><th scope="col" class="n">%s</th></tr></thead><tbody>%s</tbody></table></div>' % (
                esc(title), esc(s["metric"]), esc(a["n"]), esc(b["n"]), "".join("<tr><th scope='row'>%s</th><td class='n'>%s</td><td class='n'>%s</td></tr>" % (esc(r[0]), esc(r[1]), esc(r[2])) for r in rows))
            # summary sentence
            if a["in"] == b["in"] and a["out"] == b["out"]:
                summ = s["s_eq"] % (a["n"], b["n"])
            elif a["in"] <= b["in"] and a["out"] <= b["out"]:
                summ = s["s_both"] % (a["n"], b["n"], a["in"], b["in"], a["out"], b["out"])
            elif b["in"] <= a["in"] and b["out"] <= a["out"]:
                summ = s["s_both"] % (b["n"], a["n"], b["in"], a["in"], b["out"], a["out"])
            else:
                lo_in, hi_in = (a, b) if a["in"] < b["in"] else (b, a)
                lo_out, hi_out = (a, b) if a["out"] < b["out"] else (b, a)
                summ = s["s_mix"] % (lo_in["n"], lo_in["in"], hi_in["in"], lo_out["n"], lo_out["out"], hi_out["out"])
            summ += " " + s["s_ctx"] % (num(a["ctx"], lang), num(b["ctx"], lang))
            # workloads
            wl = ""
            ans = ""
            for key, reqs, i, o in WORK:
                ca, cb = cost(a, reqs, i, o), cost(b, reqs, i, o)
                lab = s[key] % (num(reqs, lang), num(i, lang), num(o, lang))
                if ca == cb:
                    line = s["same"]
                else:
                    lo, hi, cl, ch = (a, b, ca, cb) if ca < cb else (b, a, cb, ca)
                    line = s["cheaper"] % (lo["n"], "%.1f×" % (ch / cl) if cl else "∞", money(cl), money(ch))
                wl += "<h3>%s</h3><p>%s: <b>%s</b> · %s: <b>%s</b>. %s</p>" % (esc(lab), esc(a["n"]), money(ca), esc(b["n"]), money(cb), esc(line))
                if key == "chat":
                    ans = line
            # tiers
            tl = []
            for m in (a, b):
                if m.get("long"):
                    L_ = m["long"]; tl.append(s["tier_long"] % (m["n"], num(L_["over"], lang), L_.get("in", m["in"]), L_.get("out", m["out"])))
                if m.get("sched"):
                    tl.append(s["tier_sched"] % (m["n"], m["sched"]["from"]))
            tiers = "<ul>%s</ul>" % "".join("<li>%s</li>" % esc(x) for x in tl) if tl else "<p>%s</p>" % esc(s["tier_none"])
            faq = [(s["q1"] % (a["n"], b["n"]), ans + " " + summ), (s["q2"] % (a["n"], b["n"]), s["a2"] % (a["n"], num(a["ctx"], lang), b["n"], num(b["ctx"], lang))), (s["q3"], s["a3"] % ver)]
            fq = "".join("<details><summary>%s</summary><p>%s</p></details>" % (esc(q), esc(x)) for q, x in faq)
            srcs = " · ".join('<a href="%s" rel="noopener">%s %s</a> · <a href="%s" rel="noopener">%s %s</a>' % (p["price_src"], esc(p["name"]), s["price"], p["limits_src"], esc(p["name"]), s["limits"]) for p in ({a["p"]: pa, b["p"]: pb}.values()))
            tools = '<ul class="related"><li><a href="%s/apps/ai-token-counter/#m=%s">%s</a></li><li><a href="%s/apps/ai-model-price-compare/">%s</a></li><li><a href="%s/apps/prompt-caching-calculator/">%s</a></li></ul>' % (P, a["id"], esc(s["t_cost"]), P, esc(s["t_cmp"]), P, esc(s["t_cache"]))
            h1 = "%s %s %s" % (a["n"], s["vs"] if lang == "vi" else "vs", b["n"])
            body = ('<nav class="crumbs" aria-label="Breadcrumb"><a href="%s/">%s</a> / <a href="%s/apps/">%s</a> / <a href="%s/apps/compare/">%s</a> / %s</nav><h1>%s</h1><p class="sub">%s</p><p><span class="badge free">%s: %s</span> <span data-fresh-date="%s"></span></p>'
                    '<section class="card">%s</section><h2>%s</h2><p>%s</p><h2>%s</h2><p class="small">%s</p>%s<h2>%s</h2>%s<h2>%s</h2><p>%s</p><h2>%s</h2>%s<h2>%s</h2>%s<p class="small">%s: %s</p>'
                    % (P or "/", esc(s["home"]), P, esc(s["apps"]), P, esc(s["hub_h1"]), esc(h1), esc(h1), esc(summ), esc(s["verified"]), ver, min(a.get("verified", pa["verified"]), b.get("verified", pb["verified"])), tbl, esc(s["sum_h"]), esc(summ), esc(s["ex_h"]), esc(s["ex_p"]), wl,
                       esc(s["tier_h"]), tiers, esc(s["limits_h"]), esc(s["limits_p"]), esc(s["faq_h"]), fq, esc(s["tools_h"]), tools, esc(s["src"]), srcs))
            alts = {l: prefix[l] + "/apps/compare/%s/" % sl for l in langs}
            ld = [{"@context": "https://schema.org", "@type": "WebPage", "name": title, "description": desc, "url": base + url, "inLanguage": lang, "dateModified": ver},
                  {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": x}} for q, x in faq]},
                  {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
                      {"@type": "ListItem", "position": 1, "name": s["home"], "item": base + (P or "/")}, {"@type": "ListItem", "position": 2, "name": s["apps"], "item": base + P + "/apps/"},
                      {"@type": "ListItem", "position": 3, "name": s["hub_h1"], "item": base + P + "/apps/compare/"}, {"@type": "ListItem", "position": 4, "name": h1, "item": base + url}]}]
            dd = os.path.join(out_dir, P.lstrip("/"), "apps", "compare", sl); os.makedirs(dd, exist_ok=True)
            open(os.path.join(dd, "index.html"), "w", encoding="utf-8").write(page(lang, base, title, desc, url, alts, ld, body, ui, header_fn, footer_fn, script=script_for(ui), ap=ap, head_extra=head_extra, og=og_for("cmp-" + sl, lang)))
            built.append(url)
    return built

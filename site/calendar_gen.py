#!/usr/bin/env python3
"""Generates calendar.json + docs/CONTENT-CALENDAR.md from the TOPICS table (stdlib only).
Run: python3 site/calendar_gen.py   -> writes site/calendar.json and docs/CONTENT-CALENDAR.md
Editing TOPICS/START changes the plan; article files carry their own publish_at (UTC) in front matter."""
import json, os, datetime as dt
HERE = os.path.dirname(os.path.abspath(__file__))
START = dt.date(2026, 12, 3)          # day 1 (UTC)
HOUR = {"en": 14, "vi": 1, "ja": 23, "ko": 0, "th": 2, "id": 3, "hi": 4, "ru": 5, "tr": 6, "ar": 7, "it": 8, "de": 9, "fr": 10, "es": 11, "pt": 12}
OTHERS = ["pt", "de", "fr", "es", "id", "hi", "ja", "ko", "ru", "tr", "it", "ar", "th"]
# id, day, cluster, role, category, intent, EN keyword, VI keyword, hook (story angle), CTA resource id, extra related base ids
T = [
 ("best-free-ai-tools", 1, "free-tools", "pillar", "workflows", "commercial", "best free ai tools", "công cụ AI miễn phí tốt nhất", "A freelancer with zero budget builds a full week of work from free tiers", "free-workflow", "compare,safety"),
 ("prompt-engineering-guide", 1, "prompting", "pillar", "prompting", "informational", "prompt engineering for beginners", "cách viết prompt cho ChatGPT Gemini Claude", "The same question, five prompts, five very different answers", "prompts", "tokens,hallucination"),
 ("n8n-tutorial-beginners", 1, "automation", "pillar", "workflows", "informational", "n8n tutorial for beginners", "n8n là gì, cách dùng cho người mới", "Someone copies the same spreadsheet row by hand every Monday until a workflow does it", "agents", "agents,safety"),
 ("ai-tools-for-students", 2, "free-tools", "satellite", "workflows", "commercial", "ai tools for students", "công cụ AI cho sinh viên", "A student's exam week with free tools, and where AI must not do the thinking", "safety", "hallucination,prompts"),
 ("notebooklm-guide", 3, "free-tools", "satellite", "workflows", "informational", "notebooklm tutorial", "NotebookLM là gì", "Turning a pile of PDFs into a source-grounded study partner", "hallucination", "rag,context"),
 ("chatgpt-vs-claude-coding", 4, "models", "satellite", "agents-tools", "commercial", "chatgpt vs claude for coding", "ChatGPT hay Claude để lập trình", "One bug, two assistants: what each does well and where each stumbles", "claude-code", "compare,claude-code"),
 ("ai-meeting-notes", 5, "free-tools", "satellite", "workflows", "commercial", "ai note taking meeting notes", "AI ghi chép và tóm tắt cuộc họp", "A messy hour-long meeting becomes decisions and owners", "free-workflow", "safety,prompts"),
 ("mcp-server-tutorial", 6, "agents", "satellite", "agents-tools", "informational", "mcp server tutorial for beginners", "MCP server là gì, cách tạo đơn giản", "Giving an assistant one small, safe tool and watching it use it", "agents", "mcp,agents"),
 ("ai-resume-builder", 7, "career", "satellite", "workflows", "commercial", "ai resume builder", "AI viết CV xin việc", "Rewriting an honest CV so a human and a screening tool both understand it", "prompts", "prompts,hallucination"),
 ("n8n-vs-zapier-make", 8, "automation", "satellite", "workflows", "commercial", "n8n vs zapier vs make", "n8n hay Zapier hay Make", "The same three-step automation built on three platforms", "automation", "automation,free-workflow"),
 ("is-chatgpt-safe", 9, "safety", "satellite", "basics", "informational", "is chatgpt safe", "ChatGPT có an toàn không", "What actually happens to a message after you press Enter", "safety", "safety,hallucination"),
 ("ai-for-research-papers", 10, "free-tools", "satellite", "workflows", "informational", "ai for research papers", "AI đọc và tóm tắt bài báo khoa học", "Reading a dense paper in layers without trusting a made-up citation", "hallucination", "hallucination,rag"),
 ("rag-hands-on-tutorial", 11, "agents", "satellite", "agents-tools", "informational", "rag tutorial step by step", "RAG là gì, hướng dẫn làm từng bước", "Teaching an assistant your own handbook, one chunk at a time", "rag", "rag,context"),
 ("ai-email-writer", 12, "career", "satellite", "prompting", "informational", "ai email writer", "AI viết email chuyên nghiệp", "A tricky email to a client, drafted, tuned and still sounding like you", "prompts", "prompts,safety"),
 ("llm-explained", 13, "basics", "satellite", "basics", "informational", "what is an llm", "LLM là gì", "How a model that only predicts the next word can still write an essay", "tokens", "tokens,context"),
 ("ai-for-excel", 14, "free-tools", "satellite", "workflows", "informational", "ai for excel spreadsheets", "AI làm việc với Excel và Google Sheets", "A broken spreadsheet formula explained, fixed and double-checked", "hallucination", "prompts,hallucination"),
 ("ai-agents-examples", 15, "agents", "satellite", "agents-tools", "informational", "ai agents examples", "AI agent là gì, ví dụ thực tế", "Three small agents doing real chores, and one that should not exist", "agents", "agents,mcp"),
 ("ai-for-small-business", 16, "business", "satellite", "workflows", "commercial", "ai tools for small business", "AI cho cửa hàng nhỏ và kinh doanh online", "A one-person shop answers customers faster without losing its voice", "free-workflow", "automation,safety"),
 ("gemini-beginner-guide", 17, "models", "satellite", "basics", "informational", "gemini ai beginners guide", "Gemini là gì, cách dùng cho người mới", "Exploring Gemini through everyday tasks on a free account", "compare", "compare,context"),
 ("ai-summarize-documents", 18, "free-tools", "satellite", "prompting", "informational", "ai summarize pdf documents", "AI tóm tắt tài liệu PDF", "A long report to a one-page brief you can actually trust", "hallucination", "context,hallucination"),
 ("ai-for-youtube-creators", 19, "creators", "satellite", "workflows", "commercial", "ai for youtube creators", "AI cho người làm YouTube", "From a rough idea to a script, titles and a publishing checklist", "free-workflow", "prompts,safety"),
 ("claude-md-project-setup", 20, "agents", "satellite", "agents-tools", "informational", "claude code claude.md setup", "Cấu hình Claude Code cho dự án với CLAUDE.md", "The project notes file that stops you repeating yourself every session", "claude-code", "claude-code,context"),
 ("ai-presentations", 21, "free-tools", "satellite", "workflows", "commercial", "ai presentation maker powerpoint", "AI làm PowerPoint và slide", "A talk outline to a clean deck without the template rabbit hole", "free-workflow", "prompts,free-workflow"),
 ("automate-email-with-n8n", 22, "automation", "satellite", "workflows", "informational", "automate email with ai n8n", "Tự động hóa email với n8n và AI", "A shared inbox sorts itself and a human approves every reply", "automation", "automation,safety"),
 ("ai-glossary", 23, "basics", "satellite", "basics", "informational", "ai glossary terms explained", "Thuật ngữ AI thông dụng giải thích dễ hiểu", "Overheard jargon turned into plain words, grouped by what you are doing", "tokens", "tokens,context,agents"),
 ("prompt-templates-for-work", 24, "prompting", "satellite", "prompting", "informational", "chatgpt prompts for work", "prompt mẫu cho công việc văn phòng", "Reusable prompt skeletons for the tasks you repeat every week", "prompts", "prompts,system-prompts"),
 ("free-ai-video-tools", 25, "creators", "satellite", "workflows", "commercial", "free ai video tools", "AI làm video miễn phí", "Making a short explainer video with a free toolchain and honest limits", "free-workflow", "free-workflow,safety"),
 ("ai-privacy-checklist", 26, "safety", "satellite", "basics", "informational", "ai privacy settings checklist", "bảo mật dữ liệu khi dùng AI", "A ten-minute privacy tune-up for the AI accounts you already have", "safety", "safety,hallucination"),
 ("ai-content-writing-workflow", 27, "creators", "satellite", "workflows", "informational", "ai writing workflow blog", "quy trình viết content bằng AI", "A writing workflow where the AI drafts and the human owns every claim", "free-workflow", "prompts,hallucination"),
 ("free-ai-image-generators", 28, "creators", "satellite", "workflows", "commercial", "free ai image generator", "AI tạo ảnh miễn phí", "Getting usable images from free generators and knowing the licence questions", "free-workflow", "prompts,safety"),
 ("choosing-an-ai-model", 29, "models", "satellite", "basics", "informational", "which ai model to use", "chọn mô hình AI nào cho công việc", "A decision path from task to model, without chasing every release", "compare", "compare,tokens,caching"),
 ("ai-learning-roadmap", 30, "basics", "pillar", "basics", "informational", "ai learning roadmap for beginners", "lộ trình học AI cho người mới", "A calm 30-day path from curious to useful, using this month's guides", "free-workflow", "tokens,prompts,agents"),
]
TOP = [dict(zip("id day cluster role category intent kw_en kw_vi hook cta related".split(), r)) for r in T]
for t in TOP:
    t["related"] = t["related"].split(",")
    t["date"] = (START + dt.timedelta(days=t["day"] - 1)).isoformat()

def at(date, lang):
    return "%sT%02d:00" % (date, HOUR[lang])

items = []
for t in TOP:
    for l in ("en", "vi"):
        items.append(dict(topic=t["id"], lang=l, publish_at=at(t["date"], l)))
slots = []
for k in range(6):
    for i, l in enumerate(OTHERS):
        n = k * 13 + i
        day = 1 + (n * 30) // 78
        ti = (i % 3) if k == 0 else 3 + ((i * 5 + k * 4) % 29)
        d = (START + dt.timedelta(days=day - 1)).isoformat()
        slots.append(dict(topic=TOP[ti]["id"], lang=l, publish_at=at(d, l)))
items += slots
def scan():
    """real schedule from article front matter (source of truth)"""
    out = []
    import glob, re
    for f in glob.glob(os.path.join(HERE, "content", "*", "articles", "*.md")):
        fm = {}
        m = re.match(r"^---\n(.*?)\n---\n(.*)$", open(f, encoding="utf-8").read(), re.S)
        for ln in m.group(1).split("\n"):
            if ":" in ln:
                k, v = ln.split(":", 1); fm[k.strip()] = v.strip()
        if fm.get("publish_at") and fm.get("id") in tid0:
            out.append(dict(topic=fm["id"], lang=f.split(os.sep)[-3], publish_at=fm["publish_at"], title=fm.get("title", ""), value=fm.get("value", ""), file=os.path.basename(f)))
    return out


tid0 = {t["id"] for t in TOP}
real = scan()
if real:
    items = real
items.sort(key=lambda x: (x["publish_at"], x["lang"]))
json.dump(dict(start=START.isoformat(), days=30, hours_utc=HOUR, topics=TOP, items=items), open(os.path.join(HERE, "calendar.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)

# ---- markdown
byday = {}
for x in items:
    byday.setdefault(x["publish_at"][:10], []).append(x)
tid = {t["id"]: t for t in TOP}
L = ["# Content calendar: 30 days of scheduled articles", "",
     "Generated by `site/calendar_gen.py` (edit the `T` table there, re-run). Source of truth for publishing is each article's `publish_at` (UTC) front matter; `build.py` builds an article only when `publish_at <= now`.", "",
     "- Start: %s (UTC), 30 days, %d articles (%d EN, %d VI, %d in 13 other languages)." % (START, len(items), sum(1 for x in items if x["lang"] == "en"), sum(1 for x in items if x["lang"] == "vi"), sum(1 for x in items if x["lang"] not in ("en", "vi"))),
     "- Every day: 1 new EN + 1 new VI article (day 1: 3 pillars). Other 13 languages: 6 articles each, spread evenly (2-3 per day).",
     "- Post hour (UTC) per language, local morning: " + ", ".join("%s %02d:00" % (k, v) for k, v in HOUR.items()) + ".",
     "- Clusters: free-tools, prompting, automation, agents, models, safety, basics, career, creators, business. Pillars: best-free-ai-tools, prompt-engineering-guide, n8n-tutorial-beginners, ai-learning-roadmap. Every satellite links to its pillar or to the 12 core guides.",
     "- Keyword research: Google autosuggest + People Also Ask style queries (`side-session-notes/keyword-suggest-calendar-en-vi.json`) and `docs/COMPETITORS.md`.", "",
     "## Topics", "", "| # | id | cluster | role | intent | EN keyword | VI keyword |", "|---|----|---------|------|--------|------------|------------|"]
for n, t in enumerate(TOP, 1):
    L.append("| %d | %s | %s | %s | %s | %s | %s |" % (n, t["id"], t["cluster"], t["role"], t["intent"], t["kw_en"], t["kw_vi"]))
L += ["", "## Day by day (UTC)", "", "| Date | Publishing (time lang: topic) |", "|------|------------------------------|"]
for d in sorted(byday):
    L.append("| %s | %s |" % (d, "; ".join("%s %s: %s" % (x["publish_at"][11:], x["lang"], x["topic"]) for x in byday[d])))
L += ["", "## New value per article (owner rule: CONTENT-STANDARD.md)", "", "English and Vietnamese rows carry the `value:` front-matter line written by the reviewer: what the article gives that other articles usually do not.", "", "| Date | Lang | Topic | New value |", "|------|------|-------|-----------|"]
for x in items:
    if x.get("value"):
        L.append("| %s | %s | %s | %s |" % (x["publish_at"][:10], x["lang"], x["topic"], x["value"].replace("|", "/")))
L += ["", "## Hand-off for pipeline (news) posts", "",
      "News posts join the same schedule by writing `site/content/<lang>/articles/<slug>.md` with `publish_at: YYYY-MM-DDTHH:MM` (UTC) or `publish_date: YYYY-MM-DD`. Past/now = published at the next deploy; future = held back automatically. See `docs/SITE.md`."]
open(os.path.join(HERE, "..", "docs", "CONTENT-CALENDAR.md"), "w", encoding="utf-8").write("\n".join(L) + "\n")
from collections import Counter
print(len(items), Counter(x["lang"] for x in items))
print("per day langs:", Counter(len(v) for v in byday.values()))

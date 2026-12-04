#!/usr/bin/env python3
"""Writes brand/channels.new.copy.json + brand/NEW-CHANNELS.md and checks platform length limits.
Kept apart from channels.copy.json on purpose: site/build.py reads that file, and these channels do not exist yet.
Move an entry over once its channel is created. Run: python3 brand/build_new_channels_doc.py"""
import json, os, re
import manifest as MF

R = os.path.dirname(os.path.abspath(__file__))
S = "https://aistepguide.com"
TOOLS = "Claude, ChatGPT, Gemini, NotebookLM, n8n"
C = {
 "es": dict(title="Tiếng Tây Ban Nha (es)", name="Aprende IA Paso a Paso", alt=["IA al Grano", "IA Paso a Paso (YouTube từ chối)"],
  handle=["@iapasoapaso-tech", "@iapasoapaso-guia", "@ia-algrano-tech"], fb=["iapasoapaso.tech", "iapasoapaso.guia", "iaalgrano.tech"],
  bio="La IA explicada en 60 segundos. Herramientas y consejos, paso a paso.",
  desc=f"Aprende IA Paso a Paso: la IA explicada en 60 segundos, sin rodeos.\n\nAquí aprendes a usar herramientas de inteligencia artificial paso a paso: {TOOLS} y más. Cada vídeo trae 1 concepto, 1 ejemplo y 1 consejo que puedes usar hoy.\n\nTemas de la serie: tokens y ventana de contexto, prompt caching, agentes de IA, RAG.\n\nCuéntame en los comentarios qué herramienta quieres ver en el próximo episodio.\n\nGuías gratis: {S}/es/\n\nTransparencia: la narración está generada con IA y una persona revisa cada vídeo antes de publicarlo.",
  kw="inteligencia artificial, IA, herramientas de IA, cómo usar la IA, ChatGPT, Claude, Gemini, prompts, tokens, ventana de contexto, agentes de IA, RAG, automatización, tutorial de IA, IA para principiantes, noticias de IA, shorts",
  checks=["Chọn từ vựng chung Mỹ Latinh hay Tây Ban Nha: bản này dùng “vídeo” (Tây Ban Nha); Mỹ Latinh viết “video”.", "`config/channels.json` đang có sẵn tên “IA al Grano” (es-MX). kênh đã tạo dùng tên “Aprende IA Paso a Paso” vì YouTube từ chối “IA Paso a Paso”."]),
 "id": dict(title="Tiếng Indonesia (id)", name="AI Bertahap", alt=["AI Langkah demi Langkah", "Belajar AI Bertahap"],
  handle=["@aibertahap-tech", "@aibertahap-guia", "@belajaraibertahap"], fb=["aibertahap.tech", "aibertahap.id", "belajaraibertahap"],
  bio="AI dijelaskan dalam 60 detik. Alat dan tips, selangkah demi selangkah.",
  desc=f"AI dijelaskan dalam 60 detik, tanpa basa-basi.\n\nDi sini kamu belajar memakai alat kecerdasan buatan selangkah demi selangkah: {TOOLS}, dan lainnya. Setiap video berisi 1 konsep, 1 contoh, dan 1 tips yang bisa langsung kamu pakai hari ini.\n\nTopik serial: token dan jendela konteks, prompt caching, agen AI, RAG.\n\nTulis di komentar alat apa yang ingin kamu lihat di episode berikutnya.\n\nPanduan gratis: {S}/id/\n\nTransparansi: narasi dibuat dengan AI dan setiap video ditinjau oleh manusia sebelum diterbitkan.",
  kw="kecerdasan buatan, AI, alat AI, cara pakai AI, ChatGPT, Claude, Gemini, prompt, token, jendela konteks, agen AI, RAG, otomatisasi, teknologi, tutorial AI, AI untuk pemula, berita AI, shorts",
  checks=["Tên chính “AI Bertahap”: người bản xứ xác nhận nghe tự nhiên (không bị hiểu là “AI theo giai đoạn”)."]),
 "hi": dict(title="Tiếng Hindi (hi, Ấn Độ)", name="AI क़दम-दर-क़दम", alt=["AI स्टेप बाय स्टेप", "आसान AI गाइड"],
  handle=["@aikadam-tech", "@aikadamdarkadam", "@aasaanai-guide"], fb=["aikadam.tech", "aikadamdarkadam", "aasaanai.guide"],
  bio="60 सेकंड में AI को समझें। टूल और टिप्स, एक-एक क़दम में।",
  desc=f"60 सेकंड में AI को समझें, बिना किसी घुमा-फिराव के।\n\nयहाँ आप AI टूल एक-एक क़दम में सीखते हैं: {TOOLS} और भी बहुत कुछ। हर वीडियो में 1 कॉन्सेप्ट, 1 उदाहरण और 1 टिप मिलती है, जिसे आप आज ही आज़मा सकते हैं।\n\nसीरीज़ के विषय: टोकन और कॉन्टेक्स्ट विंडो, प्रॉम्प्ट कैशिंग, AI एजेंट, RAG।\n\nकमेंट में बताइए कि अगले एपिसोड में आप कौन-सा टूल देखना चाहते हैं।\n\nमुफ़्त गाइड: {S}/hi/\n\nपारदर्शिता: आवाज़ AI से बनाई गई है और प्रकाशित होने से पहले हर वीडियो की जाँच एक व्यक्ति करता है।",
  kw="आर्टिफ़िशियल इंटेलिजेंस, AI, AI टूल, AI कैसे इस्तेमाल करें, AI in Hindi, ChatGPT, Claude, Gemini, प्रॉम्प्ट, टोकन, AI एजेंट, RAG, ऑटोमेशन, AI ट्यूटोरियल, AI for beginners, AI न्यूज़, shorts",
  checks=["Tên, tagline “60 सेकंड में AI को समझें” và mô tả: cần người bản xứ đọc lại.", "Dấu nukta (क़दम, मुफ़्त) viết theo đúng cách site đang dùng."]),
 "ja": dict(title="Tiếng Nhật (ja)", name="一歩ずつAI", alt=["AIステップ・バイ・ステップ", "ゼロからAI"],
  handle=["@aiippo-tech", "@ippozutsu-ai", "@zerokara-ai-tech"], fb=["aiippo.tech", "ippozutsu.ai", "zerokaraai.tech"],
  bio="60秒でわかるAI解説。ツールと使い方のコツを一歩ずつ。",
  desc=f"60秒でわかるAI解説。前置きなしで要点だけ。\n\nこのチャンネルでは、{TOOLS}などのAIツールの使い方を一歩ずつ学べます。1本の動画につき、1つの概念、1つの具体例、今日から使えるコツを1つ紹介します。\n\nシリーズのテーマ：トークンとコンテキストウィンドウ、プロンプトキャッシュ、AIエージェント、RAG。\n\n次に取り上げてほしいツールは、ぜひコメントで教えてください。\n\n無料ガイド：{S}/ja/\n\nAI利用について：ナレーションはAIで生成し、公開前にすべての動画を人が確認しています。",
  kw="AI, 人工知能, 生成AI, AIツール, AI 使い方, ChatGPT, Claude, Gemini, プロンプト, トークン, コンテキストウィンドウ, AIエージェント, RAG, 自動化, AI 初心者, AIニュース, shorts",
  checks=["Tên “一歩ずつAI” và câu trong mô tả: cần người bản xứ đọc lại (độ tự nhiên, mức lịch sự です・ます)."]),
}

for k, c in C.items():   # name, main handle: manifest is the source of truth
    c["name"] = MF.CHANNELS[k]["name"]; c["handle"][0] = MF.CHANNELS[k]["handle"]

# platform limits
for k, c in C.items():
    assert len(c["desc"]) <= 1000, (k, "desc", len(c["desc"]))
    assert len(c["kw"]) <= 500, (k, "kw")
    assert len(c["bio"]) <= 101, (k, "bio", len(c["bio"]))
    for h in c["handle"]: assert 3 <= len(h) - 1 <= 30 and re.fullmatch(r"@[a-z0-9._-]+", h), (k, h)
    for u in c["fb"]: assert 5 <= len(u) <= 50 and re.fullmatch(r"[a-z0-9.]+", u), (k, u)

json.dump({k: {"name": c["name"], "handle": c["handle"][0], "description": c["desc"], "keywords": c["kw"], "bio": c["bio"]} for k, c in C.items()},
          open(os.path.join(R, "channels.new.copy.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=2)

md = ["# 4 kênh ngôn ngữ mới: es, id, hi, ja", "",
 "**4 kênh YouTube đã tạo ngày 2026-12-04:** `@iapasoapaso-tech`, `@aibertahap-tech`, `@aikadam-tech`, `@aiippo-tech`. Trang Facebook làm tay theo hướng dẫn dưới.", "",
 "## Chọn ngôn ngữ",
 "Giữ đúng es, id, hi, ja: cả 4 đều đã có bản site đầy đủ (18 bài mỗi ngôn ngữ). Site còn có ko, ru, tr, ar, th, it, nhưng trong repo không có số liệu khán giả nên không có cơ sở để nói ngôn ngữ nào tốt hơn.", "",
 "## Lưu ý",
 "- Username Facebook dưới đây **chưa kiểm tra còn trống hay không**. Nếu bị trùng, dùng phương án 2, 3.",
 "- Username Facebook chỉ gồm chữ, số, dấu chấm. Trang mới có thể chưa đặt được username ngay.",
 "- Hạng mục (Category) Facebook cho cả 4 trang: **Education website** (Trang web giáo dục), giống bản mock của các trang hiện tại.",
 "- Mô tả nói “Chủ đề của series” chứ không nói “đang phát”, vì lúc soạn kênh chưa có video. Chỉ đăng mô tả khi giọng đọc AI và người duyệt đúng như câu minh bạch.",
 "- Toàn bộ chữ es/id/hi/ja do AI viết, **chưa được người bản xứ kiểm tra**.", "",
 "Ảnh xem nhanh: `brand/final5/preview-new.png` (khung đỏ = vùng an toàn).", "",
 "## Cách dựng trang Facebook (làm tay)",
 "1. Tạo Trang, dán **Tên**, chọn hạng mục, dán **Giới thiệu ngắn**.",
 "2. Ảnh đại diện và ảnh bìa: đúng đường dẫn ghi ở từng ngôn ngữ (nguồn: `brand/manifest.json`; avatar duyệt ở `brand/final6/preview-circle.png`).",
 "3. Website: dán link site của ngôn ngữ đó. Đặt username.",
 "4. Gửi lại link Trang để thêm vào `site/config.json` (`facebook_pages`).", ""]
for k, c in C.items():
    md += [f"## {c['title']}", "", f"**Tên:** `{c['name']}`  ·  dự phòng: `{c['alt'][0]}`, `{c['alt'][1]}`", "",
     "### Facebook", "Tên trang:", "```", c["name"], "```",
     f"Username: `{c['fb'][0]}` (dự phòng `{c['fb'][1]}`, `{c['fb'][2]}`)", "", "Hạng mục: `Education website`", "", "Giới thiệu ngắn:", "```", c["bio"], "```",
     "Website:", "```", f"{S}/{k}/", "```", f"Ảnh: `{MF.CHANNELS[k]['fb_avatar']}`, `{MF.CHANNELS[k]['cover']}`", "",
     "### YouTube", f"Handle: `{c['handle'][0]}` (kênh đã tạo 2026-12-04)", "", "Mô tả:", "```", c["desc"], "```", "Từ khóa kênh:", "```", c["kw"], "```",
     f"Link kênh: `{S}/{k}/`", "", f"Ảnh: avatar `{MF.CHANNELS[k]['yt_avatar']}`, banner `{MF.CHANNELS[k]['banner']}`, watermark `{MF.CHANNELS[k]['watermark']}`", "",
     "**Cần kiểm tra:**"] + [f"- {x}" for x in c["checks"]] + [""]
open(os.path.join(R, "NEW-CHANNELS.md"), "w", encoding="utf-8").write("\n".join(md))
print("ok", {k: (len(c["desc"]), len(c["kw"])) for k, c in C.items()})

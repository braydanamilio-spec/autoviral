# 4 kênh ngôn ngữ mới: es, id, hi, ja

**4 kênh YouTube đã tạo ngày 2026-12-04:** `@iapasoapaso-tech`, `@aibertahap-tech`, `@aikadam-tech`, `@aiippo-tech`. Trang Facebook làm tay theo hướng dẫn dưới.

## Chọn ngôn ngữ
Giữ đúng es, id, hi, ja: cả 4 đều đã có bản site đầy đủ (18 bài mỗi ngôn ngữ). Site còn có ko, ru, tr, ar, th, it, nhưng trong repo không có số liệu khán giả nên không có cơ sở để nói ngôn ngữ nào tốt hơn.

## Lưu ý
- Username Facebook dưới đây **chưa kiểm tra còn trống hay không**. Nếu bị trùng, dùng phương án 2, 3.
- Username Facebook chỉ gồm chữ, số, dấu chấm. Trang mới có thể chưa đặt được username ngay.
- Hạng mục (Category) Facebook cho cả 4 trang: **Education website** (Trang web giáo dục), giống bản mock của các trang hiện tại.
- Mô tả nói “Chủ đề của series” chứ không nói “đang phát”, vì lúc soạn kênh chưa có video. Chỉ đăng mô tả khi giọng đọc AI và người duyệt đúng như câu minh bạch.
- Toàn bộ chữ es/id/hi/ja do AI viết, **chưa được người bản xứ kiểm tra**.

Ảnh xem nhanh: `brand/final5/preview-new.png` (khung đỏ = vùng an toàn).

## Cách dựng trang Facebook (làm tay)
1. Tạo Trang, dán **Tên**, chọn hạng mục, dán **Giới thiệu ngắn**.
2. Ảnh đại diện và ảnh bìa: đúng đường dẫn ghi ở từng ngôn ngữ (nguồn: `brand/manifest.json`; avatar duyệt ở `brand/final6/preview-circle.png`).
3. Website: dán link site của ngôn ngữ đó. Đặt username.
4. Gửi lại link Trang để thêm vào `site/config.json` (`facebook_pages`).

## Tiếng Tây Ban Nha (es)

**Tên:** `Aprende IA Paso a Paso`  ·  dự phòng: `IA al Grano`, `IA Paso a Paso (YouTube từ chối)`

### Facebook
Tên trang:
```
Aprende IA Paso a Paso
```
Username: `iapasoapaso.tech` (dự phòng `iapasoapaso.guia`, `iaalgrano.tech`)

Hạng mục: `Education website`

Giới thiệu ngắn:
```
La IA explicada en 60 segundos. Herramientas y consejos, paso a paso.
```
Website:
```
https://aistepguide.com/es/
```
Ảnh: `brand/final6/es/fb-avatar-1080.png`, `brand/final5/es/fb-cover-1640x624.png`

### YouTube
Handle: `@iapasoapaso-tech` (kênh đã tạo 2026-12-04)

Mô tả:
```
Aprende IA Paso a Paso: la IA explicada en 60 segundos, sin rodeos.

Aquí aprendes a usar herramientas de inteligencia artificial paso a paso: Claude, ChatGPT, Gemini, NotebookLM, n8n y más. Cada vídeo trae 1 concepto, 1 ejemplo y 1 consejo que puedes usar hoy.

Temas de la serie: tokens y ventana de contexto, prompt caching, agentes de IA, RAG.

Cuéntame en los comentarios qué herramienta quieres ver en el próximo episodio.

Guías gratis: https://aistepguide.com/es/

Transparencia: la narración está generada con IA y una persona revisa cada vídeo antes de publicarlo.
```
Từ khóa kênh:
```
inteligencia artificial, IA, herramientas de IA, cómo usar la IA, ChatGPT, Claude, Gemini, prompts, tokens, ventana de contexto, agentes de IA, RAG, automatización, tutorial de IA, IA para principiantes, noticias de IA, shorts
```
Link kênh: `https://aistepguide.com/es/`

Ảnh: avatar `brand/final6/es/yt-avatar-800.png`, banner `brand/final5/es/yt-banner-2560x1440.png`, watermark `brand/final6/es/yt-watermark-300.png`

**Cần kiểm tra:**
- Chọn từ vựng chung Mỹ Latinh hay Tây Ban Nha: bản này dùng “vídeo” (Tây Ban Nha); Mỹ Latinh viết “video”.
- `config/channels.json` đang có sẵn tên “IA al Grano” (es-MX). kênh đã tạo dùng tên “Aprende IA Paso a Paso” vì YouTube từ chối “IA Paso a Paso”.

## Tiếng Indonesia (id)

**Tên:** `AI Bertahap`  ·  dự phòng: `AI Langkah demi Langkah`, `Belajar AI Bertahap`

### Facebook
Tên trang:
```
AI Bertahap
```
Username: `aibertahap.tech` (dự phòng `aibertahap.id`, `belajaraibertahap`)

Hạng mục: `Education website`

Giới thiệu ngắn:
```
AI dijelaskan dalam 60 detik. Alat dan tips, selangkah demi selangkah.
```
Website:
```
https://aistepguide.com/id/
```
Ảnh: `brand/final6/id/fb-avatar-1080.png`, `brand/final5/id/fb-cover-1640x624.png`

### YouTube
Handle: `@aibertahap-tech` (kênh đã tạo 2026-12-04)

Mô tả:
```
AI dijelaskan dalam 60 detik, tanpa basa-basi.

Di sini kamu belajar memakai alat kecerdasan buatan selangkah demi selangkah: Claude, ChatGPT, Gemini, NotebookLM, n8n, dan lainnya. Setiap video berisi 1 konsep, 1 contoh, dan 1 tips yang bisa langsung kamu pakai hari ini.

Topik serial: token dan jendela konteks, prompt caching, agen AI, RAG.

Tulis di komentar alat apa yang ingin kamu lihat di episode berikutnya.

Panduan gratis: https://aistepguide.com/id/

Transparansi: narasi dibuat dengan AI dan setiap video ditinjau oleh manusia sebelum diterbitkan.
```
Từ khóa kênh:
```
kecerdasan buatan, AI, alat AI, cara pakai AI, ChatGPT, Claude, Gemini, prompt, token, jendela konteks, agen AI, RAG, otomatisasi, teknologi, tutorial AI, AI untuk pemula, berita AI, shorts
```
Link kênh: `https://aistepguide.com/id/`

Ảnh: avatar `brand/final6/id/yt-avatar-800.png`, banner `brand/final5/id/yt-banner-2560x1440.png`, watermark `brand/final6/id/yt-watermark-300.png`

**Cần kiểm tra:**
- Tên chính “AI Bertahap”: người bản xứ xác nhận nghe tự nhiên (không bị hiểu là “AI theo giai đoạn”).

## Tiếng Hindi (hi, Ấn Độ)

**Tên:** `AI क़दम-दर-क़दम`  ·  dự phòng: `AI स्टेप बाय स्टेप`, `आसान AI गाइड`

### Facebook
Tên trang:
```
AI क़दम-दर-क़दम
```
Username: `aikadam.tech` (dự phòng `aikadamdarkadam`, `aasaanai.guide`)

Hạng mục: `Education website`

Giới thiệu ngắn:
```
60 सेकंड में AI को समझें। टूल और टिप्स, एक-एक क़दम में।
```
Website:
```
https://aistepguide.com/hi/
```
Ảnh: `brand/final6/hi/fb-avatar-1080.png`, `brand/final5/hi/fb-cover-1640x624.png`

### YouTube
Handle: `@aikadam-tech` (kênh đã tạo 2026-12-04)

Mô tả:
```
60 सेकंड में AI को समझें, बिना किसी घुमा-फिराव के।

यहाँ आप AI टूल एक-एक क़दम में सीखते हैं: Claude, ChatGPT, Gemini, NotebookLM, n8n और भी बहुत कुछ। हर वीडियो में 1 कॉन्सेप्ट, 1 उदाहरण और 1 टिप मिलती है, जिसे आप आज ही आज़मा सकते हैं।

सीरीज़ के विषय: टोकन और कॉन्टेक्स्ट विंडो, प्रॉम्प्ट कैशिंग, AI एजेंट, RAG।

कमेंट में बताइए कि अगले एपिसोड में आप कौन-सा टूल देखना चाहते हैं।

मुफ़्त गाइड: https://aistepguide.com/hi/

पारदर्शिता: आवाज़ AI से बनाई गई है और प्रकाशित होने से पहले हर वीडियो की जाँच एक व्यक्ति करता है।
```
Từ khóa kênh:
```
आर्टिफ़िशियल इंटेलिजेंस, AI, AI टूल, AI कैसे इस्तेमाल करें, AI in Hindi, ChatGPT, Claude, Gemini, प्रॉम्प्ट, टोकन, AI एजेंट, RAG, ऑटोमेशन, AI ट्यूटोरियल, AI for beginners, AI न्यूज़, shorts
```
Link kênh: `https://aistepguide.com/hi/`

Ảnh: avatar `brand/final6/hi/yt-avatar-800.png`, banner `brand/final5/hi/yt-banner-2560x1440.png`, watermark `brand/final6/hi/yt-watermark-300.png`

**Cần kiểm tra:**
- Tên, tagline “60 सेकंड में AI को समझें” và mô tả: cần người bản xứ đọc lại.
- Dấu nukta (क़दम, मुफ़्त) viết theo đúng cách site đang dùng.

## Tiếng Nhật (ja)

**Tên:** `一歩ずつAI`  ·  dự phòng: `AIステップ・バイ・ステップ`, `ゼロからAI`

### Facebook
Tên trang:
```
一歩ずつAI
```
Username: `aiippo.tech` (dự phòng `ippozutsu.ai`, `zerokaraai.tech`)

Hạng mục: `Education website`

Giới thiệu ngắn:
```
60秒でわかるAI解説。ツールと使い方のコツを一歩ずつ。
```
Website:
```
https://aistepguide.com/ja/
```
Ảnh: `brand/final6/ja/fb-avatar-1080.png`, `brand/final5/ja/fb-cover-1640x624.png`

### YouTube
Handle: `@aiippo-tech` (kênh đã tạo 2026-12-04)

Mô tả:
```
60秒でわかるAI解説。前置きなしで要点だけ。

このチャンネルでは、Claude, ChatGPT, Gemini, NotebookLM, n8nなどのAIツールの使い方を一歩ずつ学べます。1本の動画につき、1つの概念、1つの具体例、今日から使えるコツを1つ紹介します。

シリーズのテーマ：トークンとコンテキストウィンドウ、プロンプトキャッシュ、AIエージェント、RAG。

次に取り上げてほしいツールは、ぜひコメントで教えてください。

無料ガイド：https://aistepguide.com/ja/

AI利用について：ナレーションはAIで生成し、公開前にすべての動画を人が確認しています。
```
Từ khóa kênh:
```
AI, 人工知能, 生成AI, AIツール, AI 使い方, ChatGPT, Claude, Gemini, プロンプト, トークン, コンテキストウィンドウ, AIエージェント, RAG, 自動化, AI 初心者, AIニュース, shorts
```
Link kênh: `https://aistepguide.com/ja/`

Ảnh: avatar `brand/final6/ja/yt-avatar-800.png`, banner `brand/final5/ja/yt-banner-2560x1440.png`, watermark `brand/final6/ja/yt-watermark-300.png`

**Cần kiểm tra:**
- Tên “一歩ずつAI” và câu trong mô tả: cần người bản xứ đọc lại (độ tự nhiên, mức lịch sự です・ます).

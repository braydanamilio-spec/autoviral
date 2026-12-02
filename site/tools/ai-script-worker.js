/* OPTIONAL Cloudflare Worker (free plan) behind the video maker's "AI-write script" button. NOT deployed yet.
   Secrets (wrangler secret / dashboard, never in repo): GEMINI_API_KEY, TURNSTILE_SECRET. KV binding: RATE (free KV).
   Free-quota protection: Turnstile + per-IP 5/day + GLOBAL daily cap (DAILY_CAP, default 200) -> when reached returns 429 and the page falls back to the offline helper. Never bills: free Gemini tier has no billing attached. */
const ORIGINS = ["https://aistepguide.com", "https://www.aistepguide.com"];
export default {
  async fetch(req, env) {
    const o = req.headers.get("Origin") || "";
    const cors = { "Access-Control-Allow-Origin": ORIGINS.includes(o) ? o : ORIGINS[0], "Access-Control-Allow-Headers": "content-type", "Vary": "Origin" };
    if (req.method === "OPTIONS") return new Response(null, { headers: cors });
    if (req.method !== "POST" || !ORIGINS.includes(o)) return new Response("no", { status: 403, headers: cors });
    let b; try { b = await req.json(); } catch { return new Response("bad", { status: 400, headers: cors }); }
    const topic = String(b.topic || "").slice(0, 120), lang = ["en","vi","pt","de","fr"].includes(b.lang) ? b.lang : "en";
    if (topic.length < 3) return new Response("topic", { status: 400, headers: cors });
    const ts = await fetch("https://challenges.cloudflare.com/turnstile/v0/siteverify", { method: "POST", body: new URLSearchParams({ secret: env.TURNSTILE_SECRET, response: String(b.token || ""), remoteip: req.headers.get("CF-Connecting-IP") || "" }) }).then(r => r.json()).catch(() => ({}));
    if (!ts.success) return new Response("captcha", { status: 403, headers: cors });
    const day = new Date().toISOString().slice(0, 10), ip = req.headers.get("CF-Connecting-IP") || "x";
    const kIp = `ip:${day}:${ip}`, kAll = `all:${day}`, cap = +env.DAILY_CAP || 200;
    const nIp = +(await env.RATE.get(kIp) || 0), nAll = +(await env.RATE.get(kAll) || 0);
    if (nIp >= 5 || nAll >= cap) return new Response("quota", { status: 429, headers: cors });
    await env.RATE.put(kIp, String(nIp + 1), { expirationTtl: 90000 }); await env.RATE.put(kAll, String(nAll + 1), { expirationTtl: 90000 });
    const prompt = `Write a 30-second explainer video script about "${topic}" in language code ${lang}. 6-8 lines, one scene per line, format "Short title | one spoken sentence (max 18 words)". Line 1 is the hook. Include one line starting with "# " then a number/stat, a pipe, and its label. Plain beginner words, no claims you cannot back up, no markdown. Output only the lines.`;
    const r = await fetch(`https://generativelanguage.googleapis.com/v1beta/models/gemini-2.0-flash:generateContent?key=${env.GEMINI_API_KEY}`, { method: "POST", headers: { "content-type": "application/json" }, body: JSON.stringify({ contents: [{ parts: [{ text: prompt }] }], generationConfig: { maxOutputTokens: 500 } }) });
    if (!r.ok) return new Response("upstream", { status: 502, headers: cors });
    const j = await r.json(); const text = (j.candidates?.[0]?.content?.parts?.[0]?.text || "").slice(0, 2500);
    return new Response(JSON.stringify({ script: text }), { headers: { ...cors, "content-type": "application/json" } });
  }
};

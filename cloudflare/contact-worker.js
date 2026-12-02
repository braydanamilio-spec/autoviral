// Cloudflare Worker: aistepguide.com contact form backend (free tier).
// Bindings (dashboard -> Worker -> Settings):
//   Secret   TURNSTILE_SECRET   Turnstile secret key (never commit)
//   Send email binding  MAILER  (Email Routing, destination = verified owner address)
//   Variables  TO_EMAIL (verified destination), FROM_EMAIL (e.g. contact@aistepguide.com)
//   KV namespace RATE (optional; falls back to in-memory)
// Deploy: paste into the Workers dashboard editor. Route: contact.aistepguide.com or workers.dev URL.
import { EmailMessage } from "cloudflare:email";

const ALLOWED_ORIGINS = ["https://aistepguide.com", "https://www.aistepguide.com"];
const LIMIT = 5, WINDOW_S = 3600;
const mem = new Map();

const cors = (origin) => ({
  "Access-Control-Allow-Origin": ALLOWED_ORIGINS.includes(origin) ? origin : ALLOWED_ORIGINS[0],
  "Access-Control-Allow-Methods": "POST, OPTIONS",
  "Access-Control-Allow-Headers": "Content-Type",
  "Vary": "Origin",
});
const json = (o, status, origin) =>
  new Response(JSON.stringify(o), { status, headers: { "Content-Type": "application/json", ...cors(origin) } });
const clean = (s, n) => String(s ?? "").replace(/[\r\n]+/g, " ").trim().slice(0, n);

async function rateLimited(env, ip) {
  const key = "rl:" + ip, now = Math.floor(Date.now() / 1000);
  if (env.RATE) {
    const n = parseInt((await env.RATE.get(key)) || "0", 10);
    if (n >= LIMIT) return true;
    await env.RATE.put(key, String(n + 1), { expirationTtl: WINDOW_S });
    return false;
  }
  const e = mem.get(key);
  if (!e || now - e.t > WINDOW_S) { mem.set(key, { t: now, n: 1 }); return false; }
  e.n++; return e.n > LIMIT;
}

export default {
  async fetch(req, env) {
    const origin = req.headers.get("Origin") || "";
    if (req.method === "OPTIONS") return new Response(null, { status: 204, headers: cors(origin) });
    if (req.method !== "POST") return json({ ok: false, error: "method" }, 405, origin);
    if (!ALLOWED_ORIGINS.includes(origin)) return json({ ok: false, error: "origin" }, 403, origin);

    let f;
    try { f = await req.json(); } catch { return json({ ok: false, error: "json" }, 400, origin); }

    if (f.website) return json({ ok: true }, 200, origin); // honeypot: pretend success

    const name = clean(f.name, 100), email = clean(f.email, 200), topic = clean(f.topic, 40) || "general";
    const subject = clean(f.subject, 150), message = String(f.message ?? "").trim().slice(0, 5000);
    if (!name || !/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(email) || message.length < 10)
      return json({ ok: false, error: "invalid" }, 400, origin);

    const ip = req.headers.get("CF-Connecting-IP") || "0";
    if (await rateLimited(env, ip)) return json({ ok: false, error: "rate" }, 429, origin);

    const body = new URLSearchParams({ secret: env.TURNSTILE_SECRET, response: String(f.token || ""), remoteip: ip });
    const v = await (await fetch("https://challenges.cloudflare.com/turnstile/v0/siteverify", { method: "POST", body })).json();
    if (!v.success) return json({ ok: false, error: "captcha" }, 403, origin);

    const from = env.FROM_EMAIL, to = env.TO_EMAIL;
    const raw = [
      `From: AIStepGuide Contact <${from}>`,
      `To: ${to}`,
      `Reply-To: ${name.replace(/[<>"]/g, "")} <${email}>`,
      `Subject: [aistepguide ${topic}] ${subject || "New message"}`,
      `Message-ID: <${crypto.randomUUID()}@aistepguide.com>`,
      `Date: ${new Date().toUTCString()}`,
      "MIME-Version: 1.0",
      "Content-Type: text/plain; charset=utf-8",
      "",
      `Name: ${name}`, `Email: ${email}`, `Topic: ${topic}`, `Lang: ${clean(f.lang, 5)}`, "",
      message,
    ].join("\r\n");
    try {
      await env.MAILER.send(new EmailMessage(from, to, raw));
    } catch (e) {
      return json({ ok: false, error: "send" }, 502, origin);
    }
    return json({ ok: true }, 200, origin);
  },
};

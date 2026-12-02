# Contact form + domain email (aistepguide.com)

Owner: `the owner mailbox` receives everything. Cost: **$0** (Cloudflare free: Email Routing, Workers 100k req/day, Turnstile).

## Addresses (Cloudflare Email Routing → forwards to the owner's Gmail)
`hello@` · `contact@` · `partners@` · `press@` · `legal@` `aistepguide.com`
Use: hello = general, contact = form sender / support, partners = sponsors & collabs, press = media, legal = DMCA/privacy/terms.
Catch-all is **disabled (drop)** on purpose (anti-spam).

## DNS (Cloudflare zone, nameservers `armando.ns.cloudflare.com` / `brianna.ns.cloudflare.com`)
- Firebase Hosting records kept **DNS only (grey cloud)**: `A @ 199.36.158.100`, `TXT @ hosting-site=aistepguide`, `CNAME www → aistepguide.web.app` (www 301 → apex).
- Email Routing: MX 94/59/64 `route{1,2,3}.mx.cloudflare.net`, SPF `v=spf1 include:_spf.mx.cloudflare.net ~all`, DKIM `cf2024-1._domainkey`.
- DMARC `_dmarc`: `v=DMARC1; p=none; adkim=r; aspf=r` (no `rua`, no mailbox needed). After a few weeks of clean mail it can be tightened to `p=quarantine`.
- Worker custom domain: `contact-api.aistepguide.com` (proxied by Cloudflare, only that host).

## Form backend
- **Endpoint (POST JSON):** `https://aistepguide-contact.vintagezulilyjewelry.workers.dev/` — **works now** (verified). `https://contact-api.aistepguide.com/` is attached but its dedicated cert was still "Pending Validation (TXT)" at write time (Cloudflare → aistepguide.com → SSL/TLS → Edge certificates; auto-completes, usually minutes–hours). Until `curl -I https://contact-api.aistepguide.com/` answers (405), put the workers.dev URL in the snippet's `fetch(...)`, then switch.
- **Turnstile site key (public):** `0x4AAAAAAGcBYWxlI1QAh-Qn` (widget `aistepguide-contact`, hostname `aistepguide.com`, mode Managed). Secret key lives only in the Worker secret `TURNSTILE_SECRET`.
- Code: `autoviral/cloudflare/contact-worker.js` (deployed copy is the same code on one line). Bindings: `MAILER` (send_email), vars `TO_EMAIL`, `FROM_EMAIL=contact@aistepguide.com`, secret `TURNSTILE_SECRET`.
- Protections: CORS only `https://aistepguide.com` / `https://www.aistepguide.com`; origin check (403 otherwise); honeypot field `website` (silently accepted); Turnstile server-side verify; validation (name, email regex, message ≥10 chars, caps 100/200/150/5000); header-injection stripping; in-memory rate limit 5 submissions/hour/IP per isolate (bind a KV namespace `RATE` for a global limit).
- Responses: `{ok:true}` 200 · 400 `invalid|json` · 403 `origin|captcha` · 429 `rate` · 502 `send` (e.g. destination not verified).
- Mail arrives from `contact@aistepguide.com` with **Reply-To = visitor**, subject `[aistepguide <topic>] <subject>`.

## HTML + JS snippet for the site's contact page
```html
<form id="contact-form" novalidate>
  <label><span data-i18n="name">Name</span><input name="name" required maxlength="100" autocomplete="name"></label>
  <label><span data-i18n="email">Email</span><input name="email" type="email" required maxlength="200" autocomplete="email"></label>
  <label><span data-i18n="topic">Topic</span>
    <select name="topic">
      <option value="general" data-i18n="t_general">General</option>
      <option value="partners" data-i18n="t_partners">Partnership / sponsorship</option>
      <option value="press" data-i18n="t_press">Press</option>
      <option value="legal" data-i18n="t_legal">Legal / privacy / copyright</option>
    </select></label>
  <label><span data-i18n="subject">Subject</span><input name="subject" maxlength="150"></label>
  <label><span data-i18n="message">Message</span><textarea name="message" required minlength="10" maxlength="5000" rows="6"></textarea></label>
  <input name="website" tabindex="-1" autocomplete="off" aria-hidden="true" style="position:absolute;left:-9999px;opacity:0">
  <div class="cf-turnstile" data-sitekey="0x4AAAAAAGcBYWxlI1QAh-Qn" data-theme="auto"></div>
  <button type="submit" data-i18n="send">Send</button>
  <p id="contact-status" role="status" aria-live="polite"></p>
  <p class="small" data-i18n="privacy">We only use your name, email and message to reply to you. See our Privacy Policy.</p>
</form>
<script src="https://challenges.cloudflare.com/turnstile/v0/api.js" async defer></script>
<script>
(() => {
  const L = {
    en: {name:"Name",email:"Email",topic:"Topic",subject:"Subject",message:"Message",send:"Send",t_general:"General",t_partners:"Partnership / sponsorship",t_press:"Press",t_legal:"Legal / privacy / copyright",ok:"Thanks! Your message was sent. We usually reply within 2–3 days.",err:"Could not send. Please check the fields and try again, or email hello@aistepguide.com.",rate:"Too many messages. Please try again later.",captcha:"Please complete the verification.",privacy:"We only use your name, email and message to reply to you. See our Privacy Policy."},
    vi: {name:"Họ tên",email:"Email",topic:"Chủ đề",subject:"Tiêu đề",message:"Nội dung",send:"Gửi",t_general:"Chung",t_partners:"Hợp tác / tài trợ",t_press:"Báo chí",t_legal:"Pháp lý / quyền riêng tư / bản quyền",ok:"Cảm ơn bạn! Tin nhắn đã được gửi. Chúng tôi thường phản hồi trong 2–3 ngày.",err:"Không gửi được. Vui lòng kiểm tra lại hoặc email hello@aistepguide.com.",rate:"Bạn gửi quá nhiều. Vui lòng thử lại sau.",captcha:"Vui lòng hoàn tất xác minh.",privacy:"Chúng tôi chỉ dùng họ tên, email và nội dung để phản hồi bạn. Xem Chính sách quyền riêng tư."},
    pt: {name:"Nome",email:"E-mail",topic:"Assunto",subject:"Título",message:"Mensagem",send:"Enviar",t_general:"Geral",t_partners:"Parceria / patrocínio",t_press:"Imprensa",t_legal:"Jurídico / privacidade / direitos autorais",ok:"Obrigado! Sua mensagem foi enviada. Respondemos em 2–3 dias.",err:"Não foi possível enviar. Verifique os campos ou escreva para hello@aistepguide.com.",rate:"Muitas mensagens. Tente novamente mais tarde.",captcha:"Conclua a verificação.",privacy:"Usamos seu nome, e-mail e mensagem apenas para responder. Veja a Política de Privacidade."},
    de: {name:"Name",email:"E-Mail",topic:"Thema",subject:"Betreff",message:"Nachricht",send:"Senden",t_general:"Allgemein",t_partners:"Kooperation / Sponsoring",t_press:"Presse",t_legal:"Recht / Datenschutz / Urheberrecht",ok:"Danke! Deine Nachricht wurde gesendet. Wir antworten meist in 2–3 Tagen.",err:"Senden fehlgeschlagen. Bitte Felder prüfen oder an hello@aistepguide.com schreiben.",rate:"Zu viele Nachrichten. Bitte später erneut versuchen.",captcha:"Bitte die Verifizierung abschließen.",privacy:"Wir nutzen Name, E-Mail und Nachricht nur, um dir zu antworten. Siehe Datenschutzerklärung."},
    fr: {name:"Nom",email:"E-mail",topic:"Sujet",subject:"Objet",message:"Message",send:"Envoyer",t_general:"Général",t_partners:"Partenariat / sponsoring",t_press:"Presse",t_legal:"Juridique / confidentialité / droits d'auteur",ok:"Merci ! Votre message a été envoyé. Nous répondons généralement sous 2–3 jours.",err:"Envoi impossible. Vérifiez les champs ou écrivez à hello@aistepguide.com.",rate:"Trop de messages. Réessayez plus tard.",captcha:"Veuillez terminer la vérification.",privacy:"Nous utilisons votre nom, e-mail et message uniquement pour vous répondre. Voir la Politique de confidentialité."}
  };
  const lang = (document.documentElement.lang || "en").slice(0, 2);
  const T = L[lang] || L.en;
  document.querySelectorAll("#contact-form [data-i18n]").forEach(e => { if (T[e.dataset.i18n]) e.textContent = T[e.dataset.i18n]; });
  const form = document.getElementById("contact-form"), st = document.getElementById("contact-status");
  form.addEventListener("submit", async ev => {
    ev.preventDefault();
    const fd = new FormData(form), token = fd.get("cf-turnstile-response");
    if (!token) { st.textContent = T.captcha; return; }
    const btn = form.querySelector("button"); btn.disabled = true;
    try {
      const r = await fetch("https://contact-api.aistepguide.com/", {
        method: "POST", headers: {"Content-Type": "application/json"},
        body: JSON.stringify({name: fd.get("name"), email: fd.get("email"), topic: fd.get("topic"), subject: fd.get("subject"),
          message: fd.get("message"), website: fd.get("website"), lang, token})
      });
      const j = await r.json().catch(() => ({}));
      if (j.ok) { st.textContent = T.ok; form.reset(); }
      else st.textContent = j.error === "rate" ? T.rate : j.error === "captcha" ? T.captcha : T.err;
    } catch (e) { st.textContent = T.err; }
    btn.disabled = false;
    if (window.turnstile) window.turnstile.reset();
  });
})();
</script>
```
Site notes: the CSP (if any) must allow `script-src https://challenges.cloudflare.com`, `frame-src https://challenges.cloudflare.com`, `connect-src https://contact-api.aistepguide.com`. Show the plain addresses (hello@/partners@/press@/legal@) on the page too, as a fallback.

## Privacy-policy text (what the form collects)
- Collected on submit: name, email address, topic, subject, message, interface language, and (technically, not stored by us) IP address, processed by Cloudflare Turnstile for bot protection and by the Worker for rate limiting.
- Purpose: reply to your message only. No marketing, no newsletter, no profiling, no selling/sharing.
- Where it goes: delivered by email to the site owner's mailbox (Gmail); no database or copy is kept on our servers. Cloudflare (Turnstile, Workers, Email Routing) and Google (mail) act as processors.
- Retention: emails are kept as long as needed to handle the request, then deleted on request (write to legal@aistepguide.com). Rights: access, rectification, deletion (GDPR/LGPD).
- Turnstile sets no tracking cookies for ad purposes; mention it in the cookie section if a consent banner is used.

## What the owner must still do
1. **Click the verification link in Gmail** (`the owner mailbox`, mail from Cloudflare "Verify your email address"). Until then forwarding stays "Pending" and form mails return 502 `send`. Check: Cloudflare → aistepguide.com → Email → Routing → Destination addresses = Verified.
2. Optional "Send as" for replying from `contact@aistepguide.com`: not needed (free tier has no SMTP). Alternatives: reply from Gmail normally (Reply-To is the visitor), or Gmail → Settings → Accounts → "Send mail as" using Gmail's own SMTP (recipient sees "via gmail.com"), or Cloudflare Email Sending (beta, paid features may apply — leave off).
3. Gmail filters: keep `hello@`… in the inbox; if mails land in Spam, mark "Not spam" once.

## Verified (2026-12-02)
Nameservers → Cloudflare (public NS answers), `https://aistepguide.com` 200, www → 301 apex, MX/SPF/DKIM/DMARC present, 5 routing rules Active, Worker returns CORS preflight 204 for the site origin, 403 `origin` for others, 403 `captcha` for a bad token (so Turnstile secret is wired). A full end-to-end delivery test needs a real Turnstile token (browser) and the verified destination.

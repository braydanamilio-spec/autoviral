// Pages Function for /admin only (_routes.json). Cloudflare Access protects the custom domain, not *.pages.dev,
// so on any other hostname the owner dashboard must not be served at all.
const ALLOWED = ["aistepguide.com", "www.aistepguide.com"];
export const onRequest = (ctx) =>
  ALLOWED.includes(new URL(ctx.request.url).hostname)
    ? ctx.next()
    : new Response("Not found", { status: 404, headers: { "Content-Type": "text/plain", "X-Robots-Tag": "noindex", "Cache-Control": "no-store" } });

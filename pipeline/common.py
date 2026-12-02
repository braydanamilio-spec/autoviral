"""Shared helpers (stdlib only, Python >= 3.9). No network at import time."""
from __future__ import annotations
import hashlib, html, json, os, re, time, unicodedata, urllib.request, urllib.error, urllib.parse
from datetime import datetime, timezone

ROOT = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(ROOT)
DATA = os.path.join(ROOT, "data")
CACHE = os.environ.get("NEWS_CACHE_DIR", os.path.join(ROOT, ".cache"))
LANGS = ["en", "vi", "pt-BR", "de", "fr"]
UA = "AutoViralNewsBot/1.0 (+https://aistepguide.com/about/; polite RSS reader, honours robots.txt)"


def now() -> datetime:
    return datetime.now(timezone.utc)


def iso(dt: datetime) -> str:
    return dt.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def parse_ts(s):
    """Parse RFC822 / ISO8601 into aware UTC datetime; None if unparseable."""
    if not s:
        return None
    s = s.strip()
    try:
        from email.utils import parsedate_to_datetime
        d = parsedate_to_datetime(s)
        if d.tzinfo is None:
            d = d.replace(tzinfo=timezone.utc)
        return d.astimezone(timezone.utc)
    except Exception:
        pass
    try:
        d = datetime.fromisoformat(s.replace("Z", "+00:00"))
        if d.tzinfo is None:
            d = d.replace(tzinfo=timezone.utc)
        return d.astimezone(timezone.utc)
    except Exception:
        return None


def load(path, default=None):
    try:
        with open(path, encoding="utf-8") as f:
            return json.load(f)
    except (OSError, ValueError):
        return default


def dumps(obj) -> str:
    """Deterministic JSON (sorted keys, stable) so unchanged data => identical bytes => no git diff."""
    return json.dumps(obj, ensure_ascii=False, indent=1, sort_keys=True) + "\n"


def save_if_changed(path, obj) -> bool:
    new = dumps(obj)
    try:
        if open(path, encoding="utf-8").read() == new:
            return False
    except OSError:
        pass
    os.makedirs(os.path.dirname(path), exist_ok=True)
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        f.write(new)
    os.replace(tmp, path)
    return True


def sha(s: str, n=12) -> str:
    return hashlib.sha1(s.encode("utf-8")).hexdigest()[:n]


_TRACK = re.compile(r"^(utm_|fbclid|gclid|mc_|ref$|ref_src|source$|cmpid|share$|s$|t$)", re.I)


def norm_url(u: str) -> str:
    try:
        p = urllib.parse.urlsplit(u.strip())
    except ValueError:
        return u
    host = p.netloc.lower()
    host = host[4:] if host.startswith("www.") else host
    q = [(k, v) for k, v in urllib.parse.parse_qsl(p.query) if not _TRACK.match(k)]
    path = re.sub(r"/index\.(html?|php)$", "/", p.path)
    path = path.rstrip("/") or "/"
    return urllib.parse.urlunsplit(("https", host, path, urllib.parse.urlencode(sorted(q)), ""))


def domain(u: str) -> str:
    h = urllib.parse.urlsplit(u).netloc.lower()
    h = h[4:] if h.startswith("www.") else h
    parts = h.split(".")
    return ".".join(parts[-2:]) if len(parts) > 2 and parts[-2] not in ("co", "com") else h


def strip_html(s: str) -> str:
    s = re.sub(r"(?is)<(script|style).*?</\1>", " ", s or "")
    s = re.sub(r"(?s)<[^>]+>", " ", s)
    return re.sub(r"\s+", " ", html.unescape(s)).strip()


def fold(s: str) -> str:
    s = unicodedata.normalize("NFKD", (s or "").lower())
    s = "".join(c for c in s if not unicodedata.combining(c)).replace("đ", "d")
    return s


def words(s: str):
    return re.findall(r"[^\W_]+", fold(s))


def http_get(url, headers=None, timeout=20, retries=3, etag=None, last_mod=None, max_bytes=3_000_000, total=60):
    """GET with retries/backoff + conditional headers. Returns (status, headers_dict, body_bytes).
    status 304 => body b''. Raises RuntimeError after final failure. Retries on 429/5xx/network, honours Retry-After (<=60s)."""
    h = {"User-Agent": UA, "Accept": "application/rss+xml, application/atom+xml, application/xml, application/json, text/html;q=0.8, */*;q=0.5",
         "Accept-Encoding": "identity"}
    h.update(headers or {})
    if etag:
        h["If-None-Match"] = etag
    if last_mod:
        h["If-Modified-Since"] = last_mod
    err = None
    t0 = time.time()
    for attempt in range(retries):
        if attempt and time.time() - t0 > total:
            break
        try:
            req = urllib.request.Request(url, headers=h)
            with urllib.request.urlopen(req, timeout=timeout) as r:
                body = r.read(max_bytes + 1)
                if len(body) > max_bytes:
                    raise RuntimeError("response too large")
                return r.status, {k.lower(): v for k, v in r.headers.items()}, body
        except urllib.error.HTTPError as e:
            if e.code == 304:
                return 304, {k.lower(): v for k, v in e.headers.items()}, b""
            err = "HTTP %s" % e.code
            if e.code not in (429, 500, 502, 503, 504):
                break
            ra = e.headers.get("Retry-After", "")
            time.sleep(min(60, int(ra)) if ra.isdigit() else 2 ** attempt * 2)
        except (urllib.error.URLError, TimeoutError, OSError) as e:
            err = "net: %s" % getattr(e, "reason", e)
            time.sleep(2 ** attempt * 2)
    raise RuntimeError(err or "failed")

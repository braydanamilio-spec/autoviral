"""Reader for brand/manifest.json, the single source of truth for channel brand assets, names and handles."""
import json, os
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
DATA = json.load(open(os.path.join(ROOT, "brand", "manifest.json"), encoding="utf-8"))
CHANNELS = DATA["channels"]
def path(lang, key):
    return os.path.join(ROOT, CHANNELS[lang][key])

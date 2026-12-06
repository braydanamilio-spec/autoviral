"""Shared QC standards (scripts/qc_data/standards.json): duration window, scene count, words per scene, wpm, estimate."""
import json, os

PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "qc_data", "standards.json")


def load():
    return json.load(open(PATH, encoding="utf-8"))


def wpm(lang, S=None):
    return (S or load())["wpm"].get(lang, 150)


def estimate_s(words, scenes, chapters, lang, kind="long", S=None):
    """Seconds of a video: speech + chapter cards + pause per scene."""
    S = S or load(); k = S[kind]
    return words / wpm(lang, S) * 60.0 + chapters * k.get("chapter_card_s", 0) + scenes * k.get("pause_s_per_scene", 0)


def prompt_text(kind="long"):
    """The rule block to paste into a script-writing prompt."""
    S = load(); k = S[kind]; lo, hi = k["duration_s"]; a, b = k["scene_count"]
    t = k.get("scene_words_target")
    return ("Length: %d-%d s (%.1f-%.1f min); %d-%d scenes%s; at most %d words of narration per scene; one visual beat for about every %s s of speech."
            % (lo, hi, lo / 60.0, hi / 60.0, a, b, (", about %d-%d words each" % tuple(t)) if t else "", k["scene_words_max"], k.get("beat_every_s_of_speech", 3)))

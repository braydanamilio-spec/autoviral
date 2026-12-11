#!/usr/bin/env python3
"""Unit tests for scripts/qc_pre.py and scripts/qc_post.py (synthetic fixtures; needs ffmpeg + Pillow). Usage: python3 tests/check_qc.py"""
import json, os, subprocess, sys, tempfile, unittest
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
import qc_pre, qc_post
GOOD = os.path.join(ROOT, "render", "long", "context-windows.vi.json")
qc_pre.LOGO_SCAN = []          # unit tests must not depend on the repo's asset folders (the real gate scans them)

def good_script():
    say = lambda t: t
    intro = [{"v": "title", "say": "Why does AI forget? Ten messages later, it is gone.", "lines": ["AI FORGETS", "WHY?"], "tag": "CONTEXT"}]
    def sc(i): return {"v": ["stat", "flow", "compare", "points", "meter", "quote"][i % 6], "say": "Scene %d explains one idea with 3 clear steps." % i, "value": "%d tokens" % (i + 100), "label": "tokens in use", "src": "s%d" % (i % 3),
                       "nodes": ["a", "b"], "caption": "caption text here", "left": {"title": "left", "items": ["x"]}, "right": {"title": "right", "items": ["y"]}, "items": ["one point", "two point"], "pct": 50, "color": "cyan", "text": "quote text here", "tag": "TAG"}
    chaps = [{"title": "Intro", "intro": True, "scenes": intro}]
    for c in range(5):
        chaps.append({"title": ("Go deeper: internals" if c == 3 else "Part %d" % c), "scenes": [sc(c * 6 + k) for k in range(6)]})
    chaps[-1]["scenes"][-1]["say"] = "Recap: try this checklist today. Next step: test it yourself."
    for ch in chaps[1:]:
        for s in ch["scenes"]:
            s["say"] = qc_pre.visible_text(s) + ". " + " ".join(["Plain words make this idea clear and short."] * 4) + " Try it now."
    return {"outro": {"takeaway": "a", "action": "b", "next": "c"}, "lang": "en", "series": "AI STEP BY STEP", "ep": "LONG 9", "title": "Test", "thumb": {"line1": "A", "line2": "B", "badge": "?", "tag": "T"}, "format": "benchmark",
            "value_types": ["own_benchmark", "calculation", "comparison_table"], "disclosure": "AI-generated voice.",
            "sources": [{"url": "https://docs.anthropic.com/x", "verified": "2026-12-01", "claim": "a"}, {"url": "https://platform.openai.com/docs", "verified": "2026-12-01", "claim": "b"}, {"url": "https://arxiv.org/abs/1", "verified": "2026-12-01", "claim": "c"}],
            "chapters": chaps}

class AsrRef(unittest.TestCase):
    def test_voiced_chapter_titles_in_reference(self):   # render_long voices non-intro chapter titles (vsay): they are part of the spoken text
        S = {"chapters": [{"title": "Intro", "intro": True, "scenes": [{"say": "a b"}]}, {"title": "Part one", "scenes": [{"say": "c"}, {"say": "d"}]}]}
        self.assertEqual(qc_post.script_text(S), "a b Part one c d")
        self.assertEqual(qc_post.script_text({"scenes": [{"say": "x"}, {"say": "y"}]}), "x y")

class SceneSplit(unittest.TestCase):
    def test_crossfade_counts_as_cut(self):   # HF crossfade on dark slides: many small scores, none > 0.1
        sc = [(i / 24.0, 0.002) for i in range(240)] + [(10 + i / 24.0, 0.035) for i in range(1, 9)] + [(10.4 + i / 24.0, 0.002) for i in range(1, 240)]
        sc.sort(); segs = qc_post.segs_from_scores(sc, 20.4)
        self.assertEqual(len(segs), 2); self.assertTrue(9.9 < segs[1][0] < 10.45)
    def test_hard_cut_and_noise(self):
        sc = [(i / 24.0, 0.002) for i in range(480)]; sc[200] = (sc[200][0], 0.4)
        self.assertEqual(len(qc_post.segs_from_scores(sc, 20.0)), 2)
    def test_long_segment_subsampled(self):
        self.assertEqual(qc_post.sample_times(10, 15), [13.2])
        self.assertEqual([round(x, 1) for x in qc_post.sample_times(186.3, 217.0)], [189.5, 196.5, 203.5, 210.5])

class Ending(unittest.TestCase):
    def crit(self, S):
        with tempfile.TemporaryDirectory() as td:
            p = os.path.join(td, "t9.en.json"); json.dump(S, open(p, "w")); return " | ".join(qc_pre.evaluate(p, hist_base=td)["critical"])
    def test_missing_end_card_blocks(self):
        S = good_script(); del S["outro"]; self.assertIn("no end card", self.crit(S))
    def test_missing_next_action_blocks(self):
        S = good_script()
        for s in S["chapters"][-1]["scenes"][-3:]: s["say"] = "That is all."
        self.assertIn("no ending", self.crit(S))
    def test_flat_hook_blocks(self):
        S = good_script(); S["chapters"][0]["scenes"][0]["say"] = "This video is about context."
        self.assertIn("no hook", self.crit(S))

class Pre(unittest.TestCase):
    def ev(self, S):
        with tempfile.TemporaryDirectory() as td:
            p = os.path.join(td, "t9.en.json"); json.dump(S, open(p, "w")); return qc_pre.evaluate(p, hist_base=td)
    def test_good_scores_high(self):
        r = self.ev(good_script()); self.assertGreaterEqual(r["score"], 85, r["fixes"]); self.assertEqual(r["critical"], [])
    def test_no_sources_is_critical(self):
        S = good_script(); S.pop("sources"); r = self.ev(S)
        self.assertTrue(any("sources" in c for c in r["critical"])); self.assertEqual(r["status"], "qc_failed")
    def test_picture_not_matching_narration_blocks(self):
        S = good_script()
        for ch in S["chapters"][1:]:
            for s in ch["scenes"]: s["say"] = "Zebras wander quietly outside."
        self.assertTrue(any("picture does not match" in c for c in self.ev(S)["critical"]))
    def test_stock_and_banned(self):
        S = good_script(); S["chapters"][1]["scenes"][0]["stock"] = "pexels:ocean"; S["chapters"][1]["scenes"][1]["say"] += " This is a miracle."
        r = self.ev(S); self.assertTrue(any("stock" in c for c in r["critical"])); self.assertTrue(any("banned" in c for c in r["critical"]))
    def test_hook_greeting_critical(self):
        S = good_script(); S["chapters"][0]["scenes"][0]["say"] = "Hello and welcome to my channel today."; self.assertTrue(any("greeting" in c for c in self.ev(S)["critical"]))
    def test_weights_sum(self): self.assertEqual(sum(qc_pre.WEIGHTS.values()), 100)
    def test_judge_lowers_only(self):
        S = good_script()
        with tempfile.TemporaryDirectory() as td:
            p = os.path.join(td, "t9.en.json"); json.dump(S, open(p, "w")); base = qc_pre.evaluate(p, hist_base=td)
            j = {"criteria": {"depth": {"score": 2, "max": 12, "fixes": ["thin"]}, "hook": {"score": 12, "max": 12}}}
            r = qc_pre.evaluate(p, hist_base=td, judge=j)
        self.assertLess(r["score"], base["score"]); self.assertIn("[depth/judge] thin", r["fixes"])

def ff(args): subprocess.run(["ffmpeg", "-v", "error", "-y"] + args, check=True)

class Spelling(unittest.TestCase):
    def syl(self, w): return qc_pre.vi_syllable_ok(w)
    def test_vi_syllables(self):
        for w in ("người", "nghiêng", "khuya", "giữa", "hòa", "hoà", "cát", "ước", "quyển"): self.assertTrue(self.syl(w), w)
        for w in ("càt", "nghe̛", "sốố", "ngưòói", "tràp", "xyz"): self.assertFalse(self.syl(w), w)
    def test_stray_and_bad_syllable_are_critical(self):
        c, s = qc_pre.spelling_issues("Cuốn sổ'nháp trở'nên chật", "vi", set()); self.assertEqual(len([x for x in c if x[0] == "stray glyph"]), 2)
        c, s = qc_pre.spelling_issues("Mô hìnhh đọc tòan bộ", "vi", set()); self.assertTrue(any(x[1] == "hìnhh" for x in c))
        c, s = qc_pre.spelling_issues("Gửi token qua API", "vi", {"token"}); self.assertEqual(c, []); self.assertEqual(s, [])
        c, s = qc_pre.spelling_issues("it's the user's turn, l'IA", "en", None); self.assertEqual(c, [])
    def write(self, mut):
        S = json.load(open(GOOD, encoding="utf-8")); mut(S); p = os.path.join(tempfile.mkdtemp(), "t.vi.json"); json.dump(S, open(p, "w", encoding="utf-8"), ensure_ascii=False); return qc_pre.evaluate(p)
    def test_script_typo_is_critical(self):
        def m(S): S["chapters"][1]["scenes"][0]["text"] = "Mô hình khôngg có trạng thái."
        r = self.write(m); self.assertTrue(any(c.startswith("spelling") for c in r["critical"]))
    def test_chart_rules(self):
        def m(S): S["chapters"][1]["scenes"].append({"v": "chart", "say": "So sánh.", "bars": [{"label": "A", "value": 5}, {"label": "B", "value": 9}], "y_min": 4})
        r = self.write(m); self.assertTrue(any("chart values without a source" in c for c in r["critical"])); self.assertTrue(any("axis does not start at 0" in c for c in r["critical"]))
    def test_brand_names_official_spelling(self):
        self.assertEqual(qc_pre.brand_name_errors("Chat GPT, gpt-4o, Claude sonnet 4, Github"), [("Chat GPT", "ChatGPT"), ("gpt-4o", "GPT-4o"), ("Claude sonnet 4", "Claude Sonnet 4"), ("Github", "GitHub")])
        self.assertEqual(qc_pre.brand_name_errors("ChatGPT, GPT-4o mini, CLAUDE SONNET 4, Gemini 2.5 Pro, the notion of a mistral wind"), [])
    def test_unregistered_logo_files_are_critical(self):   # real logos allowed (owner 2026-12-03) only from the registry, with a source
        d = tempfile.mkdtemp(); L = os.path.join(d, "logos"); os.makedirs(L)
        for f in ("openai.svg", "github.svg", "arrow.svg"): open(os.path.join(L, f), "w").write("<svg/>")
        json.dump({"brands": {"openai": {"file": "openai.svg", "source": "Simple Icons (CC0)"}, "github": {"file": "github.svg"}}}, open(os.path.join(L, "registry.json"), "w"))
        old = (qc_pre.LOGO_SCAN, qc_pre.LOGO_DIR, qc_pre.REPO); qc_pre.LOGO_SCAN, qc_pre.LOGO_DIR, qc_pre.REPO = [d], L, d
        try:
            self.assertEqual(sorted(os.path.basename(x) for x in qc_pre.logo_files()), ["github.svg", "openai.svg"])
            self.assertEqual([os.path.basename(x) for x in qc_pre.unregistered_logos()], ["github.svg"])   # listed, but no source
        finally: qc_pre.LOGO_SCAN, qc_pre.LOGO_DIR, qc_pre.REPO = old
    def test_ui_panels_and_logo_ids(self):
        sc = {"v": "x", "visual": {"kind": "terminal", "lines": [{"cmd": "jq .usage phan-hoi.json"}, {"out": "sửa lôi"}]}}
        self.assertEqual(qc_pre.visible_text(sc), ""); self.assertIn("jq .usage", qc_pre.ui_text(sc))
        self.assertEqual(qc_pre.visible_text({"visual": {"kind": "logos", "items": ["chatgpt", "claude"]}}), "")
        self.assertIn("Bàn", qc_pre.visible_text({"visual": {"label": "Bàn"}}))
        self.assertTrue(qc_pre.ui_code(sc)); self.assertTrue(qc_pre.ui_code({"v": "claudecode", "cc": {"prompt": "sửa test"}}))
        self.assertFalse(qc_pre.ui_code({"visual": {"kind": "logos", "items": ["claude"]}})); self.assertFalse(qc_pre.ui_code({"visual": {"lines": [{"cmd": "x"}]}}))
        lt = {"v": "terminal", "title": "THỬ NGAY", "term": {"cwd": "~/a", "lines": [{"cmd": "ls src tests"}, {"out": "cart.py  orders.py  1.240 token"}]}}
        lc = {"v": "claudecode", "title": "VÍ DỤ", "cc": {"prompt": "Tìm lỗii", "events": [{"tool": "Bash", "arg": "pytest -q", "result": "1 failed, 23 passed"}]}, "brands": ["claude"]}
        self.assertEqual(qc_pre.visible_text(lt), "THỬ NGAY"); self.assertEqual(qc_pre.visible_text(lc), "VÍ DỤ")
        self.assertTrue(qc_pre.ui_code(lt) and qc_pre.ui_code(lc)); self.assertNotIn("pytest", qc_pre.ui_text(lc))   # cc.events / term.lines are verbatim output: not spell-checked
        self.assertNotIn("cart.py", qc_pre.ui_text(lt)); self.assertEqual(qc_pre.spelling_issues(qc_pre.ui_text({"term": {"lines": [{"out": "f'abc' lỗii"}]}}), "vi", set())[0], [])
        self.assertTrue(qc_pre.spelling_issues(qc_pre.ui_text(lc), "vi", qc_pre.vi_allow())[0])   # misspelled Vietnamese inside a panel stays critical
        self.assertEqual(qc_pre.spelling_issues("Bước đầu: ls src tests", "vi", qc_pre.vi_allow())[0], [])
        self.assertEqual([qc_pre.tkey(x) for x in ({"v": "stat"}, {"visual": {"kind": "logos"}}, {"visual": {"value": "1", "label": "x"}}, {})], ["stat", "logos", "label+value", None])


class Post(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.td = tempfile.mkdtemp(); d = cls.td
        # clean: 1920x1080, tone at about -16 LUFS, with a series-yellow HUD label and full progress bar at the end
        vf = "drawbox=x=90:y=30:w=300:h=30:color=0xFFD23C:t=fill,drawbox=x=0:y=1074:w=iw:h=6:color=0x00D0FF:t=fill"
        base = ["-f", "lavfi", "-i", "color=c=0x0a0e1a:s=1920x1080:r=24:d=8", "-f", "lavfi", "-i", "sine=f=220:d=8"]
        ff(base + ["-vf", vf, "-af", "volume=0.3", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-c:a", "aac", os.path.join(d, "ok.mp4")])
        ff(base + ["-vf", vf + ",drawbox=x=6:y=300:w=30:h=200:color=white:t=fill", "-af", "volume=0.3", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-c:a", "aac", os.path.join(d, "gutter.mp4")])
        ff(base + ["-vf", vf, "-af", "volume=0.001", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-c:a", "aac", os.path.join(d, "quiet.mp4")])
    def ev(self, n, **kw): return qc_post.evaluate(os.path.join(self.td, n), do_asr=False, frames=8, **kw)
    def test_clean_layout_and_tech(self):
        r = self.ev("ok.mp4"); self.assertEqual(r["criteria"]["layout"]["score"], qc_post.WEIGHTS["layout"]); self.assertEqual(r["criteria"]["technical"]["checks"][0]["fraction"], 1)
        self.assertTrue(r["incomplete"]); self.assertEqual(r["status"], "qc_failed")   # ASR/thumb skipped -> can never pass
    def test_gutter_text_detected(self):
        r = self.ev("gutter.mp4"); self.assertLess(r["criteria"]["layout"]["score"], qc_post.WEIGHTS["layout"] - 0.5); self.assertTrue(any("layout" in c for c in r["critical"]))
    def test_quiet_audio_loudness_critical(self):
        r = self.ev("quiet.mp4"); self.assertTrue(any("loudness" in c for c in r["critical"])); self.assertEqual(r["criteria"]["loudness"]["checks"][0]["fraction"], 0)
    def test_abrupt_ending_is_critical(self):
        p = os.path.join(self.td, "e.srt")
        for end, bad in (("00:00:07,500", True), ("00:00:02,000", False)):
            open(p, "w").write("1\n00:00:00,000 --> %s\nlast words\n" % end)
            self.assertEqual(any("abrupt ending" in c for c in self.ev("ok.mp4", srt=p)["critical"]), bad)
    def test_silence_gap(self):
        self.assertEqual(len(qc_post.silences(os.path.join(self.td, "quiet.mp4"), 8)), 1)
    def test_cer_math(self):
        self.assertEqual(qc_post.edit_distance("kitten", "sitting"), 3)
        cues = [(0.0, 1.0, "hello world"), (2.0, 3.0, "second cue here")]; words = [("hello", 0.1, 0.3), ("world", 0.4, 0.8), ("second", 2.6, 2.9), ("cue", 3.0, 3.1), ("here", 3.2, 3.4)]
        dr, cov = qc_post.sync_drift(cues, words); self.assertAlmostEqual(dr[0], 0.1); self.assertAlmostEqual(dr[1], 0.6); self.assertEqual(cov, 1)
    def test_empty_card_is_sparse_and_full_card_is_not(self):
        from PIL import Image, ImageDraw
        def card(lines):
            im = Image.new("RGB", (1920, 1080), (10, 14, 26)); d = ImageDraw.Draw(im); d.rounded_rectangle((100, 150, 1820, 860), 20, outline=(0, 200, 255), width=4)
            for i in range(lines): d.rectangle((300, 200 + i * 80, 900, 250 + i * 80), fill=(240, 240, 240))
            return im
        e = qc_post.frame_visual(card(1)); f = qc_post.frame_visual(card(8))
        self.assertLess(e["fill"], 0.36); self.assertGreaterEqual(f["fill"], 0.36); self.assertLess(e["tb"], 0.35)
    def test_hud_counter_stripped(self):
        for raw in ("3i6 bên trong mô hình", "2l6 token đơn vị đo", "3/6 bên trong mô hình", "3 / 6 bên trong mô hình", "3|6 x", "3I6 x", "316 x"):
            self.assertFalse(qc_post._hud(raw)[:1].isdigit(), raw)
        self.assertEqual(qc_post._hud("3i6 bên trong mô hình"), "bên trong mô hình")
        self.assertEqual(qc_post._hud("lớp 2 bên trong"), "lớp 2 bên trong")
    def test_pacing_static_is_critical(self):
        r = self.ev("ok.mp4"); self.assertTrue(any("pacing" in c for c in r["critical"])); self.assertGreater(r["measurements"]["max_static_s"], 5)
    def test_pacing_beats_and_jerky_cuts(self):
        d = self.td; p = os.path.join(d, "beats.mp4"); q = os.path.join(d, "jerky.mp4")
        # a box that jumps to a new spot every 2.5 s -> beats ~24/min, nothing static > 3.5 s
        ff(["-f", "lavfi", "-i", "color=c=0x0a0e1a:s=1920x1080:r=24:d=10", "-f", "lavfi", "-i", "color=c=white:s=400x300:r=24:d=10", "-filter_complex", "[0][1]overlay=x='300+400*mod(floor(t/2.5),3)':y=300", "-c:v", "libx264", "-pix_fmt", "yuv420p", p])
        P = qc_post.pacing(p, 1920, 1080); self.assertLessEqual(P["static"][0][1], 3.0); self.assertEqual(len(P["beats"]), 3); self.assertFalse(P["cuts"][1:] and min(b - a for a, b in zip(P["cuts"], P["cuts"][1:])) < 1)
        # full-frame colour flips every 0.5 s -> back-to-back hard cuts
        ff(["-f", "lavfi", "-i", "color=c=black:s=1920x1080:r=24:d=4", "-vf", "drawbox=x=0:y=0:w=iw:h=ih:color=white:t=fill:enable='lt(mod(t,1),0.5)'", "-c:v", "libx264", "-pix_fmt", "yuv420p", q])
        P = qc_post.pacing(q, 1920, 1080); c = qc_post.Crit("pacing"); crit = []; fx = []
        qc_post.pace_checks(c, P, crit, lambda k, m: fx.append(m), {}); self.assertGreaterEqual(len(P["cuts"]), 6); self.assertTrue(any("jerky" in m for m in fx))
    def test_card_ocr_matching(self):
        ex, fm = qc_post.script_vocab({"lang": "vi", "chapters": [{"title": "Cuốn sổ nháp", "scenes": [{"v": "quote", "text": "Mọi thứ trở nên chậm", "say": "x."}]}]})
        ok, bad, stray = qc_post.match_ocr("Cuốn sổ'nháp\nMọi thu trở nên chậm ~~ zzq", ex, fm, 1.0)
        self.assertEqual([x[1] for x in stray], ["sổ'nháp"]); self.assertEqual(bad, [(1.0, "thu", "thứ")]); self.assertEqual(ok, 6)   # cuốn nháp mọi trở nên chậm
    def test_card_ocr_keeps_script_apostrophes(self):
        ex, fm = qc_post.script_vocab({"lang": "en", "chapters": [{"title": "Why AI doesn't know your doc", "scenes": [{"v": "quote", "text": "A t test", "say": "x."}]}]})
        self.assertEqual(qc_post.match_ocr("AI doesn\u2019t know doc't", ex, fm, 1.0)[2], [(1.0, "doc't")])
    def test_card_ocr_possessive_is_not_a_stray_join(self):
        # "that's" gives the fragment "s"; a screenshot's "model's" is not a renderer glyph join of two script words (rag.en.v3)
        ex, fm = qc_post.script_vocab({"lang": "en", "scenes": [{"v": "big", "text": "The model knows", "sub": "that's RAG", "say": "x."}]})
        self.assertEqual(qc_post.match_ocr("the model's answer", ex, fm, 1.0)[2], [])
        self.assertEqual(qc_post.match_ocr("model'knows", ex, fm, 1.0)[2], [(1.0, "model'knows")])
    def test_lin(self): self.assertEqual(qc_post.lin(0.1, 0.1, 0.25), 1); self.assertEqual(qc_post.lin(0.4, 0.1, 0.25), 0)


class SoundMix(unittest.TestCase):
    """Audio-mix checks (render --sound): synthetic 'speech' (amplitude-modulated noise) -> mixer -> qc_post.mix_checks. Needs numpy; skipped otherwise."""
    @classmethod
    def setUpClass(cls):
        try: import numpy as np
        except Exception: raise unittest.SkipTest("numpy missing")
        sys.path.insert(0, os.path.join(ROOT, "render", "sound")); import mix, synth
        cls.td = tempfile.mkdtemp(); sr = synth.SR; rng = np.random.default_rng(3); t = np.arange(int(24 * sr)) / sr
        env = (np.sin(2 * np.pi * 3.1 * t) > -0.3) * ((t % 6.0) < 5.2); v = synth.lowpass(rng.standard_normal(len(t)), 3000) * env * 0.12   # 0.8-s pause before every 6-s "scene"
        wav = os.path.join(cls.td, "v.wav"); synth.to_wav(wav, v); cls.mp4 = os.path.join(cls.td, "t.en.mp4")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", "color=c=black:s=320x180:r=2:d=24", "-i", wav, "-c:v", "libx264", "-pix_fmt", "yuv420p", "-c:a", "aac", "-shortest", cls.mp4], check=True)
        items = [{"v": "title"}, {"v": "chapter"}, {"v": "stat"}, {"v": "chapter"}]
        cls.rep = mix.apply_to_video(cls.mp4, mix.events_from_scenes(items, [0, 6, 12, 18]), "en")
        cls.dur = float(qc_post.probe(cls.mp4)["format"]["duration"])
    def test_mix_passes(self):
        chk, crit, fixes, why, meas = qc_post.mix_checks(self.mp4, self.dur)
        self.assertIsNone(why); self.assertEqual(crit, [], crit); self.assertTrue(all(f >= 0.99 for _n, f, _t in chk), chk)
        self.assertLessEqual(self.rep["final"]["tp"], -1.5); self.assertAlmostEqual(self.rep["final"]["lufs"], -16.0, delta=0.7)
        self.assertEqual(self.rep["sfx_count"], 2); self.assertLessEqual(self.rep["harshness_db"], -15); self.assertLessEqual(meas["harshness_mp4_db"], -15)
    def test_voice_only_has_no_mix_checks(self):
        self.assertIsNone(qc_post.mix_checks(os.path.join(self.td, "none.mp4"), 10))
    def test_tampered_sidecar_fails(self):
        sc = os.path.splitext(self.mp4)[0] + ".sound.json"; good = json.load(open(sc)); bad = dict(good, duck_depth_db=-1.0, min_margin_db=3.0, voice_to_bed_ratio_db=6.0, harshness_db=-4.0)
        json.dump(bad, open(sc, "w"))
        try:
            chk, crit, *_ = qc_post.mix_checks(self.mp4, self.dur)
            self.assertTrue(any("not ducked" in c for c in crit)); self.assertTrue(any("overlaps speech" in c for c in crit)); self.assertTrue(any("ratio" in c for c in crit)); self.assertTrue(any("harsh" in c for c in crit))
        finally: json.dump(good, open(sc, "w"))


class MixMeasure(unittest.TestCase):
    def test_stereo_decode_is_not_hot(self):   # -ac 1 read a -2.9 dBFS stereo mix as a 1.009 sample peak
        try: import numpy  # noqa: F401
        except ImportError: self.skipTest("numpy not installed")
        d = tempfile.mkdtemp(); f = os.path.join(d, "s.wav")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", "sine=f=440:d=1", "-af", "volume=4,pan=stereo|c0=c0|c1=c0", f], check=True)
        pk = float(max(abs(v) for v in qc_post.decode_mono(f, 22050)))
        self.assertAlmostEqual(pk, 0.5, delta=0.03)
    def test_two_frame_transition_is_one_cut(self):
        c = []
        for t in (10.0, 35.5, 35.625, 36.25): qc_post.add_cut(c, t, 8)
        self.assertEqual(c, [10.0, 35.5, 36.25])   # 35.625 = same transition; 36.25 is a separate cut 0.75 s later (still jerky)
    def test_harshness_gates_on_stems(self):
        self.assertEqual(qc_post.harsh_worst(-18.7, -4.9), -18.7); self.assertEqual(qc_post.harsh_worst(None, -12.0), -12.0); self.assertEqual(qc_post.harsh_worst(None, None), -99.0)

if __name__ == "__main__":
    unittest.main(verbosity=1)

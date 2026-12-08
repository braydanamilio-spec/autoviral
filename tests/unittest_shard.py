#!/usr/bin/env python3
"""Run one index shard of a unittest module: unittest_shard.py <module> <i> <n> (e.g. tests.check_qc 0 3).
All test ids of the module are sorted; shard i runs every test whose position % n == i, so the n shards together run every test
exactly once (a test added later lands in some shard automatically; nothing can fall between legs). A shard with no test fails."""
import os, sys, unittest
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))   # repo root, so tests.<module> imports like `python3 -m unittest`
mod, i, n = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
def flat(s):
    for t in s:
        yield from (flat(t) if isinstance(t, unittest.TestSuite) else [t])
tests = sorted(flat(unittest.defaultTestLoader.loadTestsFromName(mod)), key=lambda t: t.id())
mine = [t for k, t in enumerate(tests) if k % n == i]
print("%s shard %d/%d: %d of %d tests" % (mod, i, n, len(mine), len(tests)))
if not mine or any(type(t).__name__ == "_FailedTest" for t in tests): sys.exit("no tests in this shard, or the module failed to import")
r = unittest.TextTestRunner(verbosity=1).run(unittest.TestSuite(mine))
sys.exit(0 if r.wasSuccessful() else 1)

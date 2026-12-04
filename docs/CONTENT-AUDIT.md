# CONTENT AUDIT — 2026-12-04 (fix or drop: owner decides; nothing proposed for removal yet)

Coverage: automated checks on all articles; expert review on only 3 (`tiktoken` articles). The other articles have **not** been reviewed for correctness.

## Found by checks
| Problem | Articles | Proposal |
|---|---|---|
| No `sources:` front matter | 12 oldest guides in vi and 12 in en (the table in CONTENT-PLAN section 1) | fix in the upgrade order of CONTENT-PLAN |
| Code never executed on CI | every article without `code_test: run` (all but 8) | add per upgrade |

## Left open from the expert review (3 sample articles, scored 11/14 before fixes; not re-scored)
- Pricing statements in the token guides have no direct pricing-page links; claims about BPE, space attachment, training-data language mix and apps resending history lack a source.
- The EN cost section has no worked price (the VI one does).
- FAQ and "key points" partly repeat the body; the VI token guide overlaps the Vietnamese-cost draft (link them once the draft is live).

## Fixed
- 2026-12-04: RAG hands-on tutorial (ar, de, en, ja, vi): code blocks now join into one script, executed on CI (`code_test: run`, `code_data:` = the file saved from the first ```text block).

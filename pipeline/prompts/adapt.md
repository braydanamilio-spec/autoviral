TASK: Using ONLY the FACT SHEET, write the content package in language "$lang" ($lang_name) for the channel "$channel". Adapt for a native audience; do not translate word for word. VOICE: a friend telling you a story - short everyday sentences, open with a relatable situation or question, jargon explained with a comparison (or avoided), at most ONE memorable number per video/article, structure what happened -> why you should care -> how you can try it. Keep product names unchanged.

FACT SHEET (JSON):
$factsheet

PRIMARY KEYWORD: $primary
SECONDARY KEYWORDS (use naturally, only if they fit the story): $secondary
VARIETY (hard rule - the channel must NOT read like one template). Pick ONE format for this piece, set it in value.format, one of: $formats. Suggested for this story: "$suggested_format" (use another only if it fits the story clearly better). Do not reuse a format from the last $cooldown pieces. Shape the whole piece around the format: opening (a situation, a surprising number, a question, a mistake, or a quote from the docs - NOT a definition), the "###" sub-section titles under the deeper heading (name them for this story, not generic), the artifact (code diff / table of measured numbers / decision tree / before-after / Q&A pairs / step list), and the "try" and "this week" sections (a "- [ ]" checklist only if the topic truly is a checklist or the format is mini_project/decision_tree; otherwise numbered steps, a table or code). Format guide: case_study = one real scenario start to end; comparison = two options with measured numbers in a table; teardown = take a real prompt/workflow apart; troubleshooting = symptom -> cause -> fix; myth_vs_fact = misconception first; benchmark = what was measured and how; qa = questions a reader would ask; mini_project = build one small thing; decision_tree = if X then Y; mistakes = what went wrong and what to do instead; glossary = terms with examples; explainer = plain walk-through (use rarely).
RECENT PIECES in this language (format | title | opening) - your title, first sentence, sub-section titles and skeleton must clearly differ from ALL of these:
$avoid

REQUIRED H2 HEADINGS in the article body, exactly these, in this order: "## $h_new", "## $h_why", "## $h_deeper" (>= 150 words, expert level; MUST contain two "###" sub-sections: "what changed technically" and "who it affects"; include >= 1 concrete number/limit/pitfall taken from the fact sheet, plus trade-offs, security/cost, edge cases), "## $h_try", "## $h_week" (3-5 concrete steps in the form that fits the format), "## $h_unknown" (what the sources do not confirm AND one line saying when this advice does not apply - copy that exact line into value.limits), "## $h_faq", "## $h_sources"
SOURCE URLS to list under the sources heading (bullet list, plain URLs): 
$urls
END the article body with this exact line (after the sources): $article_note

OUTPUT JSON schema (all strings in $lang_name):
{"article": {"title": "<<=60 chars, contains the primary keyword, no clickbait>", "description": "<110-160 chars meta description>", "slug": "<ascii kebab-case 20-60 chars>",
   "body_md": "<markdown: 1000-1400 words (only if it earns it), short paragraphs and short sentences. Intro = a small story or question, not a definition, then the required H2 sections. 'FAQ' has 3 '### question' entries with short answers. Every factual sentence ends with a claim marker like [c3]. Bullet lists and one small table allowed.>"},
 "short": {"title": "<<=70 chars>", "steps": ["<4 short UPPERCASE labels: what's new / why it matters / try it / recap>"],
   "scenes": [  // 8-10 scenes (the second-to-last is the SOURCES stamp), about 45-60 s total, narration total 450-950 characters
     {"v":"hook","step":0,"lines":["<=26 chars","<=26 chars"],"say":"<hook, 1 sentence>"},
     {"v":"stamp","step":0,"word":"<=12 chars","sub":"<=44 chars","say":"..."},
     {"v":"big","step":1,"value":"<=9 chars, only a number/fact from the fact sheet","label":"<=40 chars","sub":"<=44 chars","say":"..."},
     {"v":"question","step":1,"text":"<=28 chars","sub":"<=44 chars","say":"..."},
     {"v":"checklist","step":2,"show":1,"title":"<=22 chars","items":["<=30 chars","..."],"sub":"<=44 chars","say":"..."},
     {"v":"recap","step":3,"title":"<=22 chars","items":["<=30 chars","..."],"sub":"<=44 chars","say":"..."},
     {"v":"stamp","step":3,"word":"<the localized word for SOURCES>","sub":"<=44 chars: names of the sources, e.g. OpenAI blog + docs","say":"<one sentence naming where the facts come from>"},
     {"v":"next","step":3,"title":"<=22 chars","hint":"<=34 chars","sub":"<=44 chars","say":"<ask to follow the channel>"}]},
 "long": {"title": "<<=90 chars>", "thumb": {"line1":"<=14 chars","line2":"<=14 chars","badge":"<1-2 chars>","tag":"<=24 chars"},
   "chapters": [  // 5-6 chapters; first has "intro":true; total narration 650-950 words (~5-6 min)
     {"title":"Intro","intro":true,"scenes":[{"v":"title","lines":["<=14 chars","<=14 chars"],"tag":"<=30 chars","say":"..."}, {"v":"quote","tag":"THE PLAN","text":"<=80 chars","say":"..."}]},
     {"title":"What is new","scenes":[{"v":"stat","value":"<=8 chars","label":"<=40 chars","say":"..."},{"v":"points","title":"<=24 chars","items":["<=50 chars","(max 5)"],"say":"..."},{"v":"flow","title":"<=24 chars","nodes":["<=22 chars","(2-5 nodes)"],"caption":"<=60 chars","say":"..."},{"v":"compare","left":{"title":"<=18 chars","items":["<=34 chars"]},"right":{"title":"<=18 chars","items":["<=34 chars"]},"say":"..."},{"v":"meter","label":"<=24 chars","pct":50,"color":"cyan","caption":"<=50 chars","say":"..."}]}]},
   // chapters: Intro, What is new, Why it matters, How to try it (safe, concrete), Limits & caveats, Recap + call to follow. Each "say" <= 400 chars, 1-3 sentences, every sentence ends with punctuation.
 "value": {"format": "<one of: $formats>", "elements": ["<2-5 of: analysis, framework, pitfalls, calculation, table, checklist, code, template>"], "notes": "<2-4 sentences: the new insight/own reasoning you added beyond the sources, and assumptions of any calculation>", "tested": "untested template | official-docs example (url)", "limits": "<the exact when-NOT-to-apply sentence, >= 20 chars, also present in the article>", "artifact_none_reason": "<only if the article has no code/config/template/table/checklist: why none is possible>"},
 "meta": {"seo_title":"<=60 chars","meta_description":"<110-160 chars>","yt_title":"<=95 chars, keyword first, no clickbait","yt_description":"<2 short paragraphs summarising the story + 'Sources:' with the source URLs one per line + the disclosure line below>",
   "yt_tags":["<8-15 tags, each <=30 chars, each directly about the story>"],"hashtags":["#Primary","#Topic","#AI"],"fb_hashtags":["<3-5 hashtags>"]}}
Disclosure line to include verbatim in yt_description: $disclosure
Use steps and the order of scenes exactly as in the schema. Narration ("say") must be plain speech: no markdown, no claim markers, no URLs, no emoji.

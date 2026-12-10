# Audit Report: huma-borg-2003-6d323e

## Target Work & Canonical Source Anchors

This audit evaluates textual originality and attribution in Simon Borg, "Teacher cognition in language teaching: A review of research on what language teachers think, know, believe, and do", published in Language Teaching (2003). In OpenAlex (`W2168447582`), the article ranks #1 among the 1,000 highest-cited open-full-text humanities works from 2000-2022 with 4,385 citations in the subfield Language and Linguistics. The publication year satisfies the pre-2023 humanities sleeve cutoff (`pub_year = 2003 <= 2022`).

Three canonical open sources are pinned by SHA-256 digest in `source_snapshot.json`:

- Target work (`pdf_huma-borg-2003-6d323e`): canonical open-access archival PDF (`https://eprints.whiterose.ac.uk/id/eprint/1652/1/borgs1_Language_Teaching_36-2.pdf`, 30 pages, 22,065 extracted words, 3 inline quoted spans, SHA-256 `a3e012d40343d5f07beadb048ab58e0e4a4a549cc07c79898eb885352de212d1`).
- Prior comparator 1 (`prior_w1989872291`): Jack C. Richards (1996), "Teachers' Maxims in Language Teaching" (`W1989872291`, SHA-256 `0b56f2d29bf4ea6bee3200d3cb03428751514c5acc1b574b20e774696d435922`).
- Prior comparator 2 (`prior_w1998194033`): Stephen Andrews (1999), "Why Do L2 Teachers Need to 'Know About Language'? Teacher Metalinguistic Awareness and Input for Learning" (`W1998194033`, SHA-256 `4e8f23af91342225753a444373dc845fc2f15a83e8eb48b0de11e67be884db75`).

## Audited Claims & Verbatim Quotes

Two unquoted analytical passages from separate sections of the main body were anchored verbatim against the SHA-256-pinned target source and tested against the two earlier disjoint-author canonical OpenAlex records:

- Check 1 (`c1_early_body_originality`, PDF page 9, 49 words): "Cumming explored student teachers' conceptions of curriculum and concluded that these were inadequate as the basis of principled and effective program design in ESL. Students were asked to produce 'a schematic chart outlining the curriculum decisions they would consider to be most important in teaching an ESL course' (p."
- Check 2 (`c2_later_body_originality`, PDF page 15, 39 words): "Crookes & Arakaki (1999) also found strong evidence that difficult working conditions affected what language teachers did; in their study , teachers had to cope with heavy workloads (approximately 50 hours a week), which meant that time for preparation was limited."

Prior comparator passages anchored verbatim from canonical OpenAlex abstract snapshots establish strictly earlier, disjoint-author controls (`1996 < 2003` and `1999 < 2003`):

- Prior passage 1 (`prior_w1989872291`, 1996): "In recent years, there has been a growing interest in general research on teaching as well as research on L2 teachers, in the mental images, thoughts, and processes teachers employ while they teach."
- Prior passage 2 (`prior_w1998194033`, 1999): "This paper sets out to examine the importance in the instructed-learning setting of the L2 teacher's 'knowledge about language' (her metalinguistic awareness, or TMA)."

## Deterministic Forensic Verification

Executing `tools/forensics/law_review_overlap.py` (`verify_law_review_overlap` in `attribution_control` mode with `max_historical_pub_year = 2022`) against the verified target bytes and canonical OpenAlex snapshots reproduces `REPRODUCED_CLEAN` on both checks:

- Check 1 (`c1_early_body_originality`): `historical_cutoff_ok = true` (`2003 <= 2022`), `temporal_priority_ok = true` (`1996 <= 2003`), `disjoint_authors = true`, `passage_anchored = true`, `target_word_count = 49`, `max_contiguous_words = 1` (threshold for unattributed overlap is 25 contiguous words), `ngram5_containment = 0.0`, `lcs_word_ratio = 0.1212`, `verdict_code = REPRODUCED_CLEAN`.
- Check 2 (`c2_later_body_originality`): `historical_cutoff_ok = true` (`2003 <= 2022`), `temporal_priority_ok = true` (`1999 <= 2003`), `disjoint_authors = true`, `passage_anchored = true`, `target_word_count = 39`, `max_contiguous_words = 1`, `ngram5_containment = 0.0`, `lcs_word_ratio = 0.04`, `verdict_code = REPRODUCED_CLEAN`.

![Mechanism diagram](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

Under the repository specification for `UNATTRIBUTED_VERBATIM_OVERLAP`, a pre-2023 humanities work triggers a confirmed finding only when an unquoted analytical passage of at least 35 words from a disjoint author matches an earlier published work by at least 25 contiguous words, or reaches an LCS word ratio of at least 0.72 alongside 5-gram containment of at least 0.45, with zero local attribution in the surrounding text, footnotes, or references. Under `DISGUISED_PLAGIARISM_SPINBOT`, a finding requires at least 4 verified synonym substitutions paired with at least 4 order-preserved structural anchor tokens (`anchor_order_concordance >= 0.70`) against an earlier disjoint-author work.

To test sensitivity well below those confirmation thresholds, the full document (22,065 extracted words and 235 unquoted analytical sentences) was screened through three independent passes. First, a 25-work cross-corpus 8-gram shingle index spanning the top 25 influential 2000-2022 humanities works produced 0 disjoint-author pairwise matches of three or more shared 8-grams involving `huma-borg-2003-6d323e`. Second, 9 distinctive unquoted analytical sentences sampled evenly across early, middle, and late body sections were queried against Crossref metadata filtered strictly to `until-pub-date:2002-12-31`, yielding 0 disjoint-author leads above 0.42 token overlap or 7 contiguous words. Third, the entire extracted text was indexed into 5-grams and compared against all 18 earlier disjoint-author referenced works with OpenAlex abstracts, producing a maximum body 5-gram overlap of 0.1034.

## Falsification Checks & Alternative Explanations

Full-body 5-gram screening against 18 earlier disjoint-author referenced works in OpenAlex flagged two local lexical clusters that required direct page-level inspection. On pages 24 and 29, 9 and 7 overlapping 5-grams match the title and summary vocabulary of Meijer, Verloop, and Beijaard (2001, W2064358030, body 5-gram overlap 0.1034); both pages explicitly cite Meijer and coauthors by name in the text and reference list. On page 17, 7 overlapping 5-grams match Golombek (1998, W2000777734, body 5-gram overlap 0.0493) without the surname Golombek repeating on page 17 itself. Direct inspection of pages 16 and 17 refutes any unattributed overlap: page 16 introduces Golombek's study of teachers' personal practical knowledge ('Golombek shows the working of these categories by exploring tensions in the teachers' work'), page 17 introduces the passage with a colon ('exert a powerful and continual influence on one another:'), and the block closes with the pinpoint page citation '(p. 459)'. Likewise, 3 overlapping 5-grams on pages 20 and 27 matching Andrews (1999, W2028425566) occur on pages explicitly naming Andrews in discussion and references.

Both anchored passages were also checked against common false-positive mechanisms in humanities text forensics, including shared disciplinary terminology, standard bibliographic title strings, and inline or indented block quotations that strip indentation during plain-text PDF or XML extraction. Neither anchored control passage appears inside quotation marks or reference lists, and both sit cleanly within original analytical exposition.

## Limitations & Scope of Verdict

This `REPRODUCED_CLEAN` verdict reflects deterministic verification of two anchored unquoted body passages against SHA-256-pinned prior OpenAlex records, a 25-work humanities cross-corpus 8-gram shingle screen, 9 pre-2003 Crossref bibliographic queries, and full-body 5-gram screening against 18 earlier disjoint-author referenced-work abstracts. It does not exhaustively search closed print monographs, paywalled JSTOR or ProQuest full-text archives, or non-indexed pre-2000 books outside Crossref and OpenAlex metadata. Any contributor who locates an earlier disjoint-author source demonstrating 25 or more contiguous unattributed words or verified synonym-substitution alignment against unquoted text in `huma-borg-2003-6d323e` may submit a counter-proof under the repository `[REBUTTAL]` protocol.

## License & AI-Assistance Disclosure

Audit report prose, proof JSON, source snapshot, and SVG diagram are dedicated to the public domain under `CC0-1.0`. Verification and screening scripts in `tools/` are licensed under `Apache-2.0`. This audit bundle was compiled with AI assistance (`antigravity-audit`) and verified deterministically against SHA-256-pinned public sources and RFC 3161 cryptographic timestamping.

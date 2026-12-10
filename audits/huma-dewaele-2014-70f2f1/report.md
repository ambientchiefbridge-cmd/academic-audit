# Audit Report: huma-dewaele-2014-70f2f1

## Target Work & Canonical Source Anchors

This audit evaluates textual originality and attribution in Jean‐Marc Dewaele and Peter D. MacIntyre, "The two faces of Janus? Anxiety and enjoyment in the foreign language classroom", published in Studies in Second Language Learning and Teaching (2014). In OpenAlex (`W2018765701`), the article ranks #4 among the 1,000 highest-cited open-full-text humanities works from 2000-2022 with 2,708 citations in the subfield Language and Linguistics. The publication year satisfies the pre-2023 humanities sleeve cutoff (`pub_year = 2014 <= 2022`).

Three canonical open sources are pinned by SHA-256 digest in `source_snapshot.json`:

- Target work (`pdf_huma-dewaele-2014-70f2f1`): canonical open-access archival PDF (`https://eprints.bbk.ac.uk/id/eprint/10592/1/Dewaele%26MacIntyre2014.pdf`, 38 pages, 16,229 extracted words, 26 inline quoted spans, SHA-256 `00a8a1ba39ed7808032cb65fa7e87e592f567caac630febc200583b9f360ba36`).
- Prior comparator 1 (`prior_w2036560970`): Yuh‐show Cheng, Elaine K. Horwitz (1999), "Language Anxiety: Differentiating Writing and Speaking Components" (`W2036560970`, SHA-256 `dc7c0aa094b230fcfd656dbf1c6dc98f578eadc3bb2e47942233ff5552e2a085`).
- Prior comparator 2 (`prior_w1994936072`): Dolly Jesusita Young (1991), "Creating a Low-Anxiety Classroom Environment: What Does Language Anxiety Research Suggest?" (`W1994936072`, SHA-256 `ed0680b5ef1164c8045f01ff433ff6f12113b0188d8fab5cba56b7587a668522`).

## Audited Claims & Verbatim Quotes

Two unquoted analytical passages from separate sections of the main body were anchored verbatim against the SHA-256-pinned target source and tested against the two earlier disjoint-author canonical OpenAlex records:

- Check 1 (`c1_early_body_originality`, PDF page 5, 39 words): "Given the dependence that learners have on speakers of the language (parents, teachers, native speakers, advanced learners and near peers), the presence of other people offers numerous resources that facilitate learning (Gardner, 1985; MacIntyre, Baker, Clément, & Conrod, 2001)."
- Check 2 (`c2_later_body_originality`, PDF page 13, 40 words): "Tukey post hoc tests revealed that the bilinguals reported significantly lower mean FLE scores than all other groups, trilinguals to sextalinguals (p < .0001). Further, the pentalinguals and sextalinguals showed mean enjoyment scores that were significantly higher than trilinguals (p < .05)."

Prior comparator passages anchored verbatim from canonical OpenAlex abstract snapshots establish strictly earlier, disjoint-author controls (`1999 < 2014` and `1991 < 2014`):

- Prior passage 1 (`prior_w2036560970`, 1999): "This study investigated the links between second language classroom anxiety and second language writing anxiety as well as their associations with second language speaking and writing achievement."
- Prior passage 2 (`prior_w1994936072`, 1991): "given to language learners and their perspectives, motivations, beliefs about language learning, learning styles, learning strategies, and language anxieties.1 Regardless of method, we know that learners need to adopt attitudes and strategies that pay off in terms of low anxiety, high motivation, and ultimately in the"

## Deterministic Forensic Verification

Executing `tools/forensics/law_review_overlap.py` (`verify_law_review_overlap` in `attribution_control` mode with `max_historical_pub_year = 2022`) against the verified target bytes and canonical OpenAlex snapshots reproduces `REPRODUCED_CLEAN` on both checks:

- Check 1 (`c1_early_body_originality`): `historical_cutoff_ok = true` (`2014 <= 2022`), `temporal_priority_ok = true` (`1999 <= 2014`), `disjoint_authors = true`, `passage_anchored = true`, `target_word_count = 39`, `max_contiguous_words = 1` (threshold for unattributed overlap is 25 contiguous words), `ngram5_containment = 0.0`, `lcs_word_ratio = 0.1111`, `verdict_code = REPRODUCED_CLEAN`.
- Check 2 (`c2_later_body_originality`): `historical_cutoff_ok = true` (`2014 <= 2022`), `temporal_priority_ok = true` (`1991 <= 2014`), `disjoint_authors = true`, `passage_anchored = true`, `target_word_count = 40`, `max_contiguous_words = 1`, `ngram5_containment = 0.0`, `lcs_word_ratio = 0.1`, `verdict_code = REPRODUCED_CLEAN`.

![Mechanism diagram](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

Under the repository specification for `UNATTRIBUTED_VERBATIM_OVERLAP`, a pre-2023 humanities work triggers a confirmed finding only when an unquoted analytical passage of at least 35 words from a disjoint author matches an earlier published work by at least 25 contiguous words, or reaches an LCS word ratio of at least 0.72 alongside 5-gram containment of at least 0.45, with zero local attribution in the surrounding text, footnotes, or references. Under `DISGUISED_PLAGIARISM_SPINBOT`, a finding requires at least 4 verified synonym substitutions paired with at least 4 order-preserved structural anchor tokens (`anchor_order_concordance >= 0.70`) against an earlier disjoint-author work.

To test sensitivity well below those confirmation thresholds, the full document (16,229 extracted words and 104 unquoted analytical sentences) was screened through three independent passes. First, a 25-work cross-corpus 8-gram shingle index spanning the top 25 influential 2000-2022 humanities works produced 0 disjoint-author pairwise matches of three or more shared 8-grams involving `huma-dewaele-2014-70f2f1`. Second, 9 distinctive unquoted analytical sentences sampled evenly across early, middle, and late body sections were queried against Crossref metadata filtered strictly to `until-pub-date:2013-12-31`, yielding 0 disjoint-author leads above 0.42 token overlap or 7 contiguous words. Third, the entire extracted text was indexed into 5-grams and compared against all 20 earlier disjoint-author referenced works with OpenAlex abstracts, producing a maximum body 5-gram overlap of 0.1698.

## Falsification Checks & Alternative Explanations

Full-body 5-gram screening against 20 earlier disjoint-author referenced works in OpenAlex flagged three local lexical clusters that required direct page-level inspection. On page 5, 16 overlapping 5-grams match Barbara L. Fredrickson (2001, W2007445014, body 5-gram overlap 0.1698) and 11 match Fredrickson (2004, W1991626747, body 5-gram overlap 0.0545) around the phrase 'broaden people's momentary thought-action repertoires and build their enduring personal resources, ranging from physical and intellectual resources to social and psychological resources'. Direct inspection of page 5 refutes any unattributed overlap: the surrounding paragraph explicitly introduces Barbara Fredrickson ('Leading the theoretical development in the area of positive emotion is Barbara Fredrickson', citing Fredrickson, 2001, 2003, 2006), frames the excerpt with an editorial bracket '[The broaden and build] theory states that...', and closes the indented block with the pinpoint citation '(Fredrickson, 2003, p. 219)'. On page 33 and page 35, overlapping 5-grams with Fredrickson (2001) and Rosenkrantz (2008, W584279097) occur solely inside the formal References list citing their titles.

Both anchored passages were also checked against common false-positive mechanisms in humanities text forensics, including shared disciplinary terminology, standard bibliographic title strings, and inline or indented block quotations that strip indentation during plain-text PDF or XML extraction. Neither anchored control passage appears inside quotation marks or reference lists, and both sit cleanly within original analytical exposition.

## Limitations & Scope of Verdict

This `REPRODUCED_CLEAN` verdict reflects deterministic verification of two anchored unquoted body passages against SHA-256-pinned prior OpenAlex records, a 25-work humanities cross-corpus 8-gram shingle screen, 9 pre-2014 Crossref bibliographic queries, and full-body 5-gram screening against 20 earlier disjoint-author referenced-work abstracts. It does not exhaustively search closed print monographs, paywalled JSTOR or ProQuest full-text archives, or non-indexed pre-2000 books outside Crossref and OpenAlex metadata. Any contributor who locates an earlier disjoint-author source demonstrating 25 or more contiguous unattributed words or verified synonym-substitution alignment against unquoted text in `huma-dewaele-2014-70f2f1` may submit a counter-proof under the repository `[REBUTTAL]` protocol.

## License & AI-Assistance Disclosure

Audit report prose, proof JSON, source snapshot, and SVG diagram are dedicated to the public domain under `CC0-1.0`. Verification and screening scripts in `tools/` are licensed under `Apache-2.0`. This audit bundle was compiled with AI assistance (`antigravity-audit`) and verified deterministically against SHA-256-pinned public sources and RFC 3161 cryptographic timestamping.

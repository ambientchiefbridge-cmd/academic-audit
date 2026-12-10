# Audit Report: huma-pmc3279742

## Target Work & Canonical Source Anchors

This audit evaluates textual originality and attribution in Jean-Baptiste Michel, Yuan Kui Shen, Aviva Presser Aiden et al., "Quantitative Analysis of Culture Using Millions of Digitized Books", published in Science (2010). In OpenAlex (`W2019096529`), the article ranks #2 among the 1,000 highest-cited open-full-text humanities works from 2000-2022 with 3,849 citations in the subfield Literature and Literary Theory. The publication year satisfies the pre-2023 humanities sleeve cutoff (`pub_year = 2010 <= 2022`).

Three canonical open sources are pinned by SHA-256 digest in `source_snapshot.json`:

- Target work (`pmc_pmc3279742`): canonical PubMed Central JATS XML (`PMC3279742`, 3,654 extracted body words, 1 inline quoted spans, SHA-256 `90ddf12c8bb67d594a2a411dc47f30fb1588d3530aa90c0f0f62ef563e48763a`).
- Prior comparator 1 (`prior_w1597333134`): Partha Niyogi (2006), "The Computational Nature of Language Learning and Evolution" (`W1597333134`, SHA-256 `302e39b8c676d215c72268b38a7fd5482de08853986641ee96aee383f4f82fd8`).
- Prior comparator 2 (`prior_w216756370`): Maurice Halbwachs, Lewis A. Coser (1992), "On Collective Memory" (`W216756370`, SHA-256 `52d625218b33c3734d3da31d24ca6baef8b58ce6944f96a87eabebfeaaa1a1db`).

## Audited Claims & Verbatim Quotes

Two unquoted analytical passages from separate sections of the main body were anchored verbatim against the SHA-256-pinned target source and tested against the two earlier disjoint-author canonical OpenAlex records:

- Check 1 (`c1_early_body_originality`, JATS XML `//body`, 42 words): "This gap between dictionaries and the lexicon results from a balance that every dictionary must strike: it must be comprehensive enough to be a useful reference, but concise enough to be printed, shipped, and used. As such, many infrequent words are omitted."
- Check 2 (`c2_later_body_originality`, JATS XML `//body`, 50 words): "Verbs have been defecting from this coalition for centuries (wend/went, pen/pent, gird/girt, geld/gelt, and gild/gilt all blend/blent into the dominant –ed rule). Culturomic analysis reveals that the collapse of this alliance has been the most significant driver of regularization in the past 200 years."

Prior comparator passages anchored verbatim from canonical OpenAlex abstract snapshots establish strictly earlier, disjoint-author controls (`2006 < 2010` and `1992 < 2010`):

- Prior passage 1 (`prior_w1597333134`, 2006): "The introduction of a mathematical and computational framework within which to analyze the interplay between language learning and language evolution."
- Prior passage 2 (`prior_w216756370`, 1992): "Maurice Halbwachs (1877-1945) addressed this question for the first time in his work on collective memory, which established him as a major figure in the history of sociology."

## Deterministic Forensic Verification

Executing `tools/forensics/law_review_overlap.py` (`verify_law_review_overlap` in `attribution_control` mode with `max_historical_pub_year = 2022`) against the verified target bytes and canonical OpenAlex snapshots reproduces `REPRODUCED_CLEAN` on both checks:

- Check 1 (`c1_early_body_originality`): `historical_cutoff_ok = true` (`2010 <= 2022`), `temporal_priority_ok = true` (`2006 <= 2010`), `disjoint_authors = true`, `passage_anchored = true`, `target_word_count = 42`, `max_contiguous_words = 1` (threshold for unattributed overlap is 25 contiguous words), `ngram5_containment = 0.0`, `lcs_word_ratio = 0.2`, `verdict_code = REPRODUCED_CLEAN`.
- Check 2 (`c2_later_body_originality`): `historical_cutoff_ok = true` (`2010 <= 2022`), `temporal_priority_ok = true` (`1992 <= 2010`), `disjoint_authors = true`, `passage_anchored = true`, `target_word_count = 50`, `max_contiguous_words = 2`, `ngram5_containment = 0.0`, `lcs_word_ratio = 0.1724`, `verdict_code = REPRODUCED_CLEAN`.

![Mechanism diagram](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

Under the repository specification for `UNATTRIBUTED_VERBATIM_OVERLAP`, a pre-2023 humanities work triggers a confirmed finding only when an unquoted analytical passage of at least 35 words from a disjoint author matches an earlier published work by at least 25 contiguous words, or reaches an LCS word ratio of at least 0.72 alongside 5-gram containment of at least 0.45, with zero local attribution in the surrounding text, footnotes, or references. Under `DISGUISED_PLAGIARISM_SPINBOT`, a finding requires at least 4 verified synonym substitutions paired with at least 4 order-preserved structural anchor tokens (`anchor_order_concordance >= 0.70`) against an earlier disjoint-author work.

To test sensitivity well below those confirmation thresholds, the full document (3,654 extracted words and 23 unquoted analytical sentences) was screened through three independent passes. First, a 25-work cross-corpus 8-gram shingle index spanning the top 25 influential 2000-2022 humanities works produced 0 disjoint-author pairwise matches of three or more shared 8-grams involving `huma-pmc3279742`. Second, 9 distinctive unquoted analytical sentences sampled evenly across early, middle, and late body sections were queried against Crossref metadata filtered strictly to `until-pub-date:2009-12-31`, yielding 0 disjoint-author leads above 0.42 token overlap or 7 contiguous words. Third, the entire extracted text was indexed into 5-grams and compared against all 10 earlier disjoint-author referenced works with OpenAlex abstracts, producing a maximum body 5-gram overlap of 0.0000.

## Falsification Checks & Alternative Explanations

Full-body 5-gram comparison across all 10 earlier disjoint-author referenced works with OpenAlex abstracts produced a maximum body 5-gram overlap of 0.0000, well below any multi-sentence unattributed borrowing threshold. Inline quotations (1 quoted spans identified in the source text) and formal bibliography entries were separated from body prose prior to unquoted sentence extraction so that cited titles and direct quotations did not inflate overlap counts. No unattributed verbatim block or synonym-substituted paraphrase aligned with any earlier disjoint-author publication in the 25-work humanities shingle index or the 9 pre-2010 Crossref bibliographic probes.

Both anchored passages were also checked against common false-positive mechanisms in humanities text forensics, including shared disciplinary terminology, standard bibliographic title strings, and inline or indented block quotations that strip indentation during plain-text PDF or XML extraction. Neither anchored control passage appears inside quotation marks or reference lists, and both sit cleanly within original analytical exposition.

## Limitations & Scope of Verdict

This `REPRODUCED_CLEAN` verdict reflects deterministic verification of two anchored unquoted body passages against SHA-256-pinned prior OpenAlex records, a 25-work humanities cross-corpus 8-gram shingle screen, 9 pre-2010 Crossref bibliographic queries, and full-body 5-gram screening against 10 earlier disjoint-author referenced-work abstracts. It does not exhaustively search closed print monographs, paywalled JSTOR or ProQuest full-text archives, or non-indexed pre-2000 books outside Crossref and OpenAlex metadata. Any contributor who locates an earlier disjoint-author source demonstrating 25 or more contiguous unattributed words or verified synonym-substitution alignment against unquoted text in `huma-pmc3279742` may submit a counter-proof under the repository `[REBUTTAL]` protocol.

## License & AI-Assistance Disclosure

Audit report prose, proof JSON, source snapshot, and SVG diagram are dedicated to the public domain under `CC0-1.0`. Verification and screening scripts in `tools/` are licensed under `Apache-2.0`. This audit bundle was compiled with AI assistance (`antigravity-audit`) and verified deterministically against SHA-256-pinned public sources and RFC 3161 cryptographic timestamping.

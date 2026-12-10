# Audit Report: huma-pmc4727787

## Target Work & Canonical Source Anchors

This audit evaluates textual originality and attribution in James Heather and Benny Chain, "The sequence of sequencers: The history of sequencing DNA", published in Genomics (2015). In OpenAlex (`W2176699305`), the article ranks #8 among the 1,000 highest-cited open-full-text humanities works from 2000-2022 with 2,083 citations in the subfield History and Philosophy of Science. The publication year satisfies the pre-2023 humanities sleeve cutoff (`pub_year = 2015 <= 2022`).

Three canonical open sources are pinned by SHA-256 digest in `source_snapshot.json`:

- Target work (`pmc_pmc4727787`): canonical PubMed Central JATS XML (`PMC4727787`, 4,156 extracted body words, 1 inline quoted spans, SHA-256 `4efb1d8d624db92c421803f0d3ad6a868c639aea23fb5cb292402d708839d927`).
- Prior comparator 1 (`prior_w2012016911`): David Bentley, Shankar Balasubramanian (2008), "Accurate whole human genome sequencing using reversible terminator chemistry" (`W2012016911`, SHA-256 `670b822e53d332ea7c3e0cad7073942ec8c73929c90233cb81f265ccd94478db`).
- Prior comparator 2 (`prior_w1966162071`): Cheng-Yao Chen (2014), "DNA polymerases drive DNA sequencing-by-synthesis technologies: both past and present" (`W1966162071`, SHA-256 `dfd3a4092c9eb295af6436bf9c680409b97d85059d85971b9013f207dacb39a8`).

## Audited Claims & Verbatim Quotes

Two unquoted analytical passages from separate sections of the main body were anchored verbatim against the SHA-256-pinned target source and tested against the two earlier disjoint-author canonical OpenAlex records:

- Check 1 (`c1_early_body_originality`, JATS XML `//body`, 48 words): "Instead of relying on DNA polymerase to generate fragments, radiolabelled DNA is treated with chemicals which break the chain at specific bases; after running on a polyacrylamide gel the length of cleaved fragments (and thus position of specific nucleotides) can be determined and therefore sequence inferred (see Fig."
- Check 2 (`c2_later_body_originality`, JATS XML `//body`, 73 words): "Later improvements included attaching the DNA to paramagnetic beads, and enzymatically degrading unincorporated dNTPs to remove the need for lengthy washing steps. The major difficulty posed by this technique is finding out how many of the same nucleotide there are in a row at a given position: the intensity of light released corresponds to the length of the homopolymer, but noise produced a non-linear readout above four or five identical nucleotides [51] ."

Prior comparator passages anchored verbatim from canonical OpenAlex abstract snapshots establish strictly earlier, disjoint-author controls (`2008 < 2015` and `2014 < 2015`):

- Prior passage 1 (`prior_w2012016911`, 2008): "Sequencing projects have traditionally used long (400-800 base pair) reads, but the existence of reference sequences for the human and many other genomes makes it possible to develop new, fast approaches to re-sequencing, whereby shorter reads are compared to a reference to identify intraspecies genetic variation."
- Prior passage 2 (`prior_w1966162071`, 2014): "The engines responsible for this innovation are DNA polymerases; they catalyze the biochemical reaction for deriving template sequence information."

## Deterministic Forensic Verification

Executing `tools/forensics/law_review_overlap.py` (`verify_law_review_overlap` in `attribution_control` mode with `max_historical_pub_year = 2022`) against the verified target bytes and canonical OpenAlex snapshots reproduces `REPRODUCED_CLEAN` on both checks:

- Check 1 (`c1_early_body_originality`): `historical_cutoff_ok = true` (`2015 <= 2022`), `temporal_priority_ok = true` (`2008 <= 2015`), `disjoint_authors = true`, `passage_anchored = true`, `target_word_count = 48`, `max_contiguous_words = 1` (threshold for unattributed overlap is 25 contiguous words), `ngram5_containment = 0.0`, `lcs_word_ratio = 0.0625`, `verdict_code = REPRODUCED_CLEAN`.
- Check 2 (`c2_later_body_originality`): `historical_cutoff_ok = true` (`2015 <= 2022`), `temporal_priority_ok = true` (`2014 <= 2015`), `disjoint_authors = true`, `passage_anchored = true`, `target_word_count = 73`, `max_contiguous_words = 1`, `ngram5_containment = 0.0`, `lcs_word_ratio = 0.2632`, `verdict_code = REPRODUCED_CLEAN`.

![Mechanism diagram](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

Under the repository specification for `UNATTRIBUTED_VERBATIM_OVERLAP`, a pre-2023 humanities work triggers a confirmed finding only when an unquoted analytical passage of at least 35 words from a disjoint author matches an earlier published work by at least 25 contiguous words, or reaches an LCS word ratio of at least 0.72 alongside 5-gram containment of at least 0.45, with zero local attribution in the surrounding text, footnotes, or references. Under `DISGUISED_PLAGIARISM_SPINBOT`, a finding requires at least 4 verified synonym substitutions paired with at least 4 order-preserved structural anchor tokens (`anchor_order_concordance >= 0.70`) against an earlier disjoint-author work.

To test sensitivity well below those confirmation thresholds, the full document (4,156 extracted words and 66 unquoted analytical sentences) was screened through three independent passes. First, a 25-work cross-corpus 8-gram shingle index spanning the top 25 influential 2000-2022 humanities works produced 0 disjoint-author pairwise matches of three or more shared 8-grams involving `huma-pmc4727787`. Second, 9 distinctive unquoted analytical sentences sampled evenly across early, middle, and late body sections were queried against Crossref metadata filtered strictly to `until-pub-date:2014-12-31`, yielding 0 disjoint-author leads above 0.42 token overlap or 7 contiguous words. Third, the entire extracted text was indexed into 5-grams and compared against all 17 earlier disjoint-author referenced works with OpenAlex abstracts, producing a maximum body 5-gram overlap of 0.0164.

## Falsification Checks & Alternative Explanations

Full-body 5-gram comparison across all 17 earlier disjoint-author referenced works with OpenAlex abstracts produced a maximum body 5-gram overlap of 0.0164, well below any multi-sentence unattributed borrowing threshold. Inline quotations (1 quoted spans identified in the source text) and formal bibliography entries were separated from body prose prior to unquoted sentence extraction so that cited titles and direct quotations did not inflate overlap counts. No unattributed verbatim block or synonym-substituted paraphrase aligned with any earlier disjoint-author publication in the 25-work humanities shingle index or the 9 pre-2015 Crossref bibliographic probes.

Both anchored passages were also checked against common false-positive mechanisms in humanities text forensics, including shared disciplinary terminology, standard bibliographic title strings, and inline or indented block quotations that strip indentation during plain-text PDF or XML extraction. Neither anchored control passage appears inside quotation marks or reference lists, and both sit cleanly within original analytical exposition.

## Limitations & Scope of Verdict

This `REPRODUCED_CLEAN` verdict reflects deterministic verification of two anchored unquoted body passages against SHA-256-pinned prior OpenAlex records, a 25-work humanities cross-corpus 8-gram shingle screen, 9 pre-2015 Crossref bibliographic queries, and full-body 5-gram screening against 17 earlier disjoint-author referenced-work abstracts. It does not exhaustively search closed print monographs, paywalled JSTOR or ProQuest full-text archives, or non-indexed pre-2000 books outside Crossref and OpenAlex metadata. Any contributor who locates an earlier disjoint-author source demonstrating 25 or more contiguous unattributed words or verified synonym-substitution alignment against unquoted text in `huma-pmc4727787` may submit a counter-proof under the repository `[REBUTTAL]` protocol.

## License & AI-Assistance Disclosure

Audit report prose, proof JSON, source snapshot, and SVG diagram are dedicated to the public domain under `CC0-1.0`. Verification and screening scripts in `tools/` are licensed under `Apache-2.0`. This audit bundle was compiled with AI assistance (`antigravity-audit`) and verified deterministically against SHA-256-pinned public sources and RFC 3161 cryptographic timestamping.

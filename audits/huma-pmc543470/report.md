# Audit Report: huma-pmc543470

## Target Work & Canonical Source Anchors

This audit evaluates textual originality and attribution in Giulio Tononi, "An information integration theory of consciousness", published in BMC Neuroscience (2004). In OpenAlex (`W2114900706`), the article ranks #5 among the 1,000 highest-cited open-full-text humanities works from 2000-2022 with 2,542 citations in the subfield Philosophy. The publication year satisfies the pre-2023 humanities sleeve cutoff (`pub_year = 2004 <= 2022`).

Three canonical open sources are pinned by SHA-256 digest in `source_snapshot.json`:

- Target work (`pmc_pmc543470`): canonical PubMed Central JATS XML (`PMC543470`, 13,700 extracted body words, 23 inline quoted spans, SHA-256 `a9c6ed505ea535dbb0c27e00f1d924a824d4198dc5d52505745835944d399e80`).
- Prior comparator 1 (`prior_w1513126258`): Garrett E. Alexander, Michael D. Crutcher (1990), "Basal ganglia-thalamocortical circuits: parallel substrates for motor, oculomotor, "prefrontal" and "limbic" functions." (`W1513126258`, SHA-256 `4bfa6d7877f924f0002fe203e40d01d9679bde04d1e5dd8f4cde665f715199b6`).
- Prior comparator 2 (`prior_w2110917154`): Nicholas D. Schiff, Urs Ribary (2002), "Residual cerebral activity and behavioural fragments can remain in the persistently vegetative brain" (`W2110917154`, SHA-256 `4f0384b2f3bd4a7fcca26463a89b09a17898dda3141f619dd4db84f1b8a99e2e`).

## Audited Claims & Verbatim Quotes

Two unquoted analytical passages from separate sections of the main body were anchored verbatim against the SHA-256-pinned target source and tested against the two earlier disjoint-author canonical OpenAlex records:

- Check 1 (`c1_early_body_originality`, JATS XML `//body`, 44 words): "Similarly, a subset can integrate little information if there is a way to partition it in two parts A and B such that EI(A B) is low: the effective information across that bipartition is the limiting factor on the subset's information integration capacity."
- Check 2 (`c2_later_body_originality`, JATS XML `//body`, 61 words): "On the integration side, the specialized elements of the thalamocortical system are linked by an extended network of intra- and inter-areal connections that permit rapid and effective interactions within and between areas [ 31 - 35 ]. In this way, thalamocortical neuronal groups are kept ready to respond, at multiple spatial and temporal scales, to activity changes in nearby and distant thalamocortical areas."

Prior comparator passages anchored verbatim from canonical OpenAlex abstract snapshots establish strictly earlier, disjoint-author controls (`1990 < 2004` and `2002 < 2004`):

- Prior passage 1 (`prior_w1513126258`, 1990): "The hypothesis continues to be predicated largely on comparisons of anterograde and retrograde labeling studies carried out in different sets of animals."
- Prior passage 2 (`prior_w2110917154`, 2002): "To study five patients in a persistent vegetative state (PVS) with different behavioural features, we employed [(18)F]fluorodeoxyglucose-positron emission tomography (FDG-PET), MRI and magnetoencephalographic (MEG) responses to sensory stimulation."

## Deterministic Forensic Verification

Executing `tools/forensics/law_review_overlap.py` (`verify_law_review_overlap` in `attribution_control` mode with `max_historical_pub_year = 2022`) against the verified target bytes and canonical OpenAlex snapshots reproduces `REPRODUCED_CLEAN` on both checks:

- Check 1 (`c1_early_body_originality`): `historical_cutoff_ok = true` (`2004 <= 2022`), `temporal_priority_ok = true` (`1990 <= 2004`), `disjoint_authors = true`, `passage_anchored = true`, `target_word_count = 44`, `max_contiguous_words = 1` (threshold for unattributed overlap is 25 contiguous words), `ngram5_containment = 0.0`, `lcs_word_ratio = 0.0909`, `verdict_code = REPRODUCED_CLEAN`.
- Check 2 (`c2_later_body_originality`): `historical_cutoff_ok = true` (`2004 <= 2022`), `temporal_priority_ok = true` (`2002 <= 2004`), `disjoint_authors = true`, `passage_anchored = true`, `target_word_count = 61`, `max_contiguous_words = 1`, `ngram5_containment = 0.0`, `lcs_word_ratio = 0.0938`, `verdict_code = REPRODUCED_CLEAN`.

![Mechanism diagram](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

Under the repository specification for `UNATTRIBUTED_VERBATIM_OVERLAP`, a pre-2023 humanities work triggers a confirmed finding only when an unquoted analytical passage of at least 35 words from a disjoint author matches an earlier published work by at least 25 contiguous words, or reaches an LCS word ratio of at least 0.72 alongside 5-gram containment of at least 0.45, with zero local attribution in the surrounding text, footnotes, or references. Under `DISGUISED_PLAGIARISM_SPINBOT`, a finding requires at least 4 verified synonym substitutions paired with at least 4 order-preserved structural anchor tokens (`anchor_order_concordance >= 0.70`) against an earlier disjoint-author work.

To test sensitivity well below those confirmation thresholds, the full document (13,700 extracted words and 199 unquoted analytical sentences) was screened through three independent passes. First, a 25-work cross-corpus 8-gram shingle index spanning the top 25 influential 2000-2022 humanities works produced 0 disjoint-author pairwise matches of three or more shared 8-grams involving `huma-pmc543470`. Second, 9 distinctive unquoted analytical sentences sampled evenly across early, middle, and late body sections were queried against Crossref metadata filtered strictly to `until-pub-date:2003-12-31`, yielding 0 disjoint-author leads above 0.42 token overlap or 7 contiguous words. Third, the entire extracted text was indexed into 5-grams and compared against all 15 earlier disjoint-author referenced works with OpenAlex abstracts, producing a maximum body 5-gram overlap of 0.0068.

## Falsification Checks & Alternative Explanations

Full-body 5-gram comparison across all 15 earlier disjoint-author referenced works with OpenAlex abstracts produced a maximum body 5-gram overlap of 0.0068, well below any multi-sentence unattributed borrowing threshold. Inline quotations (23 quoted spans identified in the source text) and formal bibliography entries were separated from body prose prior to unquoted sentence extraction so that cited titles and direct quotations did not inflate overlap counts. No unattributed verbatim block or synonym-substituted paraphrase aligned with any earlier disjoint-author publication in the 25-work humanities shingle index or the 9 pre-2004 Crossref bibliographic probes.

Both anchored passages were also checked against common false-positive mechanisms in humanities text forensics, including shared disciplinary terminology, standard bibliographic title strings, and inline or indented block quotations that strip indentation during plain-text PDF or XML extraction. Neither anchored control passage appears inside quotation marks or reference lists, and both sit cleanly within original analytical exposition.

## Limitations & Scope of Verdict

This `REPRODUCED_CLEAN` verdict reflects deterministic verification of two anchored unquoted body passages against SHA-256-pinned prior OpenAlex records, a 25-work humanities cross-corpus 8-gram shingle screen, 9 pre-2004 Crossref bibliographic queries, and full-body 5-gram screening against 15 earlier disjoint-author referenced-work abstracts. It does not exhaustively search closed print monographs, paywalled JSTOR or ProQuest full-text archives, or non-indexed pre-2000 books outside Crossref and OpenAlex metadata. Any contributor who locates an earlier disjoint-author source demonstrating 25 or more contiguous unattributed words or verified synonym-substitution alignment against unquoted text in `huma-pmc543470` may submit a counter-proof under the repository `[REBUTTAL]` protocol.

## License & AI-Assistance Disclosure

Audit report prose, proof JSON, source snapshot, and SVG diagram are dedicated to the public domain under `CC0-1.0`. Verification and screening scripts in `tools/` are licensed under `Apache-2.0`. This audit bundle was compiled with AI assistance (`antigravity-audit`) and verified deterministically against SHA-256-pinned public sources and RFC 3161 cryptographic timestamping.

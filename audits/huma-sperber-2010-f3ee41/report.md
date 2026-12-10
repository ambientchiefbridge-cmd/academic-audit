# Audit Report: huma-sperber-2010-f3ee41

## Target Work & Canonical Source Anchors

This audit evaluates textual originality and attribution in Dan Sperber, Fabrice Clément, Christophe Heintz et al., "Epistemic Vigilance", published in Mind & Language (2010). In OpenAlex (`W4211000585`), the article ranks #3 among the 1,000 highest-cited open-full-text humanities works from 2000-2022 with 2,773 citations in the subfield Philosophy. The publication year satisfies the pre-2023 humanities sleeve cutoff (`pub_year = 2010 <= 2022`).

Three canonical open sources are pinned by SHA-256 digest in `source_snapshot.json`:

- Target work (`pdf_huma-sperber-2010-f3ee41`): canonical open-access archival PDF (`https://discovery.ucl.ac.uk/id/eprint/1331363/1/Wilson_Epistemic%20Vigilance%20revised%20final.pdf`, 41 pages, 16,678 extracted words, 3 inline quoted spans, SHA-256 `30a553649382ac5784668bf2a3564c5697d4dcba8d9efaabab28740e0e90e730`).
- Prior comparator 1 (`prior_w1963937368`): Josep Call, Michael Tomasello (1999), "A Nonverbal False Belief Task: The Performance of Children and Great Apes" (`W1963937368`, SHA-256 `d4b79f6609579c5cba9b2a14417cc80ca6e328c290f5edf3b4ced6c967711f23`).
- Prior comparator 2 (`prior_w2026136470`): Asher Koriat, Sarah Lichtenstein (1980), "Reasons for confidence." (`W2026136470`, SHA-256 `05a2865a5550bb686852c07464703bbf1219f669411bde27cdb8ff6e09342160`).

## Audited Claims & Verbatim Quotes

Two unquoted analytical passages from separate sections of the main body were anchored verbatim against the SHA-256-pinned target source and tested against the two earlier disjoint-author canonical OpenAlex records:

- Check 1 (`c1_early_body_originality`, PDF page 7, 45 words): "Either process might abort for lack of adequate input, or because one process inhibits the other, or as a result of distraction. More generally, acknowledging the paramount importance of trust in human communication need not lead to denying or downplaying the importance of epistemic vigilance."
- Check 2 (`c2_later_body_originality`, PDF page 15, 56 words): "15 (Ross, 1977): that is, the tendency, in explaining or predicting someone's behaviour, to overestimate the role of psychological dispositions and underestimate situational factors. But even without appealing to character psych ology, it is possible to defend the view that some people are more generally trustworthy than others, and are to some extent recognisable as such."

Prior comparator passages anchored verbatim from canonical OpenAlex abstract snapshots establish strictly earlier, disjoint-author controls (`1999 < 2010` and `1980 < 2010`):

- Prior passage 1 (`prior_w1963937368`, 1999): "A nonverbal task of false belief understanding was given to 4- and 5-year-old children (N = 28) and to two species of great ape: chimpanzees and orangutans (N = 7)."
- Prior passage 2 (`prior_w2026136470`, 1980): "The present studies investigated the possibility that assessment of con-fidence is biased by attempts to justify one's chosen answer."

## Deterministic Forensic Verification

Executing `tools/forensics/law_review_overlap.py` (`verify_law_review_overlap` in `attribution_control` mode with `max_historical_pub_year = 2022`) against the verified target bytes and canonical OpenAlex snapshots reproduces `REPRODUCED_CLEAN` on both checks:

- Check 1 (`c1_early_body_originality`): `historical_cutoff_ok = true` (`2010 <= 2022`), `temporal_priority_ok = true` (`1999 <= 2010`), `disjoint_authors = true`, `passage_anchored = true`, `target_word_count = 45`, `max_contiguous_words = 1` (threshold for unattributed overlap is 25 contiguous words), `ngram5_containment = 0.0`, `lcs_word_ratio = 0.1333`, `verdict_code = REPRODUCED_CLEAN`.
- Check 2 (`c2_later_body_originality`): `historical_cutoff_ok = true` (`2010 <= 2022`), `temporal_priority_ok = true` (`1980 <= 2010`), `disjoint_authors = true`, `passage_anchored = true`, `target_word_count = 56`, `max_contiguous_words = 1`, `ngram5_containment = 0.0`, `lcs_word_ratio = 0.25`, `verdict_code = REPRODUCED_CLEAN`.

![Mechanism diagram](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

Under the repository specification for `UNATTRIBUTED_VERBATIM_OVERLAP`, a pre-2023 humanities work triggers a confirmed finding only when an unquoted analytical passage of at least 35 words from a disjoint author matches an earlier published work by at least 25 contiguous words, or reaches an LCS word ratio of at least 0.72 alongside 5-gram containment of at least 0.45, with zero local attribution in the surrounding text, footnotes, or references. Under `DISGUISED_PLAGIARISM_SPINBOT`, a finding requires at least 4 verified synonym substitutions paired with at least 4 order-preserved structural anchor tokens (`anchor_order_concordance >= 0.70`) against an earlier disjoint-author work.

To test sensitivity well below those confirmation thresholds, the full document (16,678 extracted words and 199 unquoted analytical sentences) was screened through three independent passes. First, a 25-work cross-corpus 8-gram shingle index spanning the top 25 influential 2000-2022 humanities works produced 0 disjoint-author pairwise matches of three or more shared 8-grams involving `huma-sperber-2010-f3ee41`. Second, 9 distinctive unquoted analytical sentences sampled evenly across early, middle, and late body sections were queried against Crossref metadata filtered strictly to `until-pub-date:2009-12-31`, yielding 0 disjoint-author leads above 0.42 token overlap or 7 contiguous words. Third, the entire extracted text was indexed into 5-grams and compared against all 18 earlier disjoint-author referenced works with OpenAlex abstracts, producing a maximum body 5-gram overlap of 0.0435.

## Falsification Checks & Alternative Explanations

Full-body 5-gram screening against 18 earlier disjoint-author referenced works in OpenAlex surfaced three low-density title/concept overlaps (maximum body 5-gram overlap 0.0435 against Scholnick and Wing 1991, W2007034255; 0.0252 against Carruthers and Chamberlain 2000, W1760377391; and 0.0204 against Onishi and Baillargeon 2005, W1974955132). Direct page inspection confirms that the Scholnick and Wing (page 40) and Carruthers and Chamberlain (page 39) matches occur inside the formal reference list citing those exact titles, while the page 19 match with Onishi and Baillargeon ('that others may hold false beliefs') explicitly names Onishi and Baillargeon in the developmental psychology review on the same page.

Both anchored passages were also checked against common false-positive mechanisms in humanities text forensics, including shared disciplinary terminology, standard bibliographic title strings, and inline or indented block quotations that strip indentation during plain-text PDF or XML extraction. Neither anchored control passage appears inside quotation marks or reference lists, and both sit cleanly within original analytical exposition.

## Limitations & Scope of Verdict

This `REPRODUCED_CLEAN` verdict reflects deterministic verification of two anchored unquoted body passages against SHA-256-pinned prior OpenAlex records, a 25-work humanities cross-corpus 8-gram shingle screen, 9 pre-2010 Crossref bibliographic queries, and full-body 5-gram screening against 18 earlier disjoint-author referenced-work abstracts. It does not exhaustively search closed print monographs, paywalled JSTOR or ProQuest full-text archives, or non-indexed pre-2000 books outside Crossref and OpenAlex metadata. Any contributor who locates an earlier disjoint-author source demonstrating 25 or more contiguous unattributed words or verified synonym-substitution alignment against unquoted text in `huma-sperber-2010-f3ee41` may submit a counter-proof under the repository `[REBUTTAL]` protocol.

## License & AI-Assistance Disclosure

Audit report prose, proof JSON, source snapshot, and SVG diagram are dedicated to the public domain under `CC0-1.0`. Verification and screening scripts in `tools/` are licensed under `Apache-2.0`. This audit bundle was compiled with AI assistance (`antigravity-audit`) and verified deterministically against SHA-256-pinned public sources and RFC 3161 cryptographic timestamping.

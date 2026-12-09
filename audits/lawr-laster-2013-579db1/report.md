# Audit Report: lawr-laster-2013-579db1

## Target Work & Canonical Source Anchors

This audit examines J. Travis Laster, Revlon Is a Standard of Review: Why It's True and What It Means, 19 Fordham Journal of Corporate & Financial Law 5 (2013). Vice Chancellor Laster serves on the Delaware Court of Chancery, a state trial court of equity, and was appointed to a Democratic seat under the partisan-balance provision of Article IV, Section 3 of the Delaware Constitution in 2009. The article satisfies the historical cutoff of more than ten years old (`pub_year = 2013 <= 2015`).

The target article and two earlier judicial law review comparators are pinned by SHA-256 digest to immutable Internet Archive Wayback archival PDF snapshots (`source_kind = "oa_pdf"`):

- Target PDF (`pdf_lawr-laster-2013-579db1`): 58 pages, 24,022 extracted words, 253 inline quoted spans, SHA-256 `b7aceb3c00b3a8448c776a35a39369900531dde45d0ab8282bf585995d5fb8f7`, archived from the Fordham Law School FLASH institutional repository (`article=1379&context=jcfl`).
- Prior comparator 1 (`prior_tyson_1987`): John M. Tyson (North Carolina Court of Appeals), Automatic Stays and Administrative Expenses, 9 Campbell Law Review 255 (1987), SHA-256 `314d0e7762d4a64de0889e08d40d0832230b53e07c5857404d79e3f6ec60b5d2`.
- Prior comparator 2 (`prior_rosenthal_2005`): Lee H. Rosenthal (US District Court for the Southern District of Texas), Procedure as Contract, 80 Notre Dame Law Review 1823 (2005), SHA-256 `c530fa608be395452a9fecddd28d6e53e39e310ac5db824a28e65810a1a34b4f`.

## Audited Claims & Verbatim Quotes

Two unquoted analytical prose passages drawn from the main body margin (`x = 138.2` pt) of the 58-page Fordham Law PDF were anchored verbatim by page index and checked against the two earlier lower-court judicial articles:

- Check 1 (`c1_revlon_van_gorkom_originality`, PDF page 14, article page 11, 42 words): "Taken together, Revlon and Van Gorkom seemed to tell directors to conduct auctions or else. It is difficult to imagine a more effective way of searing into the minds of deal planners a belief that certain situations impose special duties on directors."
- Check 2 (`c2_revlon_conflicts_analysis_originality`, PDF page 17, article page 14, 47 words): "Those inimical reasons may be financial, non-financial, or both. When the Delaware Supreme Court issued the Revlon opinion, the arresting vision of directors transforming into auctioneers overwhelmed the references to the conflicts that infected the Revlon directors' decisions. Subsequent analysis has identified at least two conflicts."

The prior passages anchored from PDF page 3 of Tyson (1987) (22 words on federal Supremacy Clause preemption of state law by bankruptcy court orders) and PDF page 3 of Rosenthal (2005) (42 words on class-action arbitration clauses in consumer contracts) establish disjoint-author, earlier-published (`1987 < 2013` and `2005 < 2013`) baseline controls from other sitting lower-court judges in the repository roster.

## Deterministic Forensic Verification

Running `tools/forensics/law_review_overlap.py` (`verify_law_review_overlap` in `attribution_control` mode) against the SHA-256-verified PDF bytes reproduces `REPRODUCED_CLEAN` on both checks:

- Check 1 (`c1_revlon_van_gorkom_originality`): `historical_cutoff_ok = true` (`2013 <= 2015`), `temporal_priority_ok = true` (`1987 <= 2013`), `disjoint_authors = true`, `passage_anchored = true`, `target_word_count = 42`, `max_contiguous_words = 1` (below the 12-word clean control bound and the 25-word unattributed overlap threshold), `ngram5_containment = 0.0`, `lcs_word_ratio = 0.1364`, `verdict_code = REPRODUCED_CLEAN`.
- Check 2 (`c2_revlon_conflicts_analysis_originality`): `historical_cutoff_ok = true` (`2013 <= 2015`), `temporal_priority_ok = true` (`2005 <= 2013`), `disjoint_authors = true`, `passage_anchored = true`, `target_word_count = 47`, `max_contiguous_words = 1`, `ngram5_containment = 0.0`, `lcs_word_ratio = 0.0714`, `verdict_code = REPRODUCED_CLEAN`.

![Mechanism diagram](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

Under the repository's `UNATTRIBUTED_VERBATIM_OVERLAP` specification, an article published in or before 2015 is flagged only if an unquoted, non-primary-law passage of at least 35 words from a disjoint author matches an earlier published source by at least 25 contiguous words (or an LCS word ratio of at least 0.72 alongside 5-gram containment of at least 0.45) with zero attribution to the prior author or title in the local footnote window. In the 23-PDF cross-corpus 8-gram screen spanning 889 pages and 3,232 unquoted analytical sentences across all pre-2016 judicial, legislative, and faculty law review PDFs in the catalog, Laster (2013) produced zero pairwise prose matches of four or more 8-grams against any of the other 22 articles and zero unattributed hits on sampled Crossref pre-2013 title-and-prose queries.

Lowering the pairwise threshold from 25 contiguous words to 8 consecutive words across the entire 23-PDF corpus still produced zero non-citation prose hits for Laster (2013). Raising sensitivity to single-sentence web verification on page 15 identified a 48-word sentence matching In re Dollar Thrifty Shareholder Litigation, 14 A.3d 573, 597 (Del. Ch. 2010), which prompted the layout falsification check documented next.

## Falsification Checks & Alternative Explanations

Plain-text extraction from PDF files discards horizontal indentation, creating a known false-positive hazard for legal scholarship. Bluebook Rule 5.1(a) mandates that quotations of 50 or more words be formatted as indented block quotations without enclosing quotation marks. On PDF page 15 of Laster (2013), raw `pypdf` text extraction yields the 48-word sentence beginning "Most traditionally, there is the danger that top corporate managers will resist a sale" with no quotation marks around it.

Direct inspection of PDF glyph x-coordinates via `pypdf` visitor callbacks refutes any unattributed-copying interpretation. Body-margin text on page 15 starts at `x = 138.2` pt, whereas the six lines continuing from the bottom of page 14 through the sentence in question sit indented at `x = 174.2` pt. Page 14 explicitly introduces the indented block with the signal "The Dollar Thrifty case elaborates on this point:", and footnote 41 immediately closes the block with the pinpoint citation `In re Dollar Thrifty S'holder Litig., 14 A.3d 573, 597 (Del. Ch. 2010)`. Likewise, the adjacent sentence on page 15 encloses verbatim phrases from In re Netsmart Technologies, Inc. Shareholders Litigation in quotation marks and cites `924 A.2d 171, 194 (Del. Ch. 2007)` in footnote 42. Across the article, judicial opinions and secondary sources are separated from author prose by quotation marks, indented block layout, and pinpoint footnotes.

## Limitations & Scope of Verdict

This `REPRODUCED_CLEAN` verdict covers the two deterministically anchored body-margin passages verified against SHA-256-pinned archival comparator PDFs, the 23-PDF cross-corpus 8-gram shingling screen (889 pages), sampled pre-2013 Crossref metadata queries, and the page 14-15 layout check. It does not exhaustively search paywalled Westlaw, Lexis, or HeinOnline historical law review corpora outside open-access repositories and Crossref metadata. Any contributor who locates an earlier, disjoint-author, non-primary-law text showing 25 or more contiguous unattributed words against an unquoted, non-indented passage in Laster (2013) may submit a counter-proof under the repository's `[REBUTTAL]` protocol.

## License & AI-Assistance Disclosure

Audit narrative, proof JSON, source snapshot, and SVG diagram are dedicated to the public domain under `CC0-1.0`. Verification scripts in `tools/` are licensed under `Apache-2.0`. This audit bundle was prepared with AI assistance (`antigravity-audit`) and verified deterministically against SHA-256-pinned archival PDFs and RFC 3161 cryptographic timestamping.

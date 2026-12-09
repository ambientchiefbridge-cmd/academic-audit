# Audit report: lawr-rodriguez-2014-4317f5

## Target Work & Canonical Source Anchors

This audit examines Xavier Rodriguez, "The Decline of Civil Jury Trials: A Positive Development, Myth, or the End of Justice as We Now Know It?," published in volume 45 of the St. Mary's Law Journal starting at page 333 in 2014. The article is more than 12 years old as of December 2026 and satisfies the historical law review cutoff (`pub_year <= 2015`). In the filterable author roster (`catalog/law_review_authors.json`), Xavier Rodriguez is categorized under role `federal_district_judge` (United States District Judge, Western District of Texas) with public-record political affiliation `Republican`, grounded strictly in Federal Judicial Center appointment records (appointed to the Western District of Texas in 2003 by a Republican president).

Because St. Mary's University's Digital Commons repository returns HTTP 403 to automated verification runners, canonical full-text anchoring uses the immutable Internet Archive Wayback Machine raw PDF snapshot (`20240707130214id_`) of `commons.stmarytx.edu/cgi/viewcontent.cgi?article=2692&context=thestmaryslawjournal`. Its exact SHA-256 digest is `f927747351b20136bacaa008da79b5be7fb5ea35b020d332673d51d915d53763` across 35 PDF pages and 17,235 extracted words. Two earlier SHA-256-pinned archival law review PDFs authored by fellow federal district judges on closely related civil-procedure and trial-court topics serve as canonical prior-source controls: Lee H. Rosenthal, "One Judge's Perspective on Procedure as Contract," 80 Notre Dame Law Review 669 (2005, Wayback snapshot `20240312231950id_`, SHA-256 `c530fa608be395452a9fecddd28d6e53e39e310ac5db824a28e65810a1a34b4f`), and William G. Young and Jordan M. Singer, "Measuring Bench Presence: Federal District Judges in the Courtroom, 2008-2012," 118 Dickinson Law Review 243 (2013, Wayback snapshot `20261201023906id_`, SHA-256 `4fe4695a3135446070339545b89e255837777842ae36bd9f74763dfeb6e04402`). No copyrighted PDF binaries are stored in git.

## Audited Claims & Verbatim Quotes

Two representative analytical passages from distinct substantive sections of the 2014 article were anchored verbatim against the canonical PDF text extracted by `pypdf` after ligature and whitespace normalization:

1. Page 8 (Scope of civil jury trial decline and procedural reform thesis): "At the end of this paper, I will argue that if the percentage of cases is indeed unduly small, serious reform of our procedural rules will be needed. However, an analysis of the potential factors contributing to the vanishing jury trial is needed."
2. Page 10 (Judicial case management and critique of Professor Judith Resnik's managerial-judging thesis): "In some respects, however, Professor Resnik merely appears to bemoan the fact that the judiciary is not more active in its adjudicatory work."

Immediately before the page 10 sentence, Judge Rodriguez explicitly names Professor Judith Resnik's February 2000 law review article, encloses her quoted phrasing in double quotation marks, and provides full Bluebook footnote attribution in notes 34 through 37.

## Deterministic Forensic Verification

Both anchored passages were verified by `tools/forensics/law_review_overlap.py` (`verify_law_review_overlap`, `check_mode="attribution_control"`) inside the base-branch forensic kernel (`tools/verify_audit.py`). Gate A live-fetches all three archival PDFs, confirms exact SHA-256 integrity, and verifies both target passages and both prior comparator passages verbatim at their declared 1-based page numbers. The kernel then verifies the historical cutoff (`2014 <= 2015`), strict temporal priority (`2005 < 2014` and `2013 < 2014`), and disjoint authorship (`shared_authors = []`).

In check `c1_civil_procedure_originality`, comparing Judge Rodriguez's procedural-reform passage on page 8 against Judge Rosenthal's 2005 Notre Dame Law Review civil-procedure passage on page 3 produces a maximum contiguous word run below 12 words and 5-gram containment below 0.15, yielding `REPRODUCED_CLEAN`. In check `c2_case_management_attribution`, comparing Judge Rodriguez's managerial-judging commentary on page 10 against Judge Young and Jordan Singer's 2013 Dickinson Law Review district-court courtroom study on page 4 likewise produces a maximum contiguous word run below 12 words and 5-gram containment below 0.15, yielding `REPRODUCED_CLEAN`.

![Historical law review overlap screening summary for Judge Xavier Rodriguez 2014](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

To check for potential unattributed copying outside the two anchored sections, `tools/screen_law_reviews.py` indexed 8-word shingles across all 35 pages of `lawr-rodriguez-2014-4317f5` alongside 22 other verified pre-2016 archival law review PDFs in the archive (889 total pages and 3,232 unquoted analytical sentences), including another 2014 article on the exact same subject (`lawr-whitehouse-2014-106121`, "Restoring the Civil Jury's Role in the Structure of Our Government"). Between those two same-topic 2014 articles, the only 6 shared 8-grams were standard Bluebook titles citing John H. Langbein ("The Disappearance of Civil Trial in the United States") and Stephan Landsman ("The Civil Jury in America: Scenes from an Unappreciated History").

The Crossref prior-literature query (`until-pub-date:2013-12-31`) also surfaced a topical bag-of-words hit (token overlap 0.481) on page 16 against Stephen Ware's 2002 SSRN paper on contractual jury waivers. Direct inspection of page 16 confirmed Judge Rodriguez's sentence discusses the 2004 Supreme Court of Texas decision approving predispute contractual jury waivers (decided two years after Ware 2002) and carries explicit footnote 77 attribution with zero verbatim prose overlap. Under a counterfactual scenario in which an unquoted 35-word analytical passage had been copied verbatim from an earlier disjoint-author work without footnote attribution, `verify_law_review_overlap` would emit `UNATTRIBUTED_VERBATIM_OVERLAP`.

## Falsification Checks & Alternative Explanations

Every false-positive guard defined for the `law-reviews` track was checked across the 35-page PDF. First, all 71 double-quoted spans extracted by `tools/desk.py precheck` were separated from unquoted analytical text so properly attributed quotations (such as Professor Resnik's managerial-judging critique on page 10) were not flagged as unattributed borrowing. Second, both target and comparator verbatim quotes were chosen from clean, superscript-free prose verified to extract identically across `pypdf` minor versions. Third, shared secondary-source Bluebook titles and primary constitutional or case citations were excluded from prose overlap counts.

## Limitations & Scope of Verdict

A `REPRODUCED_CLEAN` verdict here establishes that the audited passages, the 23-PDF open-access archival 8-gram screen, and sampled Crossref prior-literature queries produced zero unattributed verbatim overlap. This audit does not search paywalled commercial legal databases (such as Westlaw, Lexis, or HeinOnline full-text archives) or books whose full text is absent from open repositories. If a contributor identifies an earlier canonical public text with unattributed multi-sentence verbatim overlap against this 2014 article, a structured `[REBUTTAL]` submission can be verified deterministically without modifying this timestamped record.

## License & AI-Assistance Disclosure

This audit report, structured proof bundle, and SVG diagram are dedicated to the public domain under CC0-1.0. All verification kernel code and screening scripts are licensed under Apache-2.0. Automated extraction, Crossref screening, and drafting were performed with AI assistance (`antigravity-audit`) and verified deterministically against canonical SHA-256-pinned archival PDFs by `tools/verify_audit.py`.

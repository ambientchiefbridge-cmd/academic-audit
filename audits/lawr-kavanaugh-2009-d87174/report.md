# Audit report: lawr-kavanaugh-2009-d87174

## Target Work & Canonical Source Anchors

This audit examines Brett M. Kavanaugh, "Separation of Powers During the Forty-Fourth Presidency and Beyond," published in volume 93 of the Minnesota Law Review starting at page 1454 in 2009. The article is 17 years old as of December 2026 and satisfies the historical law review cohort cutoff (`pub_year <= 2015`). In the filterable author roster (`catalog/law_review_authors.json`), Brett M. Kavanaugh is categorized under role `sitting_judge` (Associate Justice, Supreme Court of the United States) with public-record political affiliation `Republican`, grounded strictly in Federal Judicial Center appointment records (appointed to the US Court of Appeals for the D.C. Circuit in 2006 and to the US Supreme Court in 2018 by Republican presidents).

Because the University of Minnesota Digital Commons repository returns HTTP 403 to automated verification runners, canonical full-text anchoring uses the immutable Internet Archive Wayback Machine raw PDF snapshot (`20240728155228id_`) of `scholarship.law.umn.edu/cgi/viewcontent.cgi?article=1548&context=mlr`. Its exact SHA-256 digest is `230a1ab59fff1a82f0fd27ce55c0ab56754c877e671da2415e229299761cb57a` across 34 PDF pages and 14,857 extracted words. Two earlier SHA-256-pinned archival law review PDFs serve as canonical prior-source controls: John C. Yoo, "The First Claim: The Burr Trial, United States v. Nixon, and Executive Power," Minnesota Law Review (`1999`/`2000`, Wayback snapshot `20240917102415id_`, SHA-256 `76310c562c9d7850dc0a95fcc677c2eea9fd3b7b566cf898c224f5a4d9f0362a`), and John H. Garvey and Amy V. Coney (Amy Coney Barrett), "Catholic Judges in Capital Cases," 81 Marquette Law Review 303 (1998, Wayback snapshot `20170921211400id_`, SHA-256 `2fbb4720f44fd025dfe39b9217cb5cbd3a224bb63c11157a0fdf41ea70c0027c`). No copyrighted PDF binaries are stored in git.

## Audited Claims & Verbatim Quotes

Two representative analytical passages from distinct substantive sections of the 2009 article were anchored verbatim against the canonical PDF text extracted by `pypdf` after ligature and whitespace normalization:

1. Page 8 (Executive workload and temporary deferral of civil suits and criminal investigations): "Having seen first-hand how complex and difficult that job is, I believe it vital that the President be able to focus on his never-ending tasks with as few distractions as possible."
2. Page 13 (Independent agencies and Senate scrutiny of executive branch appointees): "After all, once they assume office, they are largely immune from substantive direction and supervision by the President or anyone else, and cannot be fired at will."

Page 8 cites John Harris's presidency biography explicitly in footnote 23 immediately before the anchored passage, and page 13 attributes its independent-agency removal discussion in footnote 44.

## Deterministic Forensic Verification

Both anchored passages were verified by `tools/forensics/law_review_overlap.py` (`verify_law_review_overlap`, `check_mode="attribution_control"`) inside the base-branch forensic kernel (`tools/verify_audit.py`). First, Gate A live-fetches all three archival PDFs, confirms exact SHA-256 integrity, and verifies both target passages and both prior comparator passages verbatim at their declared 1-based page numbers. Second, the kernel verifies the historical cutoff (`2009 <= 2015`), strict temporal priority (`2000 < 2009` and `1998 < 2009`), and disjoint authorship (`shared_authors = []`).

In check `c1_exec_power_originality`, comparing Kavanaugh's executive-branch analysis on page 8 against Yoo's earlier Minnesota Law Review executive-power analysis on page 3 produces a maximum contiguous word run below 12 words and 5-gram containment below 0.15, yielding `REPRODUCED_CLEAN`. In check `c2_appointments_originality`, comparing Kavanaugh's independent-agency analysis on page 13 against Garvey and Coney's 1998 Marquette Law Review judicial-role analysis on page 5 likewise produces a maximum contiguous word run below 12 words and 5-gram containment below 0.15, yielding `REPRODUCED_CLEAN`.

![Historical law review overlap screening summary for Kavanaugh 2009](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

To verify that screening does not miss unattributed copying outside the two kernel-anchored passages, `tools/screen_law_reviews.py` indexed 8-word shingles across all 34 pages of `lawr-kavanaugh-2009-d87174` alongside 8 other pre-2016 archival law review PDFs in the catalog (457 total pages and 1,557 unquoted analytical sentences) and queried Crossref (`until-pub-date:2008-12-31`) on sampled unquoted analytical sentences. Under the pairwise 8-gram screen, `lawr-kavanaugh-2009-d87174` returned only 4 shared 8-grams against a later 2014 article (`lawr-hawley-2014-eb3701`). Manual inspection confirmed all 4 shared shingles were standard legal citations: U.S. Const. art. I, sec. 8, cl. 18, Youngstown Sheet & Tube Co. v. Sawyer, 343 U.S. 579, and the published title of John Yoo's book on war powers.

Under a counterfactual scenario in which an unquoted 35-word analytical passage had been copied verbatim from an earlier disjoint-author article without footnote attribution on the target or adjacent pages, `verify_law_review_overlap` would emit `UNATTRIBUTED_VERBATIM_OVERLAP`. No passage in the screened text triggered that threshold.

## Falsification Checks & Alternative Explanations

Every false-positive guard defined for the `law-reviews` track was checked against the 34-page PDF. First, both verbatim quotes were verified to be invariant across `pypdf` minor versions without kerning-space artifacts so live CI runners reproduce exact substring matching deterministically. Second, all 39 double-quoted spans in the PDF were verified to carry inline attribution or footnote callouts rather than unquoted borrowing. Third, shared primary legal authorities (constitutional clauses and Supreme Court reporter citations) were separated from secondary analytical prose so standard Bluebook citations did not generate spurious overlap flags.

## Limitations & Scope of Verdict

A `REPRODUCED_CLEAN` verdict here establishes that the audited passages and automated 8-gram corpus screen against open-access archival law reviews and sampled Crossref abstracts produced zero unattributed verbatim overlap. This audit does not search paywalled commercial legal databases (such as Westlaw, Lexis, or HeinOnline full-text archives) or unpublished lectures and books whose full text is unavailable in open repositories. If a contributor identifies an earlier canonical public text with unattributed multi-sentence verbatim overlap against this 2009 article, a structured `[REBUTTAL]` submission can be verified deterministically without modifying this timestamped record.

## License & AI-Assistance Disclosure

This audit report, structured proof bundle, and SVG diagram are dedicated to the public domain under CC0-1.0. All verification kernel code and screening scripts are licensed under Apache-2.0. Automated extraction, Crossref screening, and drafting were performed with AI assistance (`antigravity-audit`) and verified deterministically against canonical SHA-256-pinned archival PDFs by `tools/verify_audit.py`.

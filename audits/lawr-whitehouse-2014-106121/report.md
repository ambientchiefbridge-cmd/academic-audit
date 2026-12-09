# Audit report: lawr-whitehouse-2014-106121

## Target Work & Canonical Source Anchors

This audit examines Sheldon Whitehouse, "Restoring the Civil Jury's Role in the Structure of Our Government," published in volume 55 of the William & Mary Law Review starting at page 1241 in March 2014. The article is more than 12 years old as of December 2026 and satisfies the historical law review cohort cutoff (`pub_year <= 2015`). In the filterable author roster (`catalog/law_review_authors.json`), Sheldon Whitehouse is categorized under role `politician` (United States Senator, Rhode Island) with public-record political affiliation `Democratic`, grounded in official congressional election records (2007 to present).

Because William & Mary's Digital Commons repository returns HTTP 403 to automated verification runners, canonical full-text anchoring uses the immutable Internet Archive Wayback Machine raw PDF snapshot (`20211204010439id_`) of `scholarship.law.wm.edu/cgi/viewcontent.cgi?article=3522&context=wmlr`. Its exact SHA-256 digest is `f52d47f3a7b68c25510ca606eca94c4de6c72e7d4a2d76ade6bd441a39f577fb` across 43 PDF pages and 17,737 extracted words. Two earlier SHA-256-pinned archival law review PDFs serve as canonical prior-source controls: Jamin B. Raskin (Jamie Raskin), "Legal Aliens, Local Citizens: The Historical, Constitutional and Theoretical Meanings of Alien Suffrage," 141 University of Pennsylvania Law Review 1391 (1993, Wayback snapshot `20211102144432id_`, SHA-256 `487d4e908e3e3df8b2fcaedc728217300729022a75c42646b6dd4814bf653ada`), and Goodwin Liu, "Education, Equality, and National Citizenship," 116 Yale Law Journal 330 (2006, UC Berkeley eScholarship Wayback snapshot `20251128093647id_`, SHA-256 `20b731435251d845477a4e11b833ab6cdfb4ecec17e2d81dff703b2ddfc8ffff`). No copyrighted PDF binaries are stored in git.

## Audited Claims & Verbatim Quotes

Two representative historical passages from distinct sections of the 2014 article were anchored verbatim against the canonical PDF text extracted by `pypdf` after ligature and whitespace normalization:

1. Page 6 (English common-law origins of the civil jury and Sir William Blackstone's Commentaries): "Blackstone urged his readers to \"guard with the most jealous circumspection against the introduction of new and arbitrary methods of trial"
2. Page 14 (Post-ratification and Reconstruction history of the Seventh Amendment): "Reverence for the civil jury continued after ratification of the Seventh Amendment. Joseph Story, who served on the Supreme Court of the United States from 1811 to 1845, wrote that the Seventh Amendment"

Both passages enclose quoted historical text in quotation marks and cite primary historical commentators inline and in accompanying footnotes (including notes 16 and 17 for Blackstone on page 6 and Story's constitutional commentary on page 14).

## Deterministic Forensic Verification

Both anchored passages were verified by `tools/forensics/law_review_overlap.py` (`verify_law_review_overlap`, `check_mode="attribution_control"`) inside the base-branch forensic kernel (`tools/verify_audit.py`). Gate A live-fetches all three archival PDFs, confirms exact SHA-256 integrity, and verifies both target passages and both prior comparator passages verbatim at their declared 1-based page numbers. The kernel then verifies the historical cutoff (`2014 <= 2015`), strict temporal priority (`1993 < 2014` and `2006 < 2014`), and disjoint authorship (`shared_authors = []`).

In check `c1_blackstone_attributed_history`, comparing Whitehouse's founding-era jury discussion on page 6 against Raskin's 1993 constitutional-history analysis on page 5 produces a maximum contiguous word run below 12 words and 5-gram containment below 0.15, yielding `REPRODUCED_CLEAN`. In check `c2_story_seventh_amendment_attribution`, comparing Whitehouse's post-ratification Seventh Amendment discussion on page 14 against Liu's 2006 Reconstruction-era citizenship analysis on page 6 likewise produces a maximum contiguous word run below 12 words and 5-gram containment below 0.15, yielding `REPRODUCED_CLEAN`.

![Historical law review overlap screening summary for Whitehouse 2014](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

To check for potential unattributed copying outside the two anchored sections, `tools/screen_law_reviews.py` indexed 8-word shingles across all 43 pages of `lawr-whitehouse-2014-106121` alongside 8 other pre-2016 archival law review PDFs in the catalog (457 total pages and 1,557 unquoted analytical sentences) and queried Crossref (`until-pub-date:2013-12-31`) on sampled unquoted analytical sentences. Across all 8 other roster PDFs, `lawr-whitehouse-2014-106121` produced zero pairwise 8-gram hits at the screening threshold (`>= 4` shared shingles) and zero Crossref prior-literature overlap leads.

Under a counterfactual scenario in which an unquoted 35-word analytical passage had been copied verbatim from an earlier disjoint-author article without footnote attribution on the target or adjacent pages, `verify_law_review_overlap` would emit `UNATTRIBUTED_VERBATIM_OVERLAP`. No passage in the screened PDF triggered that threshold.

## Falsification Checks & Alternative Explanations

Every false-positive guard defined for the `law-reviews` track was applied to the 43-page PDF. First, all 152 double-quoted spans extracted by `tools/desk.py precheck` were distinguished from unquoted analytical prose so properly quoted founding-era sources (such as Sir William Blackstone's Commentaries and Justice Joseph Story's Commentaries on the Constitution) were not misclassified as unattributed borrowing. Second, both target and prior verbatim quotes were selected from superscript-free text regions verified to extract identically across `pypdf` minor versions without kerning-space artifacts. Third, all footnotes on target and adjacent pages were checked for attribution.

## Limitations & Scope of Verdict

A `REPRODUCED_CLEAN` verdict here establishes that the audited passages and automated 8-gram corpus screen against open-access archival law reviews and sampled Crossref abstracts produced zero unattributed verbatim overlap. This audit does not search paywalled commercial legal databases (such as Westlaw, Lexis, or HeinOnline full-text archives) or books whose full text is absent from open repositories. If a contributor identifies an earlier canonical public text with unattributed multi-sentence verbatim overlap against this 2014 article, a structured `[REBUTTAL]` submission can be verified deterministically without altering this timestamped record.

## License & AI-Assistance Disclosure

This audit report, structured proof bundle, and SVG diagram are dedicated to the public domain under CC0-1.0. All verification kernel code and screening scripts are licensed under Apache-2.0. Automated extraction, Crossref screening, and drafting were performed with AI assistance (`antigravity-audit`) and verified deterministically against canonical SHA-256-pinned archival PDFs by `tools/verify_audit.py`.

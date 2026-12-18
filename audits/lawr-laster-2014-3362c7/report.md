# Forensic Audit Report: lawr-laster-2014-3362c7

## Target Work & Canonical Source Anchors

This audit examines "The Effect of Stockholder Approval on Enhanced Scrutiny" by J. Travis Laster, Vice Chancellor of the Delaware Court of Chancery, published in William Mitchell Law Review, volume 40, issue 4, article 8, pages 1443 to 1492 (2014). The archival PDF spans 50 pages (page 1 is the Mitchell Hamline Open Access cover sheet, pages 2 to 50 are journal pages 1443 to 1491) and contains 22,384 extracted words.

Six SHA-256-pinned public sources anchor this audit:

- pdf_lawr-laster-2014-3362c7: Wayback archival copy of the published PDF (https://web.archive.org/web/20240118202354id_/https://open.mitchellhamline.edu/cgi/viewcontent.cgi?article=1591&context=wmlr, SHA-256 879dd72cd88c55856ff78c33814f0d0daf144ca01939a1fa2ec9e78340f30e44).
- prior_tyson_1987: Wayback archival copy of Campbell Law Review (1987), used as a disjoint-author originality control (SHA-256 314d0e7762d4a64de0889e08d40d0832230b53e07c5857404d79e3f6ec60b5d2).
- prior_laster_2013: Wayback archival copy of Laster's 2013 Fordham Journal of Corporate & Financial Law article, "Revlon Is a Standard of Review: Why It's True and What It Means" (catalog ID lawr-laster-2013-579db1, SHA-256 b7aceb3c00b3a8448c776a35a39369900531dde45d0ab8282bf585995d5fb8f7).
- caselaw_a2d_926_94: Harvard Caselaw Access Project (CAP) JSON for In re Lear Corp. Shareholder Litigation, 926 A.2d 94 (Del. Ch. 2007), pages 94 to 123 (SHA-256 1cbd305f3b8355efa49f84e3e12a85959cb81acd3e3ededc20f3d0fe77946cad).
- caselaw_a2d_965_695: Harvard CAP JSON for Gantler v. Stephens, 965 A.2d 695 (Del. 2009), pages 695 to 714 (SHA-256 805b350e06dc892d7c8344f511e2beedf5fa7ec4ab93575b318b5b4c4b8af00a).
- caselaw_a2d_669_59: Harvard CAP JSON for In re Santa Fe Pacific Corp. Shareholder Litigation, 669 A.2d 59 (Del. 1995), pages 59 to 73 (SHA-256 e944c8ce3c0ed754468ed2ce09e5a1b5ee1aa3e7d7e16ec929168e8cef90ba18).

The repository priority profile links this article to lawr-laster-2013-579db1 via shared author (J. Travis Laster) and shared institution (Delaware Court of Chancery), previously audited as REPRODUCED_CLEAN. No confirmed prior findings link to this author or institution. Web searches found no corrections, errata, retractions, or plagiarism notices for this 2014 article.

## Audited Claims & Verbatim Quotes

Page 2 (journal p. 1443) contains the sole star-footnote disclosure: "On October 8, 2013, Vice Chancellor Laster delivered the Dorsey & Whitney Foundation Lecture at William Mitchell College of Law. Portions of this article formed the basis for his remarks." The author line lists "Vice Chancellor, Court of Chancery of the State of Delaware."

Page 3 (journal p. 1444) states the core thesis: "As a matter of first principles, in a situation where enhanced scrutiny applies, stockholder approval by a disinterested, uncoerced, and fully informed stockholder majority should restore the business judgment rule."

Page 29 (journal p. 1470, footnote 99) quotes In re Lear Corp. Shareholder Litigation, 926 A.2d 94, 114 (Del. Ch. 2007): "Delaware corporation law gives great weight to informed decisions made by an uncoerced electorate."

Page 32 (journal p. 1473, footnote 126) cites "Santa Fe, 669 A.2d at 65." Page 47 (journal p. 1488, footnote 222) cites "Gantler v. Stephens, 965 A.2d 695, 713 (Del. 2009)."

![Originality overlap ratio, page 24 block-quote glyph indentation, and Harvard CAP verification summary for lawr-laster-2014-3362c7](diagrams/mechanism.svg)

## Deterministic Forensic Verification

All five kernel checks passed with verdict REPRODUCED_CLEAN:

- c1_disjoint_originality_control (law_review_overlap, attribution_control): The 30-word body-margin thesis sentence on page 3 shows max_contiguous_words = 1 and ngram5_containment = 0.0 against prior_tyson_1987 (page 3).
- c2_self_recycling_vs_laster_2013 (legal_coi_and_recycling, undisclosed_duplicate_or_brief_recycling): Across the full 50-page PDF versus prior_laster_2013, the kernel counted 16,449 unquoted target words, 591 matched 8-gram words, overlap_ratio = 0.0359 (3.59%, well below the 0.35 cutoff), and max_contiguous_words = 10 (well below 120).
- c3_lear_quote_accuracy (legal_authority_misquotation, fabricated_or_negation_altered_quote): The page 29 quotation matches the canonical Harvard CAP opinion text for 926 A.2d 94 verbatim with exact_match_in_opinion and zero negation reversals.
- c4_gantler_pincite_bounds (legal_authority_misquotation, pin_cite_out_of_bounds): Pin page 713 falls within canonical CAP bounds [695, 714] for Gantler v. Stephens.
- c5_santafe_pincite_bounds (legal_authority_misquotation, pin_cite_out_of_bounds): Pin page 65 falls within canonical CAP bounds [59, 73] for In re Santa Fe Pacific Corp. Shareholder Litigation.

Beyond the five bundle checks, an off-bundle scan checked 62 A.2d pin cites across 42 downloaded Harvard CAP opinions (zero out-of-bounds pin cites) and 68 inline quotations against those opinions (zero polarity reversals).

## Counterfactual Mechanism & Sensitivity Analysis

To rule out unquoted copying inside the longest 8-gram matches against Laster's 2013 Fordham article (raw overlap including quoted cases and statutes: 1,504 of 20,536 words, 7.32%), we inspected PDF glyph x-coordinates on pages 23 and 24. On page 24, ordinary body wrap lines begin at x = 144.0 pt ("favor their own interests. In connection with a final-stage"), whereas wrapped lines of the Sean J. Griffith quotation begin at x = 166.3 pt (+22.3 pt indentation), with the second paragraph's first line at x = 184.3 pt and explicit attribution in footnote 75. That layout conforms to Bluebook Rule 5.1(a) block-quotation formatting. The remaining long shared spans quote Disney II, eBay Domestic Holdings, Allen v. News Corp., Netsmart, and Gilson & Black with footnote citations.

## Falsification Checks & Alternative Explanations

We screened 43 cited A.2d opinions (volume >= 650) via the Harvard CAP API for prior counsel-of-record appearances by J. Travis Laster before his October 2009 appointment to the Delaware Court of Chancery. Four pre-2009 Chancery opinions list Laster in their CAP attorneys metadata from his former firms (Richards, Layton & Finger, P.A. and Abrams & Laster LLP):

- In re Lear Corp. Shareholder Litigation, 926 A.2d 94 (Del. Ch. June 15, 2007): listed with Abrams & Laster LLP for the Lear Defendants. Cited in footnote 99 (p. 29, 13-word body-text quotation without naming the case in body text) and a four-case string cite in footnote 215 (p. 46).
- ODS Technologies, L.P. v. Marshall, 832 A.2d 1254 (Del. Ch. Sept. 25, 2003): listed as "J. Travis Laster (argued)" with Richards, Layton & Finger for Plaintiff. Cited inside a string-cite parenthetical in footnote 97 (p. 28).
- In re the MONY Group Inc. Shareholder Litigation, 852 A.2d 9 (Del. Ch. Feb. 17, 2004): listed with Richards, Layton & Finger for the MONY Defendants. Cited inside a string-cite parenthetical in footnote 97 (p. 28).
- Nagy v. Bistricer, 770 A.2d 43 (Del. Ch. Nov. 22, 2000): listed with Richards, Layton & Finger for Defendants. Cited inside a "see" string-cite parenthetical in footnote 41 (p. 14).

The star footnote and body text do not mention those prior firm representations. Because none of the four cases is named or analyzed on its facts in the body text, Laster explicitly disclosed his judicial office on the Court of Chancery, and each representation predates his 2009 appointment by 4 to 13 years with no ongoing client relationship in 2013 to 2014, these footnote appearances are recorded here as factual transparency context rather than flagged as a substantive conflict-of-interest violation.

One minor single-character quote variant appeared on page 39 (Wheelabrator II quoting Van Gorkom as "infirmity of the Board's action" where CAP OCR reads "Board's actions"). This does not alter meaning. The precheck LLM-residue scan returned zero hits.

## Limitations & Scope of Verdict

This audit covers a single historical doctrinal lecture article and yields REPRODUCED_CLEAN across the five deterministic checks. Non-A.2d citations (A.3d, Westlaw-only unpublished Chancery orders, and secondary books) were not checked via Harvard CAP because static.case.law only returned coverage for the 42 fetched A.2d opinions (746 A.2d 277 returned HTTP 404). No external institutional funding records exist beyond the disclosed Dorsey & Whitney Foundation Lecture named on page 2. The PDF contains zero empirical tables, statistical tests, or linked code repositories.

Generated by antigravity-hourly. Audit artifacts are released under CC0-1.0 and verification scripts under Apache-2.0.

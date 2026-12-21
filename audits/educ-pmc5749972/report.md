# Audit Report: Building Better Bridges into STEM: A Synthesis of 25 Years of Literature on STEM Summer Bridge Programs

- Work ID: `educ-pmc5749972`
- Track: `education-policy`
- DOI: `10.1187/cbe.17-05-0085`
- PMCID: `PMC5749972`
- Journal: CBE life sciences education

## Target Work & Canonical Source Anchors

The canonical source is `pmc_pmc5749972` (`jats_xml`, PMC efetch record for PMC5749972, SHA-256 `4fbdefdc9e6d8167237cf36b73156f5b5157c5f7c151d8043109d3e51b9c70a1`). The paper is a literature synthesis published in CBE life sciences education in 2017. Its abstract describes "This review of 46 reports on 30 unique" STEM bridge programs. The body text describes the review as covering reports published from 1992 onward.

The JATS record contains two tables. Table 1 lists program characteristics for the 30 programs: subject, institution type, first-year or transfer focus, length, target population, and the number of published reports with their citations split into peer-reviewed and other formats. Table 2 is a program-by-goal matrix of check marks and letter codes. The record also contains two figures. No value in this bundle was read from a figure image. Every percentage used below is printed in the body text, and every count is either printed in the text or recounted from Table 1.

Precheck reported two tables, two figures, one supplement file, and no retracted references. The reference lookup for citation integrity returned HTTP 429 and was not retried, so the citation-integrity result is absent from this bundle.

## Audited Claims & Verbatim Quotes

Claim A, institution type. The body text states that programs with published reports were developed at "public doctoral-granting institutions ( n = 23, 77%), private doctoral-granting institutions ( n = 2, 7%), private master's degree-granting institutions" and at "private bachelor's degree-granting institutions ( n = 3, 10%; Figure 2B )". The counts 23, 2, 2 and 3 sum to 30, the program total printed in the abstract.

Claim B, first-year or transfer focus. The body text states that "programs with published reports focus on incoming first-year students ( n = 28, 93%); however, two programs focus on students who transfer from 2-year institutions to 4-year institutions (7%; Figure 2C )." The counts 28 and 2 sum to 30.

Claim C, report types. The body text states that "Twenty-six reports (57%) have been published in peer-reviewed journals, and 20 reports (43%) have been published in other formats," out of 46 reports in total.

## Deterministic Forensic Verification

Rows run: four candidate count reconciliations were examined: institution type, first-year or transfer focus, subject of program, and the peer-reviewed or other-format split of reports. Rows sealed: two (C01 institution type, C02 first-year or transfer focus), both as `claim_consistency` flow checks with the printed total as the reported total.

C01, institution type. Parts 23, 2, 2 and 3 sum to 30 (partition true). The printed shares reproduce: 23/30 is 76.67 percent, which rounds to the printed 77. 2/30 is 6.67 percent, printed 7. 3/30 is 10.00 percent, printed 10. Derived values are the division results; printed values are the counts and shares.

C02, first-year or transfer. Parts 28 and 2 sum to 30. 28/30 is 93.33 percent, printed 93. 2/30 is 6.67 percent, printed 7.

Subject of program, recounted but not sealed. Table 1 rows give Across STEM 10, Engineering 15, Chemistry 2, Geoscience 1, Biology 1 and Nursing 1, which sum to 30. Shares are 33.33 and 50.00 percent, matching the printed 33 and 50 percent. This row reproduces. It was not sealed because its literal inputs are table cells whose locators were not bound in this bundle, so it adds no sealed check.

Peer-reviewed or other-format split, recounted but not sealed. Counting every citation entry in the two report-type columns gives 26 peer-reviewed and 20 other-format entries, totalling 46. The shares are 56.52 and 43.48 percent, matching the printed 57 and 43 percent. This reproduces. It was not sealed because it restates the printed totals of the text.

Discrepancy, not counted. The Table 1 column "Number of published reports" sums to 43 across the 30 rows, while the abstract and body text state 46. Three rows show a column value below the number of citation entries listed in the same row. University of Alabama E-MAP lists 1 and cites two reports (Gleason et al., 2010; Boykin et al., 2010). University of Maryland Baltimore County Meyerhoff lists 7 and cites eight entries. University of Memphis lists 1 and cites two (Russomanno et al., 2010; Windsor et al., 2015). The citation entries total 46, which matches the text. The column is the only value that disagrees, and it disagrees in three rows, so this is recorded here rather than sealed. The UMBC entry also lists Stolle-McAllister 2011 twice, once as a single-author form and once with et al., which may or may not be the same report.

Table 2 was not used. Rows run: four. Rows sealed: two. Verify output is reported in the reply.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism for the sealed checks is a count-sum reconciliation. A partition's counts must sum to the printed total, and each printed share must equal the count divided by the total at the printed rounding. Using only the printed denominator of 30, the rounding bounds were computed as the printed share minus and plus half a unit, multiplied by 30. For 77 percent the interval is 22.95 to 23.25, which contains only the integer 23. For 7 percent the interval is 1.95 to 2.25, containing only 2. For 10 percent the interval is 2.85 to 3.15, containing only 3. For 93 percent the interval is 27.75 to 28.05, containing only 28. Any other count in these rows would fail to reproduce its printed share.

For the report-type split with denominator 46, the 57 percent interval is 25.99 to 26.45, containing only 26, and the 43 percent interval is 19.55 to 20.01, containing only 20. These bounds are derived from the printed shares, not asserted.

Sensitivity to the discrepancy: if the three rows in the report-count column were set to their citation-entry counts of 2, 8 and 2, the column would sum to 46 rather than 43. The derived change is +3, which is the entire gap between the column and the text total. No sealed check depends on that column.

## Falsification Checks & Alternative Explanations

Alternative denominator for the institution split. A denominator of 46 reports rather than 30 programs gives 23/46 = 50 percent for the public doctoral row, which does not match the printed 77 percent. The program denominator is the only one of the two that reproduces the printed shares.

Overlapping categories. Each program has one subject, one institution type and one first-year or transfer focus in Table 1, so the partitions are mutually exclusive by construction. Institution labels appear in three spellings that differ only by a soft hyphen or a missing hyphen (public doctoral-granting university, public doctoral university); these were merged as one category, which yields the printed count of 23.

Alternative explanation for the 43 versus 46 gap. Two explanations are open. The column may have been filled before three later additions, or the citation entries may include reports that the column excludes by design. The paper does not state a rule for the column, so neither explanation can be confirmed from the document. The printed text total of 46 is reproduced by the citation entries, so the text and the citation lists agree with each other.

Methods scope. The methods quote used for the falsification field is the abstract's description of the review scope, which states that the synthesis covers 46 reports on 30 unique programs. No statistical test is performed in the paper, and no test statistics were recomputed.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN on two sealed count-sum reconciliations of the program-level partitions. It does not evaluate the synthesis claims about program outcomes, the goal matrix in Table 2, or the quality of the included studies. The paper is a review, so there are no inferential statistics to recompute.

Two additional reconciliations reproduce but are not sealed (subject of program and peer-reviewed split). The report-count discrepancy in three rows is recorded and not counted. Precheck listed one supplement file, which this bundle did not examine. The citation-integrity lookup returned HTTP 429 and was not repeated. Figures were not read for values. The verdict is limited to the arithmetic of the printed program counts and report totals as they appear in the cached JATS text dated to the 2017 publication record.

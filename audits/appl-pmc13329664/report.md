# Audit Report: An evaluation of the US public-private Combating Antibiotic-Resistant Bacteria Accelerator (CARB-X) initiative.

- Work ID: `appl-pmc13329664`
- Track: `applied-econ`
- DOI: `10.1093/haschl/qxag143`
- PMCID: `PMC13329664`
- Journal: Health Affairs Scholar

## Target Work & Canonical Source Anchors

The target is an applied-economics evaluation of the CARB-X (Combating Antibiotic-Resistant Bacteria Accelerator) initiative by Conti, Alexander and Evans. The canonical source is the JATS XML record from NCBI PMC, `pmc_pmc13329664` (`jats_xml`), at `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13329664&retmode=xml`, with SHA-256 `5569417596d75bcbb2e35c6d0d2343f1c817abc7aa14bf54e83687792a638b93`. The precheck metadata records received 2026-02-06, accepted 2026-05-12 and published 2026-07-02. No editor is recorded, no funding group was extracted, and no newer published version or linked preprint was found.

The study is a quasi-experimental comparison of long-form applications to CARB-X from 2016 through 2019, with outcomes evaluated through February 2024. The text reports 136 long-form applicants, of whom 77 were funded and 59 were not. Seventeen applications, 9 funded and 8 nonfunded, were scored by a group system rather than individual reviewer scores and are excluded from the scored analyses. The article contains four tables and no figures. The source snapshot lists a supplementary archive (`qxag143_supplementary_data.zip`), which was not opened and is not used for any check in this bundle.

## Audited Claims & Verbatim Quotes

The audited claims are the printed counts and percentages in the baseline table (Table 1) and the funding-score table (Table 2). The results text states the group split: "Of the 136 long-form applications, 77 were funded and 59 were not funded (Table 1)." The methods text states the exclusion: "17 projects were evaluated under a different scoring system" and these projects were excluded from analyses.

Six partitions of the 136 long-form applicants were audited from Table 1: priority category (urgent, serious, concerning, watch list), WHO category (critical, high, medium), treatment modality (therapeutic, preventative), funding round (rounds 1 to 6 and 8), initial development phase (hit-to-lead, lead development, preclinical or IND-enabling, phase 1), and applicant type (private firm, not-for-profit, public-private partnership). One reconciliation was audited from Table 2, the funding-score table with n = 119. Each row was located with `desk.py quote`, and each check's `source_locator` holds the verbatim table text. For example, the Table 1 priority row reads "Urgent | 102 (75) | 61 (79.2) | 41 (69.5)".

Table 3 (patent, phase, operational and active outcomes) and Table 4 (odds ratios) are discussed below but were not sealed, because Table 3 prints only the "yes" counts and Table 4 prints only odds ratios and intervals.

## Deterministic Forensic Verification

Seven checks use the `contingency` kernel. Each check passes a rectangular count matrix, the printed row totals, the printed column totals, and the printed percentages with their numerators and denominators at one decimal. The kernel verifies that the matrix margins equal the printed totals and that each printed percentage equals the count divided by the stated denominator, within rounding. All seven checks returned REPRODUCED_CLEAN with no anomaly, covering 75 printed percentage cells in total.

The results for each check, with printed values and derived totals, are as follows. Priority: rows 102, 29, 5 and 0 sum to 136 (printed); funded columns 61, 14, 2 and 0 sum to 77 and nonfunded columns 41, 15, 3 and 0 sum to 59. WHO: rows 108, 17 and 1 sum to 126; funded 62, 10 and 0 sum to 72; nonfunded 46, 7 and 1 sum to 54. Treatment: rows 116 and 20 sum to 136; funded 68 and 9 sum to 77; nonfunded 48 and 11 sum to 59. Funding round: rows 31, 21, 14, 37, 15, 13 and 5 sum to 136; funded 18, 14, 10, 16, 9, 6 and 4 sum to 77; nonfunded 13, 7, 4, 21, 6, 7 and 1 sum to 59. Initial phase: rows 37, 49, 44 and 6 sum to 136; funded 20, 34, 21 and 2 sum to 77; nonfunded 17, 15, 23 and 4 sum to 59. Applicant type: rows 125, 8 and 3 sum to 136; funded 73, 4 and 0 sum to 77; nonfunded 52, 4 and 3 sum to 59. Table 2: score-row totals 12, 12, 13, 26, 28 and 28 sum to 119 (printed n); funded counts 0, 2, 5, 15, 21 and 25 sum to 68.

The Table 2 check also carries a cross-table reconciliation. The funded total of 68 equals the Table 1 funded count of 77 less the 9 group-scored funded applications (Table 2 footnote a). The nonfunded total of 51 equals 59 less 8. The two column totals passed to the kernel, 68 and 51, are therefore derived from Table 1 and its footnotes, not printed in Table 2. Both reconcile exactly.

The percentage reproduction is strong. The largest absolute difference between the exact percentage and the printed one-decimal value across the 75 cells is 0.047 percentage points, which is inside the half-unit of 0.05 for one-decimal values.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism diagram shows the three stages used for every check: the printed partition, the margin and percentage recomputation, and the verdict. Because all seven checks reproduce, no counterfactual value is needed for the verdict.

The sensitivity threshold follows from the kernel tolerance. For one-decimal percentages the half-unit is 0.05, so a printed percentage would be flagged only when the exact value and the printed value differ by more than 0.10. The largest difference among the 75 cells is 0.047, so no cell approaches that threshold. For count margins the kernel requires exact equality, so any single changed count would flag its margin.

The one place where a count does not reconcile is the reviewer-score block of Table 1. The printed denominators are 28 for all applicants, 25 for funded and 12 for nonfunded, so the two group denominators sum to 37, not 28. Using the printed group means, the weighted mean with denominators 25 and 12 is 68.76, while the printed all-applicant mean is 64.6. If the funded denominator were 16, the weighted mean with 16 and 12 would be 64.57, which rounds to the printed 64.6 and the total would be 28. That single-cell change would reconcile the block, but 16 is not printed anywhere in the article, so I did not substitute it.

Table 4 odds ratios were checked by hand, not sealed. For the funding row the log-scale midpoint of each printed interval was computed and compared with the printed odds ratio, using the endpoint rounding of 0.0005 to bound the result. For advance in phase the printed 4.682 lies inside the bounds 4.6818 to 4.6834 computed from the printed endpoints 1.654 and 13.257. Each of the six finite-interval funding-row odds ratios falls inside its own endpoint-rounding bounds.

## Falsification Checks & Alternative Explanations

The first alternative is that the Table 1 blocks use different denominators than the printed group sizes. The sealed checks use the printed group sizes of 77 and 59 and the printed totals of 136. Every block reconciles on those denominators, so no alternative denominator is needed to make them reconcile.

The second alternative concerns the exclusions. Table 2 excludes 17 group-scored applications, which Table 1 footnote e also excludes, and Table 1 footnote d excludes funding round 7. The funded and nonfunded totals in Table 2 reconcile to Table 1 only after removing the 9 funded and 8 nonfunded group-scored applications, which is the disclosed exclusion. The reconciliation therefore does not depend on an undisclosed exclusion.

The third alternative concerns unique-applicant counts. Table 1 reports 63 unique funded applicants and 54 unique nonfunded applicants, which sum to 117, against 105 unique applicants overall. The unique counts are not additive across groups, and the difference equals 12 firms that appear in both groups under the union of 105. The article does not state this overlap, but it does not contradict any printed value, so it was not counted as a discrepancy.

Several other printed statements did not match the tables or the methods. They were recorded and not counted, because each is a single printed value or wording issue, or because the significance decision is unchanged.

First, the reviewer-score block described above has denominators that do not reconcile with the printed all-applicant total, and this is treated as a single-cell mismatch rather than a finding.

Second, the Results text gives 37% of projects in lead development, while Table 1 prints 36.0% for 49 of 136. The exact value is 36.03%. This is a single printed value and was not counted.

Third, the Results text describes 69% of firms as small. Table 1 reports 94 (69.1%) using the denominator 136 applications, not the 105 unique firms. This is a unit-of-analysis wording issue.

Fourth, the Methods state the sample is winsorized at 90%, while the Results state a 60% winsorized sample was also run without tabulated output. The two levels are both stated, so the report is not internally contradictory, but the 90% level is the only one whose results are reported.

Fifth, the Methods state that statistical tests were one-sided, while Table 4 reports 95% two-sided intervals. The only significance claim, the advance-in-phase odds ratio, has an interval that excludes 1 on both sides, so the decision is unchanged under either reading.

Sixth, Table 3 footnote c excludes 6 clinical-stage applicants, giving a denominator of 130 for the clinical-trial row, while the column header prints n = 136. The footnote discloses the exclusion, so this is recorded, not counted. Table 3 was not sealed because the "no" cells of each yes-no table are not printed.

## Limitations & Scope of Verdict

The verdict covers the internal arithmetic of the printed counts and percentages in Table 1 and Table 2. Seven substantive checks reproduced, which meets the two-check minimum for REPRODUCED_CLEAN. The verdict does not evaluate the study design, the quasi-experimental identification, the use of winsorization, the logit specification, the funding-score construction, or the causal language in the Discussion.

The regression estimates in Table 4 were not sealed. The composite-outcome and funding-score entries with infinite upper bounds, and the quasi-separated composite row, cannot be recomputed from printed quantities. The Table 3 outcomes were not sealed because only the "yes" counts are printed. The supplementary archive, which the text cites for Tables S1 to S3, was not opened, so no check relies on it.

Several wording issues in the Abstract and Discussion were noted but not counted, such as describing the advance-in-phase outcome as advancement "in the clinical development phase". Those are interpretive and outside the arithmetic scope of this audit.

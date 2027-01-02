# Primary results of long-term outcomes in the MOMENTUM 3 pivotal trial and continued access protocol study phase

## Target Work & Canonical Source Anchors

The target is a 2021 report in the European Journal of Heart Failure on 2,200 HeartMate 3 left ventricular assist device implants (DOI 10.1002/ejhf.2211; PubMed Central PMC8453814). It compares a 515-patient pivotal trial cohort with a 1,685-patient continued access protocol (CAP) cohort. The canonical source is the PMC JATS full-text XML. Every number in this bundle comes from Table 1 (baseline characteristics), Table 2 (adverse events) or the running text of the Results section, as printed in that XML. The two table bodies are present in the XML, and the cohort sizes are printed in their column headers as n = 515 and n = 1685.

Figures 1 to 4 are images. No value was read off a figure, so every Kaplan-Meier, hazard or burden value that appears below as a figure reference is marked as untested. The supplementary material (Figures S2 to S6, Table S1) was not retrieved for this audit and was not used.

## Audited Claims & Verbatim Quotes

The claims tested are the Table 1 rows for race (Caucasian), intended use (destination therapy, bridge to transplant, bridge to candidacy, bridge to recovery and rescue therapy), and the 20 baseline rows that carry a percentage, including the four INTERMACS profile rows. The Table 1 footnote reads, in part, "P-values from Chi-square or Fisher's exact test for categorical variable comparisons and t-test for continuous variable comparisons." The verbatim quote used for the test identification is "Fisher's exact test for categorical variable comparisons".

The Caucasian row is quoted as "Caucasian 341 (66.2%) 1135 (67.4%) 0.60". The intended-use rows are quoted one per line, for example "Destination therapy 317 (61.6%) 1274 (75.6%)" and "Bridge to transplant 112 (21.7%) 173 (10.3%)". The column header is quoted as "Pivotal cohort ( n = 515) CAP cohort ( n = 1685)". The 19 Table 2 rows are each quoted in the same form, for example "Requiring RVAD 21 (4.1%) 125 (7.4%)" and "Any major infection 300 (58.3%) 968 (57.4%)". Each quote was extracted from the cached XML and matched to its table-wrap element.

The text claims checked against the tables were the gastrointestinal bleeding rate ratio 1.07 (0.93-1.24), P = 0.33; the events-requiring-surgery rate ratio 1.16 (0.88-1.55), P = 0.29; the RVAD rate ratio 1.68 (1.06-2.68), P = 0.028; the suspected pump thrombosis rate of 1.1%; the IABP rates of 16.7% and 12.4%; the destination therapy rates of 75.6% and 61.6%; the profile 1 rates of 4.1% and 2.1%; and the outflow graft twist counts of 8 (1.6%) and 30 (1.8%). All of these match the tables.

## Deterministic Forensic Verification

Seven checks are sealed. Four are findings (the Caucasian row and INTERMACS profiles 1, 2 and 3). Three reproduce (intended use, the Table 2 percentages, and INTERMACS profiles 4-7).

chk-1-caucasian-p (contingency, FINDING). The printed Caucasian counts give a 2 x 2 table of 341 and 1,135 Caucasian patients against non-Caucasian counts of 174 and 550. The non-Caucasian counts are derived as the printed cohort n minus the Caucasian count. The printed P value is 0.60. The recomputed values are 0.628 (Pearson chi-square, uncorrected), 0.667 (Yates-corrected), 0.629 (likelihood-ratio) and 0.630 (two-sided Fisher exact). The footnote names chi-square and Fisher tests, and both give about 0.63. The kernel verdict is CONTINGENCY_MARGIN_IMPOSSIBILITY, with the p-value mismatch recorded and no decision flip. The printed percentages of 66.2% and 67.4% reproduce from 341/515 and 1135/1685.

chk-2-intended-use-partition (contingency, reproduced). The five intended-use rows sum to 515 in the pivotal cohort (317 + 112 + 86 + 0 + 0) and to 1,685 in the CAP cohort (1274 + 173 + 233 + 4 + 1). Both sums equal the printed cohort n. All ten printed percentages reproduce at their printed decimals. Of these, 0% and 0.2% and 0.1% are printed at zero or one decimal as shown in the source.

chk-3-table2-percentages (contingency, reproduced). Nineteen adverse-event rows were each checked against the pivotal n of 515 and the CAP n of 1685. All 38 printed percentages reproduce at one decimal. The EPPY columns were not used because no patient-year denominators are printed. Rows in Table 2 overlap, so no totals or P values were tested in this check.

Dry runs that were not sealed. Eleven Table 1 binary rows that carry their own P value were run through the kernel. Ten reproduce (Male sex 0.99, Ischaemic 0.21, bridge to recovery 0.58 by Fisher, rescue 1.00 by Fisher, IABP 0.019, diabetes 0.08, prior stroke 0.12, bridge to candidacy 0.11, inotropes 0.45, CABG 0.68). The Caucasian row is the eleventh and is sealed above; the four INTERMACS rows are sealed separately below. Table 2 contains 19 rate ratios with CI and P values. All 19 are consistent under the log-ratio midpoint check with the printed P values. Ten text ratios and hazard ratios (composite 0.87, overall survival 0.84, DT 0.89, BTT 0.70, profile 3 versus 1-2 0.77, net burden 0.93, non-haemocompatibility 0.88, readmission 0.90, and the two transplant-adjusted ratios) are likewise consistent. None of these is sealed as a separate check.

chk-4, chk-5 and chk-6 (contingency, FINDING) and chk-7 (contingency, reproduced). These are the INTERMACS rows, tested on the printed cohort sizes of 515 and 1,685. Profile 1: both percentages reproduce, and the chi-square P is 0.0377 against the printed 0.036. Profile 2: 156/515 is 30.29% (printed 30.4%), 517/1685 is 30.68% (printed 31.0%), and P is 0.866 (printed 0.79). Profile 3: 272/515 is 52.82% (printed 52.9%), 843/1685 is 50.03% (printed 50.5%), and P is 0.268 (printed 0.33). Profiles 4-7: 14.6%, 14.3% and P = 0.88 all reproduce.

Table 1 percentages were checked for all 40 printed cohort percentages across 20 rows. Thirty-six reproduce on the printed cohort n. The four that do not are the profile 2 and 3 pairs sealed above.

Continuous rows. Fourteen rows report mean and SD for each cohort with a P value. No t statistic is printed, so no nhst check can bind. Over every rounding of the printed means and SDs, the recomputed Student and Welch P values span a range that contains each printed P value. The span for age, for example, runs from about 0.19 to 0.34 (Student) against a printed 0.22. These rows are listed as unsealed.

## Counterfactual Mechanism & Sensitivity Analysis

The mechanism diagram (diagrams/mechanism.svg) shows the Caucasian-row finding as a path from the printed counts to the two named tests and the printed value. The test results do not depend on the choice between chi-square and Fisher: both give 0.63 at two decimals, and the likelihood-ratio form gives 0.63 as well. The printed value of 0.60 would require a different test or a different table, and neither is printed. One unprinted circumstance would also give it: if race were unknown for two CAP patients, 1,135 of 1,683 still prints as 67.4% and the chi-square P is 0.604. The paper prints no missing-race count, so this cannot be confirmed. The conclusion is unchanged in every case, because all values exceed 0.05.

The INTERMACS block is the second sensitivity case. The four profile counts sum to 514 (pivotal) and 1,670 (CAP). On those sums the profile 1, 2 and 3 percentages and P values all reproduce (P = 0.0356, 0.7941 and 0.3334). The profile 4-7 entries do not: 241/1670 is 14.4% with P = 0.93, against the printed 14.3% and 0.88, which fit 1,685. The printed 31.0% needs a CAP denominator between 1,666 and 1,670, and the printed 14.3% needs one between 1,680 and 1,691, so no single CAP denominator reproduces the block.

## Falsification Checks & Alternative Explanations

For the sealed finding, the falsification fields were completed. The table footnote was checked. The footnote quote used is "Fisher's exact test for categorical variable comparisons". No missing-race count is printed. A missing-data explanation (two CAP patients of unknown race) fits the printed percentage and P value but is not stated in the paper. Alternative explanations tested were the uncorrected and corrected chi-square, the likelihood-ratio form and the two-sided Fisher exact test. A typographical error in the printed P value remains possible and cannot be ruled out from the source.

For the reproduced checks, the methods quote used is "Adverse event rates are presented as the percentage of patients". Table 1 intended-use rows were tested as a partition, and the results agree with the cohort totals, so no sub-denominator explanation is needed. Table 2 rows were tested against the printed cohort n values, which reproduce every percentage.

For the INTERMACS rows, the main alternative is missing profile data (1 pivotal and 15 CAP patients). It reproduces profiles 1 to 3, but the paper prints no missing count, and it does not reproduce profiles 4-7. The sealed checks therefore state only that the printed values do not follow from the printed cohort sizes. The block sums themselves (514 and 1,670) are unsealed, because the paper prints no missing count, block total or completeness statement for the profile variable. For the continuous rows, the test variant (Student or Welch) is not stated, and the rounding bounds contain every printed P value, so they are not findings.

## Limitations & Scope of Verdict

The verdict covers the printed Table 1 and Table 2 values and the running text cited above. It does not cover the Kaplan-Meier curves in Figures 1 to 3, the cumulative outcome curves in the supplement, the EPPY values, the transplant-adjusted rates beyond the text figures quoted, or the two-year survival analysis. The supplementary tables were not retrieved. The kernel's CI-based P-value tolerance accepts rounding in the confidence limits, so those rows were read as consistent rather than exact. The sealed mismatches are measured against the cohort sizes printed in the Table 1 header. Small unreported missing counts could account for most of them. None changes a significance decision under the chi-square test, and the headline impact is recorded as not affecting the headline results.

![Mechanism of the Caucasian-row finding](diagrams/mechanism.svg)

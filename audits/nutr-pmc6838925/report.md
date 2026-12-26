# Audit Report: School-based human papillomavirus vaccination program for increasing vaccine uptake in an underserved area in Texas.

- Work ID: `nutr-pmc6838925`
- Track: `nutrition-epi`
- DOI: `10.1016/j.pvr.2019.100189`
- PMCID: `PMC6838925`
- Journal: Papillomavirus research (Amsterdam, Netherlands)

## Target Work & Canonical Source Anchors

The audited article is a brief report of a quasi-experimental comparison of HPV vaccine initiation and completion. One middle school received onsite school vaccination events plus community education, and two middle schools received community education only. The cohort is 2307 students enrolled in August 2016 and followed to April 2018: 885 at the intervention school and 1422 at the comparison schools. The canonical source is the PMC JATS XML, `pmc_pmc6838925`, with SHA-256 `83aacfc25247fbf31740731d1ec67bef24746028dc79e2a55c72c76651c0edf3`.

The bundle covers the following printed material. Table 1 has 16 sex-specific rows of counts and percentages, with eligible denominators printed in its footnote (429 males and 456 females at the intervention school; 757 males and 665 females at the comparison schools). Table 2 has six adjusted odds ratios with 95% confidence intervals and p values. Appendix Table 3 gives at-school and outside counts for newly vaccinated students in three periods and an overall row. The eight overall percentages printed in the abstract and Results text were tested against the sex rows of Table 1. Figure 1 is an image; it was not retrieved, and its rates are not printed in any table, so it was not tested. The multimedia supplement was not retrieved. Appendix Tables 1 and 2 are present in the source as printed means, standard deviations and t-test p values; they were read but are not tested by a kernel mode.

![Mechanism diagram](diagrams/mechanism.svg)

## Audited Claims & Verbatim Quotes

Claims tested: (1) each Table 1 percentage against its printed count and its eligible denominator; (2) each Table 1 row p value against the printed counts; (3) the sex-composition sentence in the Results (female share 51.53% and 46.77%, p = .03); (4) the eight overall percentages in the abstract and Results against the sex rows; (5) each Table 2 odds ratio against its printed confidence interval and p value; (6) each Appendix Table 3 percentage against its printed counts. The verbatim source quotes that bind each number are stored in the check records. The footnote that prints the eligible denominators reads that the intervention school had "429 males and 456 females" and that the comparison schools had "757 males and 665 females". The abstract prints the baseline completion pair "20.00% and 8.70% vs 28.97% and 14.56%".

## Deterministic Forensic Verification

Rows run: 34 checks in total. Table 1 percentages: one check covering all 16 printed rows (32 cells). Table 1 row p values: 16 rows carry a printed p; 15 are sealed as one check each, and one is listed as unsealed below. Sex composition: two checks (percentages and p). Overall percentages: eight weighted-mean checks. Table 2: six odds-ratio checks. Appendix Table 3: two checks (three period rows with row and column totals, and the overall row). Of the 34 sealed checks, 33 reproduce and one does not.

All 32 Table 1 cell percentages equal the exact quotient rounded to the printed decimals. For example, 82/429 = 19.11%, 197/757 = 26.02%, 139/456 = 30.48%, and 170/665 = 25.56%. The female comparison baseline completion prints one decimal (19.1%), and 127/665 = 19.10% reproduces at that precision.

The failing check concerns the intervention school at baseline. Its male and female completion counts are 39 of 429 (9.09%) and 39 of 456 (8.55%). Both rows reproduce exactly. Together they give 78 of 885 students, or 8.81% (computed 78/885 = 8.8136%). The weighted mean of the two printed subgroup percentages is 8.812%. The abstract and Results text print 8.70%. Each printed subgroup percentage can move by up to 0.005 at its printed precision, which moves the weighted mean only within 8.807% to 8.817%. The printed 8.70% lies outside that interval by at least 0.10 points, against a rounding tolerance of 0.01. The check is sealed as FINDING_CONFIRMED with severity tier 2 (table arithmetic).

The other seven overall values reproduce within the rounding tolerance. For example, the comparison baseline initiation 28.97% recomputes to 28.971%, and the intervention 4/25/2018 completion 28.36% recomputes to 28.362%.

## Counterfactual Mechanism & Sensitivity Analysis

The diagram above shows the failing comparison. The two sex rows are each self-consistent with their printed percentages, so the one-student gap does not originate in either row. The printed 8.70% is what 77 of 885 students gives (77/885 = 8.7006%). The paper does not print a count of 77 for this cell. The only alternative denominator in the paper is 885, and no other printed n is used for this value. The only other denominator that reproduces 8.70% from 78 students is 897 (78/897 = 8.6957%), and 897 is not printed anywhere in the paper, so it is not offered as an explanation. An unweighted average of the two printed subgroup percentages (8.82%) is another benign averaging scheme; it also differs from 8.70% by more than the rounding tolerance, so it does not explain the printed value.

Sensitivity of the headline: the baseline values are the starting point of the comparison. Using 8.81% or 8.70% changes the baseline gap against the comparison completion (14.56%) only from 5.75 to 5.86 percentage points. The post-intervention completion comparison (28.36% against 20.53%) is computed from printed rows that reproduce, and it is not affected. The headline impact is therefore recorded as does_not_affect_headline.

## Falsification Checks & Alternative Explanations

Automated lead screening listed 16 count and percentage pairs in the female rows of Table 1 as misaligned with a male denominator (429 or 757). Those leads came from pairing the female rows with the male denominator. Against the female eligible denominators in the footnote (456 and 665), all 16 female cells reproduce. Those leads are resolved as pairing artifacts and are not findings.

Sibling splits: Table 1 has one split variable, sex. Each of the eight overall percentages was tested against the two sex rows; seven reproduce and one does not, as stated above.

Row p values: 15 of the 16 printed row p values reproduce with the Pearson chi-square (uncorrected), each to its printed decimals, and each is sealed separately. The sex-composition p value (printed .03) reproduces at .026 (Pearson) and .029 (Yates).

Unsealed row: males, completion, 8/23/2017, printed p = .14. From the printed counts (82 of 429 against 119 of 757), the Pearson p is 0.134, the Yates p is 0.157, the Fisher exact p is 0.147, and the likelihood-ratio p is 0.137. The Methods say that proportions were compared "using chi-square tests" and also that rates "were compared using t-tests", without naming a variant or saying which test each table cell uses. A t-test with unequal variances gives 0.143. Because the likelihood-ratio form and that t-test both round to the printed .14, this row is listed as unsealed under the rule for unnamed variants, with both values given. All five forms exceed .05, so the decision is unchanged.

Table 2 odds ratios: the geometric midpoint of each printed confidence interval agrees with the printed odds ratio at two decimals. For the intervention newly initiated row, the midpoint is 3.637 at the printed limits and ranges from 3.632 to 3.643 over the rounding bounds of the limits; that range overlaps the rounding interval of the printed 3.63 (3.625 to 3.635), so the row is consistent. Each printed p also agrees with the decision implied by its interval (the intervals that exclude 1 carry p values below .05). The six odds-ratio checks are sealed. For the female newly initiated row (1.17, 0.95 to 1.45, p = .14), the Wald p from the printed limits is 0.146; across the rounding bounds of the three printed values, the p ranges from 0.127 to 0.165. The printed .14 is inside that range, so it is not a deterministic discrepancy.

Appendix Table 3 counts: the three period rows and the overall row reproduce exactly. The paper's column is labeled "Number of Students", but the counts equal the sums of the initiation and completion increases in Table 1 (intervention school: 245 + 109 = 354 for baseline to 8/23/2017; 28 + 10 = 38; 25 + 54 = 79; total 471). This means the counts appear to be event counts, so a student who both initiated and completed within one period would be counted once for each event. The paper does not state the definition, so this is recorded as an unsealed definitional question.

## Limitations & Scope of Verdict

The verdict is limited to the printed tables, the abstract and Results text, and the printed p values in the JATS source. Figure 1 was not retrieved, and its overall rates and confidence intervals were not tested. The multimedia supplement was not retrieved.

Several text statements do not match the printed tables, and they are recorded here rather than sealed, because they are verbal claims rather than kernel-testable numbers. The Discussion says the intervention school's initiation and completion rates "almost doubled" to 53.67% and 28.36%. The computed ratios are 2.68 for initiation (53.67/20.00) and 3.26 for completion (28.36/8.70). The Results say that "similar results were observed for the completion rates" for both sexes. The printed female completion p value at 4/25/2018 is .07 (25.56% vs 30.48%), which is not significant at .05, while the male completion p value is below .001. The abstract says students from the intervention school were "over 3.6-times more likely" to newly initiate or complete; the reported quantities are odds ratios (3.63 and 3.82), not relative risks.

Appendix Table 1 reports comparison-school means, standard deviations and t-test p values; no t statistic is printed and the t-test variant is not stated, so those p values were not tested. The Appendix Table 2 means and standard deviations for the change in newly vaccinated students were recomputed from the Table 1 counts at printed precision (for example 298 of 885 gives 0.34, with SD 0.47); no kernel mode accepts sums of binary changes, so they are reported here and not sealed.

The verdict does not evaluate the program's effect beyond these printed comparisons, and it does not assess the adjustment model beyond the printed odds ratios.

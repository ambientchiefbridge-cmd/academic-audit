# Audit Report: Tai Chi Chuan teaching on alleviating mental fatigue among college students: insights from ERPs

- Work ID: `educ-pmc12015612`
- Track: `education-policy`
- DOI: `10.3389/fpsyg.2025.1561888`
- PMCID: `PMC12015612`
- Journal: Frontiers in Psychology (2025)

## Target Work & Canonical Source Anchors

- `pmc_pmc12015612` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12015612&retmode=xml` (cached full text, JATS XML)

The study randomly assigned 52 healthy college students to a tai chi chuan group (TCC, n = 18), an aerobic exercise group (AE, n = 17) or a sitting control group (CON, n = 17). Mental fatigue was induced with a Stroop task, followed by a 20-minute intervention. Reaction time, a visual analog scale (VAS) of fatigue and EEG event-related potentials were measured at three time points (Pre, Post-0 and Post-20). The Methods state that demographic data were analysed by one-way ANOVA, and that VAS, reaction times and ERP measures were analysed by 3 x 3 two-way repeated measures ANOVA with Tukey-corrected post-hoc comparisons. The cached source has no supplementary file. Figures were not read; they are image files and no statistics were taken from them.

## Audited Claims & Verbatim Quotes

The audit covered the nine printed rows of Table 1, the 19 F tests with degrees of freedom and p values in the results text, the partial eta-squared values printed with those F tests, and the post-hoc t and p values in the results text. Table 2 lists protocol parameters and contains no counts or statistics. The abstract prints no test statistics.

The results text reports that the TCC group showed a time effect on reaction time, F (2, 34) = 20.53, p < 0.0001; this is the primary result sealed here. The text also reports that no group effect was present on the NoGo-P3 amplitude at Cz (F (2, 49) = 0.08017, p = 0.9231) and that the group effect on VAS was significant at Post-20 (F (2, 49) = 13.73, p < 0.0001). Each quoted F test was checked against its printed degrees of freedom and p value. The quotes were taken from the cached XML and are listed as check locators in the proof.

## Deterministic Forensic Verification

Sample sizes. The group sizes 18, 17 and 17 sum to 52, the printed total. The error degrees of freedom follow from these sizes and the design: one-way ANOVA with three groups gives 2 and 49 df (derived); the mixed design gives 98 df for within-subject time and interaction effects (derived: 49 x 2); the within-group tests give 34 df for TCC (17 x 2) and 32 df for AE and CON (16 x 2) (derived). All printed degrees of freedom agree with these values.

Table 1 one-way ANOVA rows. Eight continuous rows report F with 2 and 49 df. Recomputed from the printed F, p p-values are: body mass 0.6818 (printed 0.681), education 0.3272 (printed 0.327) and TCC practice frequency 0.6266 (printed 0.626). These three rows were sealed as passing nhst checks. Five rows miss the printed p by 0.0008 to 0.0012, which is more than the half-unit tolerance of the three-decimal p: age 0.3078 (printed 0.307), height 0.6672 (printed 0.666), BMI 0.3738 (printed 0.373), duration 0.3678 (printed 0.367) and VAS 0.8551 (printed 0.854). The rounding bounds of the printed F (half a unit in the third decimal) give ranges of 0.3077 to 0.3080, 0.6669 to 0.6675, 0.3736 to 0.3740, 0.3676 to 0.3679 and 0.8547 to 0.8556. Each printed p lies outside its range. All five were sealed as findings.

Table 1 sex row. The counts are TCC 10 male and 8 female, AE 9 and 8, CON 9 and 8. The column is headed "F/x2" and the printed statistic is 0.028 with p = 0.986. Pearson chi-square on these counts gives chi2 = 0.0324, df 2, p = 0.9839 (derived). The likelihood-ratio form gives the same statistic and p. The exact test by enumeration gives p = 1.000 (derived). The printed p equals the chi-square survival at the printed statistic 0.028, which is 0.9861 (derived), so the printed p agrees with the printed statistic but not with the printed counts. A search of single-cell changes of plus or minus one or two, keeping the row totals fixed, found no table giving p = 0.986 at three decimals. The row was sealed as a finding.

Results-text F tests. All 19 F tests with printed df and p were recomputed. Every printed p matches its recomputed value at the printed precision (derived). Ten passing tests were sealed: RT time by group interaction (F (4, 98) = 1.069, derived p 0.376069); RT group effect (F (2, 49) = 1.036, derived p 0.362513, inside the rounding bounds of F); RT time effect for TCC (F (2, 34) = 20.53, derived p 1.42e-6); RT time effect for CON (F (2, 32) = 5.053, derived p 0.012385); NoGo-P3 time effect at Cz (F (2, 98) = 13.38, derived p 7.3e-6); NoGo-P3 group effect at Cz (F (2, 49) = 0.08017, derived p 0.92308); NoGo-P3 interaction at Cz (F (4, 98) = 1.486, derived p 0.212287); NoGo-P3 time effect for CON (F (2, 32) = 7.195, derived p 0.0026279); NoGo-N2 amplitude time effect (F (2, 98) = 9.471, derived p 0.0001736); and NoGo-N2 latency interaction (F (4, 98) = 2.586, derived p 0.0415768). The other nine tests reproduce their p values and were not sealed. Each test is a within-subject or between-subject F with integer degrees of freedom. The sphericity question did not arise, because no within-subject p failed.

Partial eta-squared. Nineteen printed partial eta-squared values accompany F tests. For each, the value equals df1 x F divided by (df1 x F + df2) when the printed F and df are used (derived). Eleven match at the printed precision. Eight do not. Six are small: F (4, 98) = 6.079 gives 0.1988 against printed 0.198; F (2, 34) = 54.66 gives 0.7628 against printed 0.762; F (2, 98) = 36.53 gives 0.4271 against printed 0.425; F (2, 32) = 14.17 gives 0.4697 against printed 0.469; F (2, 34) = 5.191 gives 0.2339 against printed 0.235; and F (2, 98) = 8.892 gives 0.1536 against printed 0.153. Two are larger: the VAS group effect F (2, 49) = 4.334 gives 0.150 against printed 0.194, and the CON reaction-time effect F (2, 32) = 5.053 gives 0.240 against printed 0.834. The rounding of the printed F does not close any of the eight gaps. No kernel tests partial eta-squared, so these are not sealed.

Post-hoc comparisons. The Methods state Tukey correction for post-hoc p values. No kernel tests a Tukey-adjusted p value, so the printed post-hoc values were not sealed. As a manual check, each printed t was read as a studentized range value (q) with three levels, which is the statistic a Tukey test reports. Under that reading 27 of the 29 printed pairs reproduce (derived). The within-group VAS, reaction-time and NoGo-P3 pairs use the group size minus 1 as error df: for example 5.587 with 17 df gives 0.0028, 4.227 gives 0.0213 and 5.162 gives 0.0053, all as printed. The between-group VAS pairs use 49 df. The Go-P3 latency and N2 pairs use 98 df: for example 3.553 gives 0.036 and 4.160 gives 0.0113, as printed. Two pairs do not reproduce, both in the AE group: the VAS decrease at Post-20 (5.822, printed p = 0.0003) gives 0.0022 with 16 df, and the reaction-time change from Post-0 to Post-20 (3.533, printed p = 0.05) gives 0.0585. Neither decision changes, since the paper calls the second a trend. The error df are inferred from the values and not stated in the paper, so both are listed and not sealed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Each sealed discrepancy is small. The five one-way ANOVA p values differ from their recomputed values by 0.0008 to 0.0012, and the sex p value differs by 0.002. The printed p values in all five baseline rows are above 0.3, and the sex p value is above 0.98, so none of these differences changes a conclusion about baseline balance. The reported F tests in the results text do not show a decision change at any threshold.

Summary-statistic check. The Table 1 F values can also be recomputed from the printed means, SDs and group sizes. Most agree within rounding. For BMI the recomputed F is 1.053, with rounding bounds 1.026 to 1.082 (derived by sampling the rounding interval of each mean and SD), and the printed F of 1.004 lies outside those bounds. No kernel recomputes a one-way F from summary statistics, so this item is listed as unresolved. The age, education and TCC practice rows also differ from their summary-based values, but their printed F values fall inside the derived bounds.

The Table 1 counts and the results-text sample sizes agree: the 52 participants in the Methods and the 18, 17 and 17 group sizes in Table 1 match. The power analysis states a planned total of 45 participants, which is a design value and does not conflict with the analysed sample of 52.

## Falsification Checks & Alternative Explanations

Methods quote. The Methods state: "In this study, demographic data were analyzed using one-way ANOVA." They also state: "VAS, RTs, P3 and N2 amplitude, and P3 and N2 latencies, were tested by 3 × 3 two-way repeated measures ANOVA."

Benign alternatives for the five baseline p values. A different error df could reproduce some of the printed values. Age and duration reproduce at 51 df and BMI at 52 to 59 df; height needs 73 or more, and VAS has no integer df that reproduces its printed p at three decimals. Three groups of 18, 17 and 17 give 49 error df, and no model the paper describes gives 51 or 52. Under the rule that a df or denominator must be one the paper could plausibly use, these alternatives do not clear the rows. A Welch-type or other unequal-variance ANOVA would change the statistic, and the paper does not name one. The rows are therefore sealed as findings. The sphericity note from the verifier concerns within-subject factors. The five Table 1 rows are one-way tests across three independent groups (the Methods name one-way ANOVA for demographic data), so no sphericity correction applies to them, and the within-subject tests in the results text all reproduce without any correction.

Benign alternatives for the sex p value. The Pearson, likelihood-ratio and exact forms give p values of 0.984, 0.984 and 1.000 (derived). None gives 0.986. The printed p is consistent with the printed statistic 0.028 but not with the counts, so either the counts or the statistic is misprinted. The row is sealed as a finding.

Benign alternatives for the post-hoc values. Read as ordinary t statistics, the printed values do not give the printed p values; for example, the unadjusted p for t = 5.587 with 17 df is 0.000033, below the printed 0.0028. Read as studentized range values they do, so the label t in the text most likely stands for q. The two AE pairs that still miss are left unsealed because the paper does not state the error df.

Benign alternatives for the wording. The results describe a p value of 0.05 (AE reaction time, Post-0 to Post-20) as a trend toward significance. A p equal to the alpha threshold is not below it; this is a wording point and not a kernel-testable statistic.

## Limitations & Scope of Verdict

The verdict is FINDING_CONFIRMED and is provisional. It rests on 19 sealed checks: six discrepancies (five one-way ANOVA p values in Table 1, and the sex chi-square p value) and thirteen passing checks (three Table 1 rows and ten results-text F tests). Nine further results-text F tests reproduce their p values and were not sealed. All six discrepancies are at the level of rounding or a single printed value and do not change any reported conclusion. The eight partial eta-squared mismatches, the two post-hoc mismatches and the BMI summary-statistic F are unsealed, and the figures were not read. The supplementary material was not retrieved. The audit assumes the cached full text reproduces the published tables.

# Audit Report: A repeated measures study of phenol, paraben and Triclocarban urinary biomarkers and circulating maternal hormones during gestation in the Puerto Rico PROTECT cohort.

- Work ID: `nutr-pmc6444601`
- Track: `nutrition-epi`
- DOI: `10.1186/s12940-019-0459-5`
- PMCID: `PMC6444601`
- Journal: Environmental health : a global access science source

## Target Work & Canonical Source Anchors

- `pmc_pmc6444601` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6444601&retmode=xml` (SHA-256: `05e8d25a17118deab383ce3b8b82cf18e05db1c623dd1850da0e699596ba082a`)

The target is a 2019 repeated-measures cohort report from the PROTECT study in Puerto Rico. It analyses 602 pregnant women with urinary phenol, paraben and triclocarban biomarkers and serum hormones at two visits (16-20 and 24-28 weeks gestation). The analysis uses linear mixed models with a random intercept, adjusted for specific gravity, visit, BMI, maternal age, second-hand smoke and a socio-economic variable. The canonical source is the PMC JATS full text. Supplementary Additional file 1 and Additional file 2 were not downloaded, so the stratified regressions by visit are not checked here.

## Audited Claims & Verbatim Quotes

The audit covered three families of printed values: the sample description (Table 1), the visit comparison of biomarkers and hormones (Table 2), and the adjusted mixed-model results (Table 3). It also covered the numbers quoted in the Abstract and Results text.

Three Results-text statements disagree with the printed tables. The first states the mean age of the 602 participants as "had a mean age of 26.4" (Results), while Table 1 prints "Age (mean [SD]) 26.51 (5.66)" for the Included column. The second states "the majority of women reported never smoking (75%)", while Table 1 prints "Current Smoker (%) Never 440 (73.1)" for the same 602 women. The third gives the triclocarban effect on the T3/T4 ratio as "(%Δ 4.67; 95% CI: 1.24, 10.10)", while Table 3 prints "4.67 (- 1.37, 6.65)" in the triclocarban column and the Abstract prints "(%Δ: 4.67; 95% CI: -1.37, 6.65)".

Nine further text or Abstract estimates reproduce Table 3 exactly, including the bisphenol-S effect on CRH (-11.35; -18.71, -3.33), the bisphenol-F effect on FT4 (2.76; 0.29, 5.22), the three paraben effects on SHBG, and the triclocarban effects on T3 (4.08; 1.18, 6.98) and TSH (-10.12; -19.47, 0.32). These pairs agree, so they are not sealed.

## Deterministic Forensic Verification

Checks run: 14 Table 1 count rows were counted in 7 two-row contingency tables (Included and Not Included), covering 56 printed percentages. All 7 blocks sum to the printed totals (602 and 709) and all 56 percentages reproduce at one decimal. These 7 checks are substantive and passed.

Three claim_consistency checks in matched mode were run on the text-table pairs above, and all three fail their tolerance. The tolerances are the sums of the printed half-units. The mean age gap is 0.11 against a tolerance of 0.055. The smoking gap is 1.9 percentage points against 0.55. The T3/T4 interval gaps are 2.61 at the lower limit and 3.45 at the upper limit against a tolerance of 0.01 at each limit. All three are sealed as FINDING_CONFIRMED mismatches.

Table 2 was screened on the printed column N (389 at 16-20 weeks, 262 at 24-28 weeks) and on the footnote N values for the four sub-sample biomarkers (295 and 198). Of 24 printed biomarker percentages below the limit of detection, 21 reproduce as a whole number of samples on the N the table assigns them. Three do not, and each is sealed as a grim check on the 0/1 detection indicator. Butylparaben at 16-20 weeks prints 23.8% of 389 (counts 92 and 93 give 23.7% and 23.9%). Butylparaben at 24-28 weeks prints 33.5% of 262 (counts 87 and 88 give 33.2% and 33.6%). The footnote gives a smaller N only for BPS, BPF, triclocarban and ethylparaben, so the column N applies to butylparaben. BPF at 24-28 weeks prints 59.9%, and the footnote assigns it N = 198 (counts 118 and 119 give 59.6% and 60.1%).

Two hormone percentages, testosterone 1.8% and 0.9% below the limit of detection, do not fit the column N of 483 and 389. They are unsealed because the Methods state that "Volume limitations resulted in differences in the number of samples analyzed by hormone", so those denominators are unstated. The Results text says BPF was detected in between 50 and 60% of the sample and ethylparaben in between 42 and 54%. Those ranges match the Table 2 percentages below the limit of detection, not the detected shares, and the Methods say both were detected in less than 50% of samples. The text prints ranges with no matched detection percentage, so no kernel check can test it and it is unsealed.

Table 3 was screened by hand for 132 estimates. On the log scale used for the log-transformed outcomes, the printed p value follows from the printed interval for 124 of 132 cells. Eight cells do not reproduce within 0.005 or 10% of the printed p. These are the bisphenol-F row of the progesterone column (estimate -1.33, interval -23.9 to 13.78, printed p 0.76, implied p 0.90) and seven rows of the T3/T4 block: 2,4-DCP (printed p 0.31, implied 0.47), 2,5-DCP (0.18, 0.35), bisphenol-A (0.19, 0.32), triclocarban (0.01, 0.02), butylparaben (0.24, 0.38, interval -7.01 to -0.26 excludes zero), methylparaben (0.15, 0.26) and propylparaben (0.60, 0.69). The triclocarban T3/T4 row is the one reported above: its printed interval includes zero while its printed p is 0.01. The kernel cannot test these eight cells because the paper prints no standard error, so they are listed here and not sealed.

Leads from the pre-screen: the Table 1 lead on the Not Included column flagged three rows (missing insurance, private insurance and missing income). All three reproduce on the printed total of 709, so the lead is resolved as not a discrepancy.

Counts from the final verify run: 13 sealed checks, namely 3 claim_consistency mismatches, 3 grim failures and 7 contingency checks, and verify reports ok true. Counted by script after the last change: 14 Table 1 count rows and 56 printed percentages were run and all passed; 3 text-to-table pairs were run and all 3 failed and were sealed; 24 Table 2 biomarker percentages were screened, of which 21 reproduce on their stated N and 3 do not, and those 3 were sealed; 132 Table 3 cells were screened by hand, of which 124 reproduce their printed p and 8 do not, and none was sealed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the three text-to-table comparisons that fail and the Table 1 block checks that pass. For the mean age, the text value 26.4 covers 26.35 to 26.45 at one decimal. The printed 26.51 (range 26.505 to 26.515 at two decimals) lies 0.055 above that range. For the never-smoker share, the printed count of 440 gives 73.1%. A 75% share of 602 would be 451 participants (451/602 = 74.9%, which rounds to 75%), and 451 is not printed in the paper. For the T3/T4 interval, the printed Table 3 and Abstract interval (-1.37 to 6.65) contains zero and pairs with a printed p of 0.01. If the Results interval (1.24 to 10.10) were correct, it would exclude zero, as the printed p of 0.01 does; the Table 3 interval includes zero. The two intervals cannot both be correct for the same estimate of 4.67.

Sensitivity to the denominators used in Table 1 was tested. Using the non-missing total for smoking (602 - 76 = 526) moves the never-smoker share to 83.7%, further from the text value. No other printed denominator in Table 1 gives 75%. For Table 2, the closest denominators that fit are 387 for butylparaben at 16-20 weeks, 260 for butylparaben at 24-28 weeks, and 197 for BPF at 24-28 weeks. The BPF value also fits the column N of 262, but the footnote assigns 198, and the other three footnote biomarkers fit 198.

## Falsification Checks & Alternative Explanations

The mean age and never-smoker checks were tested against alternative readings. For the mean age, rounding cannot produce 26.4 from 26.51, and the Not Included mean (26.94) is not the source. For the never-smoker share, no printed denominator gives 75%, and the 1.9-point gap exceeds the half-unit sum of 0.55.

The T3/T4 interval check was also tested against alternatives. The Results sentence gives the same point estimate (4.67) as Table 3 and the Abstract, and the paper does not label the sentence with a different model, visit or covariate set. If the Results interval came from another variance estimator, the paper does not say so. The Abstract and Table 3 agree with each other, which makes the Results sentence the outlier. The internal inconsistency of Table 3 itself (an interval containing zero beside p = 0.01) is reported above and is not sealed, because the kernel needs a printed standard error.

The three Table 2 percentages were tested against missing results. One or two samples without a result would reconcile each one, but the paper states no missing result for these biomarkers, and seven of the eight full-sample biomarkers at each visit reproduce on the printed N.

Items not sealed, with the reason: (1) the Table 1 block p values, because no test is named; (2) the two testosterone detection percentages, because the hormone denominators are unstated; (3) the detection ranges in the Results text, because no matched value is printed; (4) the eight Table 3 cells, because the kernel needs a printed standard error; (5) the visit-stratified estimates in the Results text (for example the methylparaben estriol value of -7.76, interval -15.4 to 0.61, and the butylparaben testosterone value of -6.77 with lower limit -13.13 attributed to methylparaben in the text, against -13.3 in the overall table), because they come from Additional file 2, which was not downloaded; (6) the Discussion sentence stating a decrease of up to 6% in T3 with BPA, which conflicts with the printed overall BPA estimate for T3 (+2.10, 0.22 to 3.99) and with the Results text (2-4% increases at 24-28 weeks). That conflict is a direction claim with no matched numeric value, so it is not a kernel test.

## Limitations & Scope of Verdict

The verdict covers the printed tables, the Abstract and the Results text only. Supplementary tables and the stratified analyses were not downloaded. The verdict does not assess whether the associations are causal, whether the exposure measurement is valid, or whether the mixed-model specification is appropriate. The six sealed discrepancies do not change the direction of any headline association in the Abstract, and the Abstract's own triclocarban T3/T4 interval agrees with Table 3. The screening of Table 3 used a derived log-scale conversion, so the eight flagged cells are hand-derived and should be read as leads rather than sealed results.

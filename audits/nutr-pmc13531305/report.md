# Audit Report: Elevated risk of first-time pulmonary hypertension among COVID-19 survivors: a 4.5-year longitudinal study.

- Work ID: `nutr-pmc13531305`
- Track: `nutrition-epi`
- DOI: `10.1183/23120541.01768-2025`
- PMCID: `PMC13531305`
- Journal: ERJ open research

## Target Work & Canonical Source Anchors

- `pmc_pmc13531305` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13531305&retmode=xml` (SHA-256: `120ef10854560b1909e6c06f96a7dc09bef84a3ebbc9621d1462436fa77a14f4`)

The target is a cohort study of pulmonary hypertension (PH) after COVID-19 that excludes people with prior PH. Table 1 compares an unmatched cohort of 15,721 hospitalised and 43,740 non-hospitalised COVID-19 patients with a COVID-negative comparison column, whose printed size is 870,458. Table 2 gives a 1:2 propensity-score matched version with 31,442 and 87,480 comparators. Table 3 reports univariate Fine-Gray subdistribution hazard ratios (sHR). Table 4 reports adjusted hazard ratios for abnormal blood biomarkers in hospitalised patients. The precheck recorded four tables, seven figures, four supplement files and zero retracted references. The supplement files were not analysed.

The auditor computed 15,721 + 43,740 = 59,461, which matches the printed "COVID-19 (n=59 461)" in Table 1. Group sizes used as denominators are the printed values. No value in this report was read off a figure image.

## Audited Claims & Verbatim Quotes

Table 3 reports, for hospitalised COVID-19 versus COVID-negative in the unmatched data, "5.21 (4.77-5.69)". The verbatim table row is the source for the first check. The table caption reads "TABLE 3 Univariate Fine-Gray competing risk regression for pulmonary hypertension incidence on unmatched and propensity", and the footnote reads "sHR: subdistribution hazard ratio."

Table 4 reports, for troponin, "559/3024 (18.5) 1.61 * (1.05-2.48)". The footnote states "Hazard ratios were adjusted for age, race, sex, ethnicity and all the comorbidities listed in table 1." This row is the source for the second check.

Table 1 reports the race rows "Non-Hispanic White 2035 (12.94) 4545 (10.39) 118 094 (13.56)" and "Black 5388 (34.27) 13 437 (30.72) 232 402 (26.69)". Its footnote reads "Data are presented as n, mean± sd or n (%), unless otherwise stated." The race rows for the hospitalised and non-hospitalised columns are the source for the third check.

## Deterministic Forensic Verification

Three checks are sealed under the verdict REPRODUCED_CLEAN.

The first check applies the log-scale midpoint test to the unmatched hospitalised sHR of 5.21 with CI 4.77 to 5.69. The geometric midpoint is 5.2097, inside the rounding interval [5.205, 5.215). Moving each printed endpoint by up to 0.005 gives a midpoint range of [5.2047, 5.2148]. The printed ratio sits at position 0.500 on the log scale.

The second check applies the same test to the adjusted troponin HR of 1.61 with CI 1.05 to 2.48. The geometric midpoint is 1.6137, inside [1.605, 1.615). The endpoint-tolerance midpoint range is [1.6082, 1.6192]. The implied log-scale standard error is 0.2193, and the derived Wald z is 2.17 (two-sided p 0.0299, derived). The p value is not printed in the paper.

The third check is a contingency margin check on the race categories for the hospitalised (A) and non-hospitalised (B) columns. The four categories in A sum to 15,721 and the four in B sum to 43,740, matching the printed group sizes. The eight printed race percentages in these two columns (A: 12.94, 34.27, 3.42, 49.37; B: 10.39, 30.72, 5.00, 53.88) reproduce at printed precision when recomputed as count divided by group size.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism diagram shows how each checked ratio is tested against its printed interval. For both log-scale checks, the printed ratio equals the geometric midpoint of its interval to the printed precision, so the interval is symmetric on the log scale to within rounding. A counterfactual CI that is asymmetric on the log scale would be needed to move the midpoint outside the rounding interval, and none of the checked intervals is asymmetric in that way.

The Table 4 CRP row (HR 0.81, CI 0.66 to 1.02) is the closest case to a boundary. Its geometric midpoint is 0.8205, which is 0.0054 above the rounding interval [0.805, 0.815). When each endpoint is moved by up to 0.005, the midpoint range is [0.8154, 0.8256], which is 0.0004 above that interval. This is a rounding-level difference and is recorded below, not counted.

## Falsification Checks & Alternative Explanations

The falsification field for each check is the methods sentence quoted above. The checks confirm internal consistency of the printed intervals and race counts. They do not test the Fine-Gray or Cox model specification, the choice of covariates, or the competing-risk handling.

Discrepancies recorded but not counted:

1. Table 1, COVID-negative column, "Patients 870 458". The race and ZIP-quartile rows in that column each sum to 870,583, and 93 of the 102 printed Table 1 percentages reproduce at printed precision when the denominator is 870,583, compared with 84 when it is 870,458. This single printed total is contradicted by the other cells in its column, so it is not counted.

2. Table 2, matched COVID-negative column for non-hospitalised patients (87,480 printed). In 13 comorbidity rows (heart failure through liver cirrhosis), the counts equal the non-hospitalised COVID-19 counts in Table 1 exactly (for example heart failure 1,523, asthma 8,595, type-2 diabetes 9,837). The printed percentages for these rows (for example 1,523 is printed as 3.5 percent) reproduce only with a denominator of 43,740, whereas the other rows of the same column reproduce with 87,480 (for example hypertension 24,999 is printed as 28.6 percent, which is 24,999 divided by 87,480). Because the mismatch disappears under the 43,740 denominator, it is not counted as a finding. The reviewer should weigh the identical counts separately, since a denominator explanation does not account for them.

3. Table 2 truncation pattern. Of 131 percentage cells recomputed in Table 2, 27 do not reproduce at printed precision. Thirteen are the matched-control cells in item 2. The other 14 are one-decimal values printed as truncations rather than roundings (for example 5,388 of 15,721 is 34.27 percent, printed 34.2; 3,909 of 15,721 is 24.86 percent, printed 24.8) or differ from the recomputed value by less than 0.05 point. Truncation is not counted.

4. Table 4, creatinine: 4,396 of 14,972 is 29.36 percent, printed 29.3 (truncation pattern). Ferritin 6,285 of 8,836 is 71.13 percent, printed 71.2, and CRP 3,320 of 10,457 is 31.75 percent, printed 31.8. Both differ by less than 0.2 point and are not counted.

5. Table 4, neutrophilia: HR 0.67 with CI 0.54 to 0.84 excludes 1, but the row carries no significance asterisk, while the footnote defines "*: p<0.05" and other excluded-1 rows carry one. The omitted marker is a single-cell difference and is not counted. No p value is printed, so the decision cannot be checked against a p value.

6. Table 1, vaccination row: printed 42.40 and 52.30 percent for the hospitalised and non-hospitalised columns compare with 42.35 and 52.26 recomputed. Differences are under 0.05 point and are not counted.

## Limitations & Scope of Verdict

This verdict covers arithmetic on printed values only: one sHR interval, one adjusted HR interval, and the race counts for two Table 1 columns. It does not assess confounding, the propensity-score model, the Fine-Gray or Cox assumptions, the competing-risk handling, the matched-cohort balance (SMD) values, the Table 4 p values, or the four supplement files, which were not analysed. Items 1 and 2 in the falsification section are the largest unresolved printed inconsistencies, and their status depends on a reviewer judgement about the denominator and the identical counts. The verdict is limited to the three sealed checks.

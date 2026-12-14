# Audit Report: Comorbid and co-occurring conditions in migraine and associated risk of increasing headache pain intensity and headache frequency: results of the migraine in America symptoms and treatment (MAST) study.

- Work ID: `psyc-pmc7053108`
- Track: `psych-behavior`
- DOI: `10.1186/s10194-020-1084-y`
- PMCID: `PMC7053108`
- Journal: The journal of headache and pain

## Target Work & Canonical Source Anchors

- `pmc_pmc7053108` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7053108&retmode=xml` (SHA-256: `387eaa6cdfb1b193d700a6a801d94383c9a28068194cc9f779a6913596e9a3d8`)

The target is a cross-sectional web survey (MAST study, baseline wave collected October 2016 to January 2017) comparing self-reported, clinician-confirmed comorbidities in 15,133 respondents with migraine and 77,453 non-migraine controls, with a stated total of 92,586 in the analysed sample. The audit used only the JATS full text and the printed counts in Table 1 and the Results text. Table 1 is the only table in the article body; the comorbidity odds ratios are shown in Figures 1 to 7 and in Additional files 4 to 7U, which were not retrieved into the cache and were not used.

## Audited Claims & Verbatim Quotes

The audited claims are the participant-flow counts, the Table 1 group sizes and percentages, and the chi-square and p-value entries printed in Table 1. Verbatim source strings used as anchors include "11,049 (73.0)" (women, migraine group), "11,755 (77.7)" (White, migraine group), "Married, n (%)", "Employed, n (%)", "Household Income, n (%)", "Age, n (%)", and the sentence "A total of 117,150 people accepted the invitation to participate in the study". The methods anchor is the Statistical analyses sentence that names chi-square tests for percentages and t-tests for means.

## Deterministic Forensic Verification

Eight checks were sealed. Each recomputation is labelled below as printed (taken directly from the article), derived (computed by the audit from printed counts), or figure-read (none used).

Printed values: group sizes 15,133 and 77,453, total 92,586, participant flow 117,150, 5,710 declined and 18,854 failed or excluded, chi-square entries 3596.916 (women), 5.579 (White, p = 0.018), 224.457 (married), 566.591 (employed), 537.545 (income), and 4435.83 (age), each reported with p below 0.001 except White.

Derived values: the Pearson chi-square statistic from the printed counts (no continuity correction) gives 3596.9163 (women), 5.5787 (White, p = 0.01818), 224.4568 (married), 566.5906 (employed), 537.5446 (income, five categories, df 4), and 4435.8302 (age, six categories, df 5, computed with the printed non-migraine age counts that sum to 77,451). All six reproduce the printed statistic at the printed precision.

Count reconciliations: 15,133 + 77,453 = 92,586; 117,150 - 5,710 - 18,854 = 92,586. Derived percentages reproduce the printed one-decimal values for women (73.0, 46.4), White (77.7, 76.8), married (53.9, 60.4), and employed (72.0, 61.9) under the printed group denominators, with rounding intervals that contain the printed value.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism that the checks test is the chain from printed counts to printed test statistics. For the Hispanic-origin row the chain does not close. The printed percentages are 10.3 (migraine) and 7.4 (non-migraine). The derived values from the printed counts 1,546 of 15,133 and 5,632 of 77,453 are 10.2161 and 7.2715 percent, with rounding intervals of [10.2128, 10.2194] and [7.2709, 7.2722]. The nearest printed-value boundaries are 10.25 and 7.35, so the miss is 0.0306 percentage point and 0.0778 percentage point. The derived Pearson chi-square from the same counts is 153.4803, against a printed 148.616, a difference of 4.8643.

Sensitivity: a grid search over denominators found that the printed chi-square and both printed percentages are reproduced together when the migraine denominator is 15,001 and the non-migraine denominator is 76,351 (derived chi-square 148.6157; percentages 10.306 and 7.376). Denominators that satisfy the printed one-decimal percentages alone lie between 14,938 and 15,082 (migraine) and between 75,598 and 76,625 (non-migraine). These values imply an exclusion of roughly 50 to 200 migraine respondents and roughly 800 to 1,850 non-migraine respondents with unknown ethnicity. The article does not state such an exclusion.

## Falsification Checks & Alternative Explanations

Three alternative explanations were tested against the printed numbers. First, undisclosed missing data. The age row for non-migraine respondents sums to 77,451 rather than the printed 77,453, and the total age row sums to 92,584 rather than 92,586. The derived age chi-square 4435.8302 reproduces the printed 4435.83 only with the 77,451 count, which is consistent with two respondents with missing age being excluded from the age test. Second, income percentages are consistent with an undisclosed denominator equal to respondents who reported income: 14,696 (migraine), 73,954 (non-migraine), and 88,650 (total). The implied missing counts are 437, 3,499, and 3,936. The article states that missing data were minimal, and the migraine figure is 2.9 percent of the group. Third, the Hispanic mismatch described above is small in percentage terms and disappears under the denominators listed in the sensitivity section, so it is recorded as a discrepancy and not counted.

No whole-row duplication was found in Table 1, and no cloned value tuple was present. The weighted mean age of the two groups, using the printed means 43 and 52 and the printed sizes, is 50.529, which rounds to the printed overall value of 51; the bounds from the printed one-year rounding are 50.029 to 51.029.

## Limitations & Scope of Verdict

The verdict covers Table 1 and the Results-text participant counts only. The comorbidity odds ratios, their confidence intervals, the sex and age adjusted models, Additional files 4 to 7U, and the migraine-cohort headache-frequency models were not recomputed. Figures 1 to 7 were not read and no figure-derived value is used. The supplementary materials were not retrieved. Chi-square values were recomputed as Pearson statistics without continuity correction, which matches the printed values; the Yates-corrected values for the 2x2 tests are lower by between 0.05 and 1.07 units and were not used for the verdict. The overall verdict rests on the eight sealed checks. Two discrepancies are recorded and not counted as findings: the Hispanic-origin percentages and chi-square, and the undisclosed age and income denominators. Neither changes the printed p-value bracket of below 0.001. No intent or accuracy judgement about the authors is made here; the statements are limited to observable counts, quoted sources and deterministic outputs.

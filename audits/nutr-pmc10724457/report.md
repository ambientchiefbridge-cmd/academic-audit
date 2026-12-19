# Audit Report: Remdesivir Reduced Mortality in Immunocompromised Patients Hospitalized for COVID-19 Across Variant Waves: Findings From Routine Clinical Practice

- Work ID: `nutr-pmc10724457`
- Track: `nutrition-epi` (as scaffolded; the paper is a drug-effectiveness cohort study)
- DOI: `10.1093/cid/ciad460`
- PMCID: `PMC10724457`
- Journal: Clinical Infectious Diseases (2023)

## Target Work & Canonical Source Anchors

The canonical source is the JATS XML full text, source id `pmc_pmc10724457`, retrieved from `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=10724457&retmode=xml`, with SHA-256 `cfa76735cf0ad8dd41f81a5da12f775e3125e6f59dbe13b045ba0ee3f6148f09`. The study is a retrospective comparative effectiveness analysis of US PINC AI Healthcare Database records for immunocompromised adults hospitalized for COVID-19 between December 2020 and April 2022. The Results report 51,123 immunocompromised adults in 819 hospitals, of whom 30,397 met the eligibility criteria: 19,184 who started remdesivir within 2 days of admission and 11,213 who did not. Propensity score matching at 1:1 with replacement produced 14,169 matched patients in each arm. The metadata lists Gilead Sciences as the funder.

The precheck reported one table, four figures, one supplement, zero retracted references and no Crossref, PubPeer or editorial scrutiny flags, so no `prior_scrutiny` entry was recorded. The track label in the scaffold is `nutrition-epi`, which does not describe this drug-effectiveness study. The label was left as scaffolded and is noted here for the maintainers. The four figures, including the Kaplan-Meier curves, were not read in this pass. Every value below is printed in the JATS text or derived by the arithmetic shown.

## Audited Claims & Verbatim Quotes

The audited claims are the cohort denominators, the matched-arm flow, and the two adjusted hazard ratios with their 95% confidence intervals. The verbatim anchors are taken from the JATS text with `desk.py quote`:

- Eligible cohort: "Of these, 30 397 patients met the eligibility criteria, including 19 184 (63.1%) who initiated remdesivir in the first 2 days of hospitalization and 11 213 (36.9%) patients who did not initiate remdesivir"
- Matched flow: "14 169 remdesivir patients were matched to 5341 unique non-remdesivir patients" and "A total of 5015 patients administered remdesivir within 2 days of hospitalization were not matched."
- Hazard ratios: "hazard ratio [HR], 0.70; 95% confidence interval, .62-.78) and 28 days (HR, 0.75; 95% CI, .68-.83)"

The methods anchor used for every check is the sentence "Patients who received remdesivir within 2 days of hospitalization were matched 1:1 using propensity score matching to patients who did not receive remdesivir."

## Deterministic Forensic Verification

Four checks were sealed as clean. Each was recomputed from printed values only.

1. Count sum, `supplement_conservation`, denominator conservation: 19,184 + 11,213 = 30,397, which matches the printed eligible total. The printed percentages reproduce: 19,184 / 30,397 = 63.111 percent, printed 63.1, and 11,213 / 30,397 = 36.889 percent, printed 36.9.
2. Flow, `claim_consistency`: 14,169 matched and 5,015 unmatched remdesivir patients sum to 19,184, the remdesivir count printed in the Results ("A total of 19 184 remdesivir patients were matched to 11 213 non-remdesivir patients").
3. Log-ratio midpoint, `table_ratio_and_subgroup`, 14-day HR 0.70 with CI 0.62 to 0.78: the geometric midpoint is sqrt(0.62 x 0.78) = 0.6954, which rounds to 0.70. Allowing each printed CI bound its half-unit rounding gives a midpoint range of 0.6904 to 0.7004, which overlaps the printed-value interval [0.695, 0.705).
4. Log-ratio midpoint, 28-day HR 0.75 with CI 0.68 to 0.83: the geometric midpoint is sqrt(0.68 x 0.83) = 0.7513, which rounds to 0.75, with the printed-value interval [0.745, 0.755) containing it.

Rows that sit near a threshold, reported without a verdict:

- The 14-day HR midpoint, 0.6954, lies 0.0004 above the lower edge of the interval that prints as 0.70. It is consistent, but it is the closest of the four checks to its boundary.
- Allowing each printed 14-day CI bound its half-unit rounding gives a midpoint range of 0.6904 to 0.7004. That range extends below the lower edge 0.695, so this check relies on the printed bounds being taken at face value.

Table 1 percentage blocks were summed as a sibling review. Each block of printed percentages sums to 100 for every variable that prints all its categories, for both arms before and after matching. The gender block prints only the female row, so no block sum applies to it. These sums are rounding-limited and carry no verdict as conservation checks.

Other values were compared without sealing. The 2,438 patients (8.0 percent) administered remdesivir after the first two days reproduce 8.0 percent of 30,397 (2,438 / 30,397 = 8.02 percent), although the paper does not state that denominator. The 14- and 28-day mortality percentages (11.1, 17.7, 15.4 and 22.4) cannot be recomputed because no event counts are printed.

Counted in this pass: four checks sealed as clean (one count sum, one flow reconciliation and two hazard-ratio midpoints). The Table 1 percentage blocks were reviewed as siblings and carry no verdict.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram traces the reconciliation path for the four checks: printed counts or ratios are combined arithmetically and compared with the printed totals or with the printed rounded value. No counterfactual value is needed to reach the clean verdict, because each check reproduces its printed value.

For the hazard ratios, the sensitivity to rounding is the relevant quantity. For the 14-day HR, a printed value of 0.70 is reproduced for any true midpoint between 0.695 and 0.705; the midpoint computed from the printed CI is 0.6954, close to the lower end. For the 28-day HR, the computed midpoint 0.7513 sits within 0.0037 of the upper printed-value boundary 0.755 and 0.0063 above the lower boundary 0.745. These margins are arithmetic outputs, not inferred values.

Derived values are the geometric midpoints, the percent-of-total figures and the sums. Printed values are the counts, percentages, HRs and CI bounds from the JATS text. No value was read from a figure image.

## Falsification Checks & Alternative Explanations

The most direct alternative for the cohort counts is that the eligible total and the arm totals use different populations. The Results state that 30,397 patients met the eligibility criteria and that 19,184 and 11,213 are the arm counts within that group, so the check uses the same population on both sides.

A second alternative concerns the matched arms. The matched non-remdesivir group contains 5,341 unique patients, and the paper explains that matching with replacement makes the 14,169 matched comparators equivalent in count to the matched remdesivir patients. The check therefore uses 14,169 for both arms without treating 5,341 as the comparator count.

The HR checks test only whether the printed ratio sits at the geometric midpoint of its printed interval. A symmetric interval on the log scale is the expected shape for a Cox model estimate, and the checks confirm that shape at two-decimal precision. They do not test the adjustment set, the proportional-hazards assumption or the choice of censoring, which the Methods describe but do not allow recomputation of here.

The methods sentence used as the falsification anchor is identical in every check, so no check depends on a different methods passage.

## Limitations & Scope of Verdict

The verdict covers four arithmetic checks: one count sum, one flow reconciliation and two hazard-ratio interval midpoints. It does not verify the mortality percentages, the adjusted models, the matching balance in Table 1 beyond the printed percentages, or the Kaplan-Meier figures. The four figures were not read, and the supplement was not retrieved in this pass.

The data come from an administrative hospital database. The audit does not assess the database, the coding of mortality outcomes, or the causal interpretation of the hazard ratios. The track label in the scaffold is `nutrition-epi`, and the paper's subject does not match that label; the label is recorded as scaffolded.

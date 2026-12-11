# Audit Report: Community health worker intervention to prevent incident type 2 diabetes: A cluster randomized trial.

- Work ID: `clin-pmc13722175`
- Track: `clinical-trials`
- DOI: `10.1371/journal.pone.0361464`
- PMCID: `PMC13722175`
- Journal: PloS one

## Target Work & Canonical Source Anchors

- `pmc_pmc13722175` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13722175&retmode=xml` (SHA-256: `0049ba3d9249065ba5d75cb5fd195c162d3ac9578966aa2e5fdc3ef6732f3dad`)
- `ctgov_nct03006666` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT03006666` (SHA-256: `7ee04dd802f85979af5a651251cd4cf3fe96831765b14faa7a98f24069a4eac6`)

The target is a pragmatic, cluster-randomized trial of community health worker coaching to prevent incident type 2 diabetes among primary care patients with prediabetes. Fourteen primary care teams were randomized 1:1 to intervention or control, stratified by clinical site. The study was conducted from 2018 to 2022 at two New York City primary care sites. The printed analysis population is 2,509 patients: 1,781 control and 728 intervention. The primary outcome is type 2 diabetes incidence. Counts in this report are printed in Tables 1 to 3 of the paper, and the canonical JATS full text was used for all quotes.

## Audited Claims & Verbatim Quotes

The audit covered four reported significance statements that can be recomputed from printed counts. First, the primary outcome: "At trial's end, 43 (5.9%) patients in the Intervention group had incident diabetes, compared to 76 (4.3%) in the Control group" (Table 2 row "Diabetes onset", reported p = 0.10). Second, hospitalization in Table 3, reported p = 0.06. Third, the female proportion in Table 1, reported p below 0.001. Fourth, patients with a primary care encounter in Table 3, reported p below 0.01. The methods section states that the primary outcome "was compared using Chi-square tests" and that categorical variables used "Chi-square or Fisher's exact test." The test variant (continuity-corrected or not) is not stated.

## Deterministic Forensic Verification

Four contingency checks were run with the `contingency` kernel. Printed inputs are the counts and reported p-values. Derived values are the chi-square statistics and p-values, computed by the kernel for three variants: uncorrected Pearson, Yates-corrected, and two-sided Fisher exact.

- Primary outcome (2 by 2, 76/1781 vs 43/728): Pearson 0.0796, Yates 0.0990, Fisher 0.0971. The printed 0.10 matches the Yates and Fisher values.
- Hospitalization (138/1781 vs 74/728): Pearson 0.0483, Yates 0.0580, Fisher 0.0574. The printed 0.06 matches the Yates and Fisher values.
- Female sex (738/1781 vs 238/728): Pearson 4.5e-05, Yates 5.5e-05, Fisher 4.8e-05. All variants satisfy the printed p below 0.001.
- Primary care encounter (1114/1781 vs 565/728): all variants are below 1e-12. All variants satisfy the printed p below 0.01.

Row totals (1781 and 728) and the overall column total for the primary outcome (119) agree with the printed values. The printed percentages (for example 76/1781 = 4.3 percent and 43/728 = 5.9 percent) agree with the printed counts after rounding.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows how the printed counts feed the four tests. The mechanism is the choice of test variant. For the primary outcome, the uncorrected Pearson value (0.080) and the reported value (0.10) are both non-significant at alpha 0.05, so the decision is unchanged. For hospitalization, the uncorrected Pearson value (0.048) would fall below 0.05, while the reported value (0.06) and the Yates and Fisher values (0.058 and 0.057) do not. The reported decision for hospitalization therefore depends on the test variant, which the paper does not state.

Rounding bounds: the printed risk difference of 1.6 percentage points is consistent with the derived value 1.64 points (43/728 minus 76/1781). The printed value 1.6 is a one-decimal rounding of the derived value, so the rounding range is [1.55, 1.65), and the derived value 1.64 lies inside it. The printed confidence interval of [-3.68, 4.10] percent is not reproduced. An unadjusted Wald interval computed from the printed counts is approximately [-0.31, 3.59] percent. A cluster-adjusted interval was not reproduced because the design effect and model were not fully specified in the printed methods. The printed adjusted p-values (for example 0.28 for diabetes onset) depend on negative binomial and logistic models with clinician identifiers and were not recomputed.

## Falsification Checks & Alternative Explanations

The falsification field for each check is the methods quote for the test used. Alternative explanations were considered. One is that the authors used a continuity-corrected or Fisher test, which the printed p-values support for two of the four rows. Another is that the 0.10 was model-based; the Table 2 footnote states that the unadjusted p-value comes from a Wilcoxon rank-sum or chi-square test, so the 0.10 is not described as model-based. A third is a clustering adjustment that the unadjusted contingency tests do not model. The unadjusted tests here are reproduced as printed and do not evaluate that adjustment. None of these alternatives implies a discrepancy in the four reproduced values.

## Limitations & Scope of Verdict

The verdict covers four contingency tests reproducible from printed counts. It does not cover adjusted models, cluster-level inference, or the confidence interval for the risk difference. Patient-level data are not public, so those values were not recomputed.

The registry record NCT03006666 was fetched and read. It lists an actual enrollment count of 773 and a primary outcome timeframe of 36 months, and a study start date of 2017-07-13. The paper reports 2,509 analyzed patients, an 18-month outcome window per wave, and a 2018 to 2022 conduct period. These differences were observed but are not counted in this verdict. The amendment history of the registry record was not searched, so the reasons for these differences are unknown.

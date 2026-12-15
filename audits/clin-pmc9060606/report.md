# Audit Report: Remdesivir and three other drugs for hospitalised patients with COVID-19: final results of the WHO Solidarity randomised trial and updated meta-analyses

- Work ID: `clin-pmc9060606`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(22)00519-0`
- PMCID: `PMC9060606`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target is the final WHO Solidarity trial report in The Lancet (DOI 10.1016/s0140-6736(22)00519-0), audited under the clinical-trials track. The canonical anchors are the JATS XML full text (`pmc_pmc9060606`) and the ClinicalTrials.gov record NCT04315948 (`ctgov_nct04315948`), both hashed in `source_snapshot.json`.

All numerical values below are printed unless labelled as derived. Between March 22, 2020, and Jan 29, 2021, 14 304 patients were recruited across 454 hospitals in 35 countries; after 83 exclusions (refuted COVID-19 diagnosis or non-encrypted consent), 14 221 patients were included in analyses, of whom 8275 were randomly allocated 1:1 to remdesivir (4146) or its open-label control (4129). The JATS file contains one table (Table) and six figure captions; no figure image was read.

## Audited Claims & Verbatim Quotes

Seven claims were audited: baseline respiratory support counts in the remdesivir comparison (`No oxygen at entry ... 869 861 ... On oxygen at entry ... 2918 2921 ... Already ventilated ... 359 347`), overall remdesivir mortality (`602 (14·5%) of 4146 assigned to remdesivir and 643 (15·6%) of 4129 assigned to controls died (RR 0·91 [95% CI 0·82-1·02], p=0·12)`), mortality rate ratios for overall, oxygen-only (`RR 0·87 [0·76-0·99], p=0·03`), and ventilated (`RR 1·13 [0·89-1·42], p=0·32`) strata, the severity-trend chi-squared test (`trend test χ 2 1 =3·9, p=0·05`), and registry scope disclosure (`Add-on studies led from Canada, 2 France, 3 and Norway 4 recorded other outcomes not reported here`).

## Deterministic Forensic Verification

1. `chk-t1-remdesivir-resp` (`contingency`): Baseline respiratory support counts sum to 4146 (remdesivir) and 4129 (control), totaling 8275, with balanced strata (chi-squared p=0.901). Verdict: REPRODUCED_CLEAN.
2. `chk-remdesivir-overall-mortality` (`contingency`): Overall in-hospital deaths are 602 of 4146 (14.5%, exact 14.520%) and 643 of 4129 (15.6%, exact 15.573%). Stratum deaths sum exactly to the totals (25+426+151 = 602; 33+476+134 = 643). Verdict: REPRODUCED_CLEAN.
3. `chk-remdesivir-overall-rr` (`table_ratio_and_subgroup`): For RR 0.91 (95% CI 0.82-1.02, p=0.12), the geometric midpoint is 0.915 (asymmetry z=0.0888) and implied Wald p is 0.104. Verdict: REPRODUCED_CLEAN.
4. `chk-remdesivir-oxygen-rr` (`table_ratio_and_subgroup`): For RR 0.87 (95% CI 0.76-0.99, p=0.03), the geometric midpoint is 0.867 (asymmetry z=0.0448) and implied Wald p is 0.0345. Verdict: REPRODUCED_CLEAN.
5. `chk-remdesivir-ventilated-rr` (`table_ratio_and_subgroup`): For RR 1.13 (95% CI 0.89-1.42, p=0.32), the geometric midpoint is 1.124 (asymmetry z=0.0431) and implied Wald p is 0.312. Verdict: REPRODUCED_CLEAN.
6. `chk-trend-chi2` (`nhst`): For chi-squared = 3.9 with 1 degree of freedom, the exact p value is 0.0483, which rounds to the printed p=0.05 at 2 decimals. Verdict: REPRODUCED_CLEAN.
7. `chk-registry-nct04315948` (`registry_diff`): NCT04315948 (submitted 2020-03-13, 9 days before study start on 2020-03-22) corresponds to the Inserm-sponsored European DisCoVeRy add-on protocol (actual enrollment 1552, 7-point ordinal scale primary endpoint), whereas global WHO Solidarity (N=14 221, in-hospital mortality) is registered under ISRCTN83971151. Because Methods explicitly disclose that the French and other national add-on studies recorded separate outcomes not reported here, this difference is disclosed scope. Verdict: REPRODUCED_CLEAN.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

All remaining remdesivir rate ratios reported in the Results prose also reproduce cleanly on the log scale: not on oxygen (RR 0.76 [0.46-1.28], midpoint 0.767), all non-ventilated patients combined (RR 0.86 [0.76-0.98], midpoint 0.863), progression to ventilation (RR 0.88 [0.77-1.00], midpoint 0.877), and composite death or ventilation (RR 0.84 [0.75-0.93], midpoint 0.835). Every subgroup count and percentage in the baseline table sums to its printed arm total.

## Falsification Checks & Alternative Explanations

We checked whether NCT04315948's smaller sample size (1552) and ordinal-scale endpoint indicated an undisclosed endpoint switch or sample drop. Inspection of the NCT04315948 record shows the acronym DisCoVeRy, sponsor Institut National de la Sante Et de la Recherche Medicale (Inserm), and EudraCT 2020-000936-23, confirming it is the European DisCoVeRy sub-study referenced in the Methods rather than the global ISRCTN83971151 protocol.

## Limitations & Scope of Verdict

The REPRODUCED_CLEAN verdict covers the baseline table counts, remdesivir mortality rate ratios and 95% confidence intervals, severity trend test, and disclosed DisCoVeRy registry relationship. It does not audit the supplementary appendix tables for lopinavir, hydroxychloroquine, and interferon-beta1a, or the forest-plot meta-analysis figures, which lie outside the main JATS text and table.

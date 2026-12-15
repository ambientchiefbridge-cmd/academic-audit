# Audit Report: Thulium laser transurethral vaporesection of the prostate versus transurethral resection of the prostate for men with lower urinary tract symptoms or urinary retention (UNBLOCS): a randomised controlled trial

- Work ID: `clin-pmc7339133`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(20)30537-7`
- PMCID: `PMC7339133`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target is the UNBLOCS pragmatic randomised controlled equivalence trial comparing thulium laser transurethral vaporesection of the prostate (ThuVARP) with standard transurethral resection of the prostate (TURP) across seven UK hospitals, published in The Lancet (DOI 10.1016/s0140-6736(20)30537-7). The canonical source anchor is the PMC JATS XML full text (`pmc_pmc7339133`), whose SHA-256 digest is recorded in `source_snapshot.json`.

All numerical figures reported here come from the JATS full text unless labelled as derived. Between July 23, 2014, and Dec 30, 2016, 410 men were randomly assigned 1:1 (205 per arm). Two participants in the ThuVARP arm and one in the TURP arm requested complete data withdrawal, leaving 203 ThuVARP and 204 TURP participants in Table 1. Co-primary endpoints at 12 months were International Prostate Symptom Score (IPSS) and maximum urinary flow rate (Qmax). Precheck reference lookup returned HTTP 429, so external citation verification was not performed. No figure raster was inspected.

## Audited Claims & Verbatim Quotes

Five deterministic checks were run on printed Table 1 baseline characteristics, Table 1 continuous and categorical balance, and Table 4 postoperative surgical complication odds ratios. The Table 1 baseline presentation row reads "Bothersome lower urinary tract symptoms 94 (46%) 102 (50%) Urinary retention 109 (54%) 102 (50%)". The Table 1 age row reads "Age, years 70·85 (7·85) 69·22 (7·91)". In Table 4, the urethral stricture row reads "Urethral stricture Not experienced 191 (96%) 195 (98%) 1·43 (0·45-4·59) 0·546", and the urinary tract infection row reads "Urinary tract infection Not experienced 131 (68%) 136 (68%) 1·02 (0·67-1·55) 0·938". Every verbatim quote and XPath locator was verified directly against `pmc_pmc7339133`.

## Deterministic Forensic Verification

Five forensic kernel checks were executed against the published JATS XML.

1. `chk-t1-presentation` (`contingency`). Presentation counts in Table 1 are 94 bothersome lower urinary tract symptoms and 109 urinary retention in ThuVARP (row sum 203), and 102 and 102 in TURP (row sum 204), summing to 407 retained participants. All four printed percentages (46%, 54%, 50%, 50%) reproduce at 0 decimal places against row denominators 203 and 204. Derived Fisher exact two-sided p is 0.488. Verdict: REPRODUCED_CLEAN.
2. `chk-t1-comorbidities` (`contingency`). Charlson Comorbidity Index counts in Table 1 are 113, 57, and 33 for ThuVARP (sum 203) and 115, 58, and 31 for TURP (sum 204). All six printed percentages (56%, 28%, 16%; 56%, 28%, 15%) reproduce at 0 decimal places. Derived chi-squared p is 0.961. Verdict: REPRODUCED_CLEAN.
3. `chk-t1-carlisle-baseline` (`baseline_carlisle`). Correlation-adjusted Carlisle-Stouffer baseline uniformity was tested across four Table 1 variables: age (n=203, mean 70.85, SD 7.85 vs n=204, mean 69.22, SD 7.91; derived p=0.0376), BMI (n=193, mean 28.54, SD 4.16 vs n=194, mean 27.83, SD 4.32; derived p=0.1004), baseline Qmax (n=92, mean 8.90, SD 5.90 vs n=99, mean 8.00, SD 6.00; derived p=0.2974), and presentation category (p=0.4558). The correlation-adjusted two-sided p is 0.2417 (Fisher combined p=0.0561). Verdict: REPRODUCED_CLEAN.
4. `chk-t4-stricture-or` (`table_ratio_and_subgroup`). For urethral stricture in Table 4, the printed odds ratio is 1.43 (95% CI 0.45–4.59, p=0.546). The derived geometric midpoint is 1.437, within rounding tolerance of 1.43 (asymmetry z=0.0085), and derived Wald p is 0.541 against printed p=0.546. Verdict: REPRODUCED_CLEAN.
5. `chk-t4-uti-or` (`table_ratio_and_subgroup`). For urinary tract infection in Table 4, the printed odds ratio is 1.02 (95% CI 0.67–1.55, p=0.938). The derived geometric midpoint is 1.019 (asymmetry z=0.0040), and derived Wald p is 0.927 against printed p=0.938. Verdict: REPRODUCED_CLEAN.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

All five checks operate deterministically on printed cell counts, printed rounding precision, summary means and standard deviations, and printed odds-ratio confidence bounds. Under the Table 1 denominators (203 and 204), no alternative denominator from 195 to 210 reproduces all comorbidity and presentation percentages simultaneously. For Table 4 log-scale midpoint checks, varying the printed bounds by plus or minus 0.005 shifts the implied midpoint by less than 0.016 for urethral stricture and less than 0.006 for urinary tract infection, keeping both printed ratios inside the feasible rounding envelope.

## Falsification Checks & Alternative Explanations

Carlisle-Stouffer baseline testing shows no evidence of hyper-uniformity (z_corr = 1.1707, p=0.2417) or broken randomization; the modest age difference (70.85 vs 69.22 years, p=0.038) is well within chance across baseline covariates. For Table 1 Qmax, footnote guidance states that urinary flow measures excluded men with indwelling catheters and gives minimum counts of 92 (ThuVARP) and 99 (TURP); testing with slightly larger n (up to 96 and 97) leaves the Carlisle verdict unchanged. All seven odds ratios in Table 4 and all adjusted comparisons in Tables 5–7 were screened and showed no log-scale asymmetry or CI-to-p contradiction.

## Limitations & Scope of Verdict

This REPRODUCED_CLEAN verdict covers the five verified checks across Tables 1 and 4 and does not independently re-execute the chained-equations multiple imputation models used for the adjusted 12-month IPSS and Qmax outcomes in Table 3, nor does it audit the ISRCTN00788389 registry record or supplementary appendix files. One minor footnote discrepancy was observed in Table 1: the ethnicity rows for ThuVARP sum to 199 (196 + 1 + 2 + 0 + 0), implying 4 missing out of 203, whereas footnote † states data are missing for 5 patients in the ThuVARP group; the printed percentages (98%, <1%, 1%) match the denominator 199 (196/199 = 98.49%). Because this is a one-patient footnote wording discrepancy without impact on clinical outcomes, it is recorded as an observation rather than a counted finding.

# Audit Report: Dementia prevention, intervention, and care: 2020 report of the Lancet Commission.

- Work ID: `nutr-pmc7392084`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(20)30367-6`
- PMCID: `PMC7392084`
- Journal: The Lancet
- Cited by: 12510

## Target Work & Canonical Source Anchors

The target is the 2020 report of the Lancet Commission on dementia prevention, intervention, and care, published in The Lancet (DOI 10.1016/s0140-6736(20)30367-6, PMCID PMC7392084, 12,510 citations in the catalog). The canonical source anchor is the JATS full text (`pmc_pmc7392084`) recorded with its SHA-256 hash in `source_snapshot.json`.

The JATS XML contains two tables (Table 1 on population attributable fractions for 12 dementia risk factors and Table 2 on 10-year Alzheimer's disease risks) and ten figure entries. All printed figures in this report are taken from the JATS full text; no figure image was digitized. Crossref metadata record an erratum notice (`10.1016/s0140-6736(23)02043-3`, Sept 30, 2023) linked to the article. The precheck reference lookup returned HTTP 429, so automated bulk reference checks were not run; instead, the specific primary papers cited for flagged intervals were checked directly.

## Audited Claims & Verbatim Quotes

Five printed hazard ratios and relative risks with 95% confidence intervals were audited using the log-scale midpoint kernel. In the hypertension section (`cesec50`, `para980`), the Commission summarizes the Framingham Offspring cohort (citing Pase et al., 2016): "Those with ideal cardiovascular parameters had a lower 10-year risk of all-cause dementia (HR 0·8, 95% CI 0·1-1·0), vascular dementia (0·5, 0·3-0·8) and clinically diagnosed Alzheimer's disease (0·8, 0·6-1·0)."

In the alcohol section (`cesec50`, `para1140`), the text states: "A systematic review incorporating 45 studies of light to moderate drinking using a variety of definitions reported a reduced risk of dementia compared with not drinking (RR 0·7; 95% CI 0·6-0·91)." In the diabetes section (`para1090`), the text reports "diabetes was associated with an increased risk of any dementia (RR 1·6, 95% CI 1·5-1·8 for women and 1·6, 1·4-1·8 for men)." In the traumatic brain injury (TBI) meta-analysis (`cesec340`), the text states: "The pooled RR was 1·84 (95% CI 1·54-2·20) for all cause dementia from all severities of TBI".

## Deterministic Forensic Verification

1. `chk-hr-ideal-cvh-0-8` (`table_ratio_and_subgroup`, `log_ratio_ci_midpoint`). For all-cause dementia HR 0.8 (95% CI 0.1-1.0), the geometric midpoint of 0.1 and 1.0 is 0.316 (bound-rounding range 0.218 to 0.397). That range does not overlap the 1-decimal rounding interval [0.75, 0.85] of HR 0.8 (asymmetry z = 1.580). Primary source check confirms that Pase et al. (Stroke 2016; 47: 1201-1206) reported HR 0.80 (95% CI 0.67-0.97) for remote ideal cardiovascular health and all-cause dementia, which rounds to 0.7-1.0 rather than 0.1-1.0. Verdict: RATIO_CI_OR_SUBGROUP_ARITHMETIC_IMPOSSIBILITY.
2. `chk-rr-alcohol-0-7` (`table_ratio_and_subgroup`). For RR 0.7 (95% CI 0.6-0.91), the geometric midpoint is 0.739 and the bound-rounding range 0.703 to 0.773 overlaps [0.65, 0.75]. Verdict: REPRODUCED_CLEAN.
3. `chk-rr-tbi-1-84` (`table_ratio_and_subgroup`). For pooled RR 1.84 (95% CI 1.54-2.20), the geometric midpoint is 1.841, matching 1.84. Verdict: REPRODUCED_CLEAN.
4. `chk-rr-diabetes-1-6` (`table_ratio_and_subgroup`). For RR 1.6 (95% CI 1.5-1.8), the geometric midpoint is 1.643 (range 1.592 to 1.693), overlapping [1.55, 1.65]. Verdict: REPRODUCED_CLEAN.
5. `chk-hr-vascular-0-5` (`table_ratio_and_subgroup`). For vascular dementia HR 0.5 (95% CI 0.3-0.8), the geometric midpoint is 0.490, matching 0.5 within rounding bounds. Verdict: REPRODUCED_CLEAN.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Under standard symmetric log-scale confidence interval construction, a 1-decimal point estimate of 0.8 with an upper bound of 1.0 constrains the lower bound to lie near 0.6 or 0.7 (yielding geometric midpoints of 0.775 or 0.837). Substituting 0.1 shifts the geometric midpoint down to 0.316, creating a gap of 0.353 between the maximum bound-rounding midpoint (0.397) and the minimum point-rounding bound (0.750).

Two additional numerical observations in the text and Table 1 were checked outside the kernel count. First, in `para1090`, the metformin meta-analysis result `HR 0·8, 95% CI 0·4-0·9` has geometric midpoint 0.600 (asymmetric relative to 0.8), but primary-source lookup confirms Campbell et al. (J Alzheimers Dis 2018) literally published `HR 0.76 (95% CI 0.39 to 0.88)`, which rounds to 0.8 (0.4-0.9) at one decimal place; the reference tag in `para1090` (`bib100`) points to Sabia et al. (BMJ 2019) rather than Campbell et al. (2018). Second, in Table 1 (`tbl1`), Levin unweighted PAF calculations for Social isolation (`RR 1.6`, `prevalence 11.0%`) and Physical inactivity (`RR 1.4`, `prevalence 17.7%`) yield 6.19% and 6.61% rather than the printed 4.2% and 9.6%. Across the other ten rows of Table 1, Weighted PAF equals `Unweighted PAF * 0.3683` (`39.7 / 107.8`), whereas Social isolation prints `4.2%` unweighted / `3.5%` weighted (`9.6 * 0.3683 = 3.54%`) and Physical inactivity prints `9.6%` unweighted / `1.6%` weighted (`4.2 * 0.3683 = 1.55%`), indicating a row swap between those two entries.

## Falsification Checks & Alternative Explanations

Before confirming `chk-hr-ideal-cvh-0-8`, we tested whether `0.1-1.0` could represent an exact or profile-likelihood interval, a Bayesian credible interval, or rounding from the primary study. Checking Pase et al. (2016) directly ruled out asymmetric estimation: the source reported Cox proportional hazards `HR 0.80, 95% CI 0.67-0.97`, which is symmetric on the log scale (`sqrt(0.67 * 0.97) = 0.806`). Thus `0·1-1·0` is a transcription or typesetting discrepancy for `0·7-1·0`. By contrast, the metformin interval `0·8 (0·4-0·9)` was excluded from the confirmed defect count because it accurately rounds the published Campbell et al. (2018) interval `0.76 (0.39-0.88)`.

## Limitations & Scope of Verdict

The confirmed verdict rests on the log-scale midpoint arithmetic of `HR 0·8, 95% CI 0·1-1·0` in `para980`, corroborated against Pase et al. (2016). Four comparator ratios in the same report reproduce cleanly. The Table 1 PAF arithmetic discrepancy and the `bib100` citation mismatch are documented as secondary observations and were not scored by a separate kernel module. No primary dataset or UK Biobank/HSE individual-level communality calculation was re-run.

# Audit Report: Healthy lifestyle, endoscopic screening, and colorectal cancer incidence and mortality in the United States: A nationwide cohort study.

- Work ID: `nutr-pmc7886195`
- Track: `nutrition-epi`
- DOI: `10.1371/journal.pmed.1003522`
- PMCID: `PMC7886195`
- Journal: PLoS medicine

## Target Work & Canonical Source Anchors

- `pmc_pmc7886195` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7886195&retmode=xml` (SHA-256: `8e2b5b3ee90564f2896caeabbdfc48afa0087e47ea91e184fc386da976a49d0a`)

The target paper reports a pooled analysis of two US prospective cohorts (the Nurses' Health Study and the Health Professionals Follow-up Study). The Results section states 118,748 participants, a median of 26 years of follow-up, 2,827,088 person-years, 2,836 incident colorectal cancer (CRC) cases and 1,013 CRC deaths. Table 1 reports person-years and standardized characteristics by endoscopic screening status (nonendoscopic or endoscopic) and by healthy lifestyle score. Table 2 reports population-attributable risk (PAR) estimates. The precheck counted two tables, three figures and 19 supplementary files. None of the supplementary files are in the local cache, so supplementary content is outside this audit. The analysis below uses the JATS XML text, Table 1, Table 2 and the numerical statements in the Results text.

## Audited Claims & Verbatim Quotes

Table 1 header and person-year row (printed):

> Nonendoscopic screening (1,661,951 person-years, 59%) Endoscopic screening (1,165,137 person-years, 41%) ... Person-years (% within group) 40,813 (2) 603,843 (36) 195,339 (12) 25,379 (2) 383,484 (33) 180,278 (15)

Results, total follow-up (printed):

> In the 2 cohorts of 118,748 participants with a median of 26 years (2,827,088 person-years) of follow-up

Results, exposure split (printed):

> Overall, 41% and 59% of person-years occurred in the endoscopic screening and non-screening groups, respectively.

Results, incidence hazard ratios for the healthy lifestyle score (printed):

> an HR for CRC incidence of 0.85 (95% CI, 0.80 to 0.90) in the screening group and 0.85 (95% CI, 0.81 to 0.88) in the non-screening group

Results, overall endoscopic screening hazard ratio (printed):

> Overall, endoscopic screening was associated with an HR for CRC incidence of 0.53 (95% CI, 0.49 to 0.58)

Methods, model specification (printed):

> Multivariable Cox proportional hazards regression was used to calculate the HRs and 95% CIs while adjusting for age, calendar period, sex, ethnicity, current multivitamins use, regular

Methods, PAR formula (printed, as typeset in the XML):

> we calculated the PAR for healthy lifestyle using the following approximate formula: P A R = sum P i (HR i - 1) / (sum P i (HR i - 1) + 1)

The Methods also state that the RR estimates used in the PAR are obtained from multivariable pooled logistic regression models, which are a different model family from the Cox models that produce the printed hazard ratios.

## Deterministic Forensic Verification

Three checks were run and each reproduced within rounding. All values below are either printed in the paper (marked printed), derived by arithmetic from printed values (marked derived), or read off a figure image (none were used).

Check chk-1 (supplement_conservation, denominator_conservation). The printed group totals are 1,661,951 person-years (nonendoscopic) and 1,165,137 (endoscopic), both printed. Their sum is 2,827,088 (derived), which equals the total printed in the Results. The shares are 58.79% and 41.21% (derived). The printed 59% and 41% reproduce. The declared number of missing or excluded person-years is zero, as the paper does not declare any. The check reproduces.

Within the same denominators, the six printed cell percentages in Table 1 were recomputed as count divided by group total (derived): nonendoscopic score 0 at 2.46%, score 2 at 36.33%, score 4 at 11.75%; endoscopic score 0 at 2.18%, score 2 at 32.91%, score 4 at 15.47%. Each lies within the printed integer rounding interval (for example, the printed 36 corresponds to the interval [35.5, 36.5)). These percentages are supporting evidence for chk-1 and are not counted as separate checks.

Check chk-2 (table_ratio_and_subgroup, log_ratio_ci_midpoint, nonscreening HR). Printed values: HR 0.85, lower bound 0.81, upper bound 0.88, 95% CI. The geometric midpoint of the bounds is exp((ln 0.81 + ln 0.88)/2). Allowing each printed bound and the printed point estimate to vary by plus or minus half a unit in the second decimal (derived), the geometric midpoint ranges over [0.8393, 0.8493]. The printed point estimate's rounding interval is [0.845, 0.855). The two intervals overlap on [0.845, 0.8493], so the printed values are consistent.

Check chk-3 (table_ratio_and_subgroup, log_ratio_ci_midpoint, overall screening HR). Printed values: HR 0.53, 95% CI 0.49 to 0.58. The geometric midpoint over the rounding box is [0.5281, 0.5381] (derived). The printed point estimate's rounding interval is [0.525, 0.535). The overlap [0.528, 0.535) is non-empty, so the printed values are consistent.

Checks chk-2 and chk-3 are symmetry tests on printed interval arithmetic. They confirm the printed numbers are internally coherent. They do not test the underlying model.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the two-group denominator used in chk-1 and the direction of the PAR formula as typeset in the Methods.

PAR recomputation from printed values was attempted for the endoscopic screening row of Table 2 (printed PAR 32%, 95% CI 31 to 33 for incidence; printed PAR 34%, 95% CI 29 to 39 for mortality). Using the printed overall HR for incidence (0.53) and the non-screened prevalence of 58.79% (derived), the Methods formula gives a PAR of 34.27% (derived). Allowing the printed HR to vary over its rounding interval [0.525, 0.535) gives a range of 33.82% to 34.72% (derived). This range does not contain the printed 32% or its interval. For mortality, the printed HR 0.49 gives 37.96% (derived). This value lies inside the printed 29 to 39 interval but about 4 points above the printed point estimate of 34%, and the rounding range of the HR gives 37.49% to 38.43% (derived).

The value that would reproduce the printed incidence PAR of 32% under the same formula and prevalence is an RR of 1.80 (derived; 1.76 for 31% and 1.84 for 33%). The printed Cox HR implies an RR of 1.89 (derived, 1/0.53). The two numbers differ, and the Methods say the PAR uses logistic-model RR estimates that are not printed. The PAR values are therefore not recomputable from the printed numbers in this paper. This is recorded as a discrepancy that was not counted.

## Falsification Checks & Alternative Explanations

Alternative explanation 1: the PAR inputs are logistic-model relative risks rather than the printed Cox hazard ratios. This explains the gap in the PAR recomputation without any error in the printed numbers. The logistic RR values are not printed and were not available in the cache.

Alternative explanation 2: Table 1 prints only three healthy lifestyle score columns per exposure group (scores 0, 2 and 4) although the footnote defines a 0 to 5 score. The printed person-year counts in those columns sum to 839,995 (nonendoscopic) and 589,141 (endoscopic) (derived), not to the group totals. The printed percentages in each group sum to 50 (derived). The missing half of the person-years is consistent with the omitted score columns, but the omitted columns are not printed, so a complete count-sum reconciliation cannot be performed. This is recorded as a printed-table scope limitation and was not counted as a conservation failure.

Alternative explanation 3: the healthy lifestyle prevalence for score 4 and score 5 in Table 2 cannot be checked against Table 1 because the scores 1, 3 and 5 are not printed in Table 1. The weighted score-4 share from the printed group columns lies within [12.7%, 13.7%] (derived), and the Table 2 difference between the 17% (score 4 or more) and 3% (score 5) rows implies about 14%. These are consistent within rounding. No discrepancy is claimed.

Falsification checks: the midpoint symmetry checks would have flagged an arithmetic impossibility if the printed point estimate fell outside the geometric midpoint range, and none did. The denominator check would have flagged a sum that differed from the printed total, and none did.

## Limitations & Scope of Verdict

This verdict covers the three checks listed above. It does not cover the 19 supplementary files, the PAR values in Table 2 and Figure 2 or 3, the subsite and stage analyses, or any figure-read values. No value in this report was read off a figure image. The verdict is REPRODUCED_CLEAN because at least two substantive checks reproduced within rounding. It makes no statement about the causal interpretation of the hazard ratios, the screening exposure definition, or the validity of the cohort measurements. The two mid-point checks are symmetry tests on printed interval arithmetic and carry less information than the denominator check. Every number in this report was either printed in the source, derived by arithmetic in this audit, or stated as a range from rounding of printed values.

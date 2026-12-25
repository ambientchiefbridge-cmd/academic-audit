# Audit Report: Remdesivir for Severe Coronavirus Disease 2019 (COVID-19) Versus a Cohort Receiving Standard of Care.

- Work ID: `appl-pmc7454434`
- Track: `applied-econ`
- DOI: `10.1093/cid/ciaa1041`
- PMCID: `PMC7454434`
- Journal: Clinical infectious diseases : an official publication of the Infectious Diseases Society of America

## Target Work & Canonical Source Anchors

- `pmc_pmc7454434` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7454434&retmode=xml` (SHA-256: `b04cd70b221356a8abdcf977f3c747a89eb9177195980e1220f9bf0178e2871f`)
- `ctgov_nct04292899` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT04292899` (SHA-256: `70e10b7f14d2818b2c3cf5e9db063efa671605e983c762c9e065c9ae01130ae8`); not compared in this audit

The target is a comparative analysis of hospitalised adults with severe COVID-19. A phase 3 remdesivir trial cohort (N = 298 before weighting; 312 after) is compared with a retrospective standard-of-care cohort (N = 816 before weighting; 818 after). The primary outcome is recovery at day 14 on a 7-point ordinal scale, and the key secondary outcome is death at day 14. Estimates come from a stabilized inverse probability of treatment weighted logistic regression with stepwise model selection. The analysed material is the published article: Table 1 (scale definitions), Table 2 (demographics before and after weighting), Table 3 (adjusted odds ratios) and the abstract. The supplement was not downloaded.

## Audited Claims & Verbatim Quotes

The audit tested the 21 adjusted odds ratios and 95% confidence limits printed in Table 3: ten recovery odds ratios and eleven death odds ratios, one check per row, with rows with "NA" excluded. Each ratio and both limits were bound to the printed Table 3 text. The methods statement used for each check is the abstract sentence "Stabilized inverse probability of treatment weighted multivariable logistic regression was used to estimate the treatment effect".

The abstract's main results (aOR 2.03, 95% CI 1.34 to 3.08, P < .001 for recovery; aOR 0.38, 95% CI .22 to .68, P = .001 for death) are identical to the remdesivir row of Table 3. The statement that 62% reduced odds of death is 1 minus 0.38, which is 0.62. The abstract's weighted cohort sizes (312 and 818) match the column headers of Table 2.

## Deterministic Forensic Verification

Twenty-one log-scale midpoint checks were sealed (chk-1 to chk-21). For each row, the odds ratio was compared with the geometric midpoint of its printed limits, sqrt(lower x upper), at two decimal places. All 21 pass the kernel. For six rows the naive midpoint rounds to a different second decimal than the printed ratio: recovery for age 40 to 64 (printed 2.28; midpoint 2.2863), recovery for baseline score 4 (0.81; 0.8050), recovery for biologic agent (0.17; 0.1761), death for remdesivir (0.38; 0.3868), death for age 40 to 64 (0.33; 0.3367) and death for cardiovascular disease (2.23; 2.2356). In each of these rows the printed limits are rounded to two decimals, so each limit can be up to 0.005 away from its true value. Allowing for that, the midpoint of the true limits can lie in a range that includes the printed ratio: for 2.28 the range is 2.2810 to 2.2915, and for 0.38 it is 0.3810 to 0.3926. These six rows are therefore within rounding and are not findings.

Rows were also checked against their own limits: every printed ratio lies inside its interval. The P values were not sealed as checks, because the article does not print the standard errors and the stepwise selection is not described in enough detail to recompute them.

The abstract's four weighted proportions were examined but not sealed, because the article describes them as results of an inverse-probability-weighted model. Two of them correspond to whole numbers of patients over the printed weighted cohort sizes (232 of 312 for 74.4%; 483 of 818 for 59.0%; 102 of 818 for 12.5%). The remdesivir death proportion of 7.6% does not: over 312 the nearest whole numbers give 7.4% (23 deaths) and 7.7% (24 deaths), and over the unweighted 298 they give 7.4% and 7.7%. That is expected if the figure is a weighted estimate, and the article does not state the weighted death count, so the proportion is recorded as inconclusive and is not a finding. The crude odds ratio implied by the weighted death proportions is about 0.58, which differs from the adjusted 0.38; the adjusted model conditions on covariates and the weighted crude proportions do not, so this difference is not a deterministic inconsistency and is not sealed.

Table 2 percentage blocks were checked by hand. Several blocks sum to 99 or 101 because of rounding, which is consistent with the printed footnote structure. No block contains counts, so no count reconciliation was possible.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The article's claim depends on the adjusted odds ratio, not on a crude count. The counterfactual question is therefore how far a printed ratio can move before its limits stop containing it. For each sealed row the printed limits are the only available quantities, so the sensitivity analysis is the rounding analysis above: a ratio is consistent with its limits whenever the printed limits, each taken at its rounding extreme, allow a midpoint that rounds to the printed value. No row required a limit outside its rounding range to be consistent.

For the death odds ratio for remdesivir (0.38, limits 0.22 and 0.68), moving the lower limit by 0.005 moves the geometric midpoint by about 0.004, and moving the upper limit by the same amount moves it by about 0.001. The printed ratio therefore sits near the boundary between 0.38 and 0.39 at two decimals, which is why this row is among the six within-rounding cases above. For the recovery odds ratio for remdesivir (2.03, limits 1.34 and 3.08), the range of midpoints allowed by rounding the limits is 2.026 to 2.037.

No counterfactual value was needed to explain a printed number. The article's principal conclusion does not depend on any single row: the remdesivir recovery and death rows both have limits that exclude 1.0.

## Falsification Checks & Alternative Explanations

The alternative explanation for a mismatch between a printed ratio and its limits is rounding or a different interval method, such as a profile-likelihood or asymmetric interval. The article does not disclose an asymmetric method, so the checks assume symmetry on the log scale. Under this assumption all 21 rows pass.

A second alternative is that the adjusted ratio differs from the crude ratio because of covariate adjustment and non-collapsibility of the odds ratio. This is not testable from the printed Table 2 proportions, which are weighted, and it is recorded as an explanation rather than a finding.

A third alternative is that the abstract's proportions were computed with the unweighted cohort sizes of 298 and 816 from Table 2 before weighting. Over those sizes, 74.4% and 59.0% do not correspond to whole numbers of patients, and 7.6% does not either, so the printed proportions are not consistent with unweighted counts. This supports reading them as weighted estimates, which the article describes, and no finding is asserted.

## Limitations & Scope of Verdict

The verdict covers the printed Table 3 odds ratios and limits, the abstract's matching statements and the Table 2 headers. It does not cover the P values, which are not sealed; the weighted proportions in the abstract, which are inconclusive; the Table 2 percentage blocks, which contain no counts; the supplement, which was not downloaded; or the registry record NCT04292899, which was not compared with the publication in this audit. The verdict does not assess the causal design, the choice of covariates, the stepwise selection, or the comparability of the trial and retrospective cohorts, which are outside a deterministic recomputation.

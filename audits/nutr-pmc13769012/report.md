# Audit Report: Exercise imprints a persistent tumor intrinsic suppressive state in colorectal cancer.

- Work ID: `nutr-pmc13769012`
- Track: `nutrition-epi`
- DOI: `10.1016/j.isci.2026.118117`
- PMCID: `PMC13769012`
- Journal: iScience

## Target Work & Canonical Source Anchors

- `pmc_pmc13769012` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13769012&retmode=xml` (SHA-256: `2283a742c28a0937fdc66646d4184c6082af68b7a641a6fae4a4da2d603be6a0`)

The target study is a 2026 iScience research article reporting that aerobic exercise training in mice slowed subcutaneous colon tumor growth (CT26 in BALB/c, MC38 in C57BL/6, CT26 in athymic NUDE mice), reduced lung luciferase signal, and was followed by a set of tumor microRNA, Dicer and metabolite measurements. A second strand of the paper is a human survival analysis of DICER1 expression in six colorectal cancer cohorts. The canonical source is the PMC JATS full text listed above. The cached XML holds one table, a STAR Methods key resources table with no numeric results. The statistics appear in figure legends, running text and Methods. Supplementary Figures S1 and S2 and Tables S7 to S10 were not retrieved, so no value printed only in a supplement was tested.

## Audited Claims & Verbatim Quotes

The audited claims are the pooled human survival estimate (hazard ratio 0.79, 95% CI 0.68 to 0.91, p = 0.001), the per-cohort hazard ratios and intervals for cohorts A to D, and the heterogeneity statistic (Q = 2.77, p = 0.74). The pooled estimate is quoted from the Results paragraph: "the pooled estimate was significant (hazard ratio 0.79, 95% confidence interval 0.68 to 0.91, p = 0.001)". The Figure 6 legend gives the same pooled values with the heterogeneity statistic: "pooled HR 0.79 (95% CI 0.68 to 0.91), p = 0.001, with no detectable heterogeneity (I 2 = 0%, Q = 2.77, p = 0.74)". The cohort lines read "(A) Sveen 333 ... HR = 0.94 (95% CI 0.57 to 1.55), log rank p = 0.038", "(B) TCGA 174 ... HR = 0.75 (95% CI 0.36 to 1.56), log rank p = 0.040", "(C) Marisa 566 ... HR = 0.73 (95% CI 0.53 to 1.01), log rank p = 0.008" and "(D) Martineau 124 ... HR = 0.68 (95% CI 0.44 to 1.03), log rank p = 0.067". The legend adds: "The log rank p values are those of the analyses shown in the panels; hazard ratios and 95% confidence intervals were obtained by independent re-analysis of the primary public data". The Results paragraph on the same cohorts states: "in the independent re-analysis no single cohort reached significance, the association being significant only when the six cohorts were pooled."

## Deterministic Forensic Verification

Five checks were run and sealed, all with the `log_ratio_ci_midpoint` mode of `table_ratio_and_subgroup`. Of these, one checks the pooled hazard ratio with its printed p value, and four check the cohort hazard ratios against their printed intervals. Each check passed. The kernel ran on the printed values with printed precision, and each passing check is recorded in `proof.json`.

Values computed for this report, outside the kernel:

- Pooled estimate. The log-scale midpoint of 0.68 and 0.91 is 0.7866 (range over the rounding bounds of the printed interval 0.7816 to 0.7917), which rounds to the printed 0.79. The Wald standard error from the interval is 0.07433. The implied z is -3.17 and the two-sided p is 0.0015, with a range of 0.0007 to 0.0031 over the rounding bounds. The printed p = 0.001 lies inside that range, so the pooled p agrees with its interval within rounding.
- Heterogeneity. A chi-square statistic of Q = 2.77 on 5 degrees of freedom (six cohorts less one) gives p = 0.7354 at the printed Q, and p runs from 0.7346 to 0.7362 across the rounding bounds of Q. The printed p = 0.74 agrees with that value within the half-unit of the second decimal. I2 = max(0, (Q - df) / Q) = 0%, as printed. This check was not sealed because six is printed as a word and cannot be bound to a numeric input for df.
- Cohort midpoints. The geometric midpoints of the printed intervals are 0.9399 for cohort A (printed 0.94), 0.7494 for B (printed 0.75), 0.7316 for C (printed 0.73) and 0.6732 for D (printed 0.68). The rounding range for cohort D is 0.6677 to 0.6787, which overlaps the printed HR range of 0.675 to 0.685. All four rows are consistent within the rounding of the printed values.

Values printed only as statements, not recomputable from this source: overall survival p = 0.0541 (n = 5 vs 6, no event times), body weight loss p = 0.0586 (no test statistic or group means), viability p = 0.0588 (n = 12 vs 12, no means or SD), miR-542-3p p = 0.0535 and p = 0.0591 (no group n for the miRNA panels), lung weight p = 0.093 and p = 0.1, EV spleen p = 0.07, and DROSHA and XPO5 survival p = 0.002, 0.078 and 0.025 (no hazard ratios printed). These are listed here and in the Falsification section with the reason each cannot be tested. Figure asterisks were not converted to p values, since the figures were not retrieved as data.

Counts were checked by hand. The miRNA panel reports 19 assays: 3 not detected and 16 detected, of which 6 were lower, 1 showed a trend (p = 0.0535) and 9 were unchanged. Those parts sum to 16 and 19 as stated. The CT26 group sizes in Figure 1A (trained 9, untrained 10) and Figure 1B (untrained 10, trained 9) match in both panels. No percentage in the Results reproduces from a count, so no count-percentage check applies.

Totals: rows run 5 (pooled ratio with p, cohorts A to D), passed 5, sealed 5. By-hand recomputations not sealed: 1 (Q to p), 4 (survival Wald p values), 1 (miRNA count sum). Checks reported by `verify` are taken from its output after the final seal.

![Mechanism diagram](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

The mechanism diagram traces the checked quantities: the pooled estimate and its interval, the four cohort intervals, and the two groups of values that come from different analyses. The paper's claim that low DICER1 expression predicts better outcome depends on two analyses. The first gives the hazard ratio and interval from the independent re-analysis. The second gives the log-rank p value from the R2 panel analyses. The legend and the Results text both state this.

Sensitivity of the pooled result to rounding: across the rounding bounds of the printed pooled hazard ratio and interval, the two-sided p value ranges from 0.0007 to 0.0031, and the printed p of 0.001 lies inside that range. Every rounding combination keeps the upper interval limit between 0.905 and 0.915, below 1, so the pooled association stays on the same side of the null at every bound. The pooled conclusion is therefore unchanged by rounding.

Sensitivity of the single-cohort significance claim: with each printed interval, the Wald p value for cohort A is 0.81 (range 0.79 to 0.83), for cohort B 0.44 (0.43 to 0.46), for cohort C 0.056 (0.046 to 0.067) and for cohort D 0.076 (0.065 to 0.087). At the printed values none of the four is below 0.05 under the Wald test; the rounding range for cohort C reaches 0.046, so that one is close to the threshold. The printed log-rank p values (0.038, 0.040, 0.008 and 0.067) are therefore not reproduced by the Wald test on the printed intervals. The paper attributes the difference to a different analysis (see Falsification Checks). No value was substituted for a printed p value in any sealed check.

For the TOP2A panels in Figure 3, the Marisa hazard ratio of 1.45 (95% CI 1.05 to 2.01) gives a Wald p of 0.025 (range 0.022 to 0.028) against the printed log-rank p of 0.014. This is the same kind of gap and was not sealed.

## Falsification Checks & Alternative Explanations

Methods quotes. The pooled estimate was obtained by "fixed-effect inverse-variance meta-analysis on the log hazard-ratio scale, with heterogeneity quantified by Cochran Q and I2". Each cohort hazard ratio "was estimated by Cox proportional-hazards regression with the corresponding 95% confidence interval, and group differences were tested by the log rank test". These statements name the two tests, so the printed p values and intervals have stated sources.

Alternative explanation for the log-rank gap. The legend states that the log-rank p values come from the analyses shown in the R2 panels, and that the hazard ratios and intervals come from an independent re-analysis. The footnote states that "group sizes in the re-analysis ... differ from those in the R2 panels for some cohorts because the samples with survival annotation available in the primary repositories are not identical". Because the two statistics come from different sample sets, a Wald p computed from the re-analysis interval need not match the R2 log-rank p. The per-cohort group sizes in the re-analysis are printed only in the forest plot, which was not retrieved as data, so this explanation could not be tested against the sample sizes. The four log-rank p values are therefore listed as unsealed, not as findings.

Sealed rows and falsification. For the pooled estimate and each cohort, the interval midpoint and the printed estimate agree within the rounding of the printed values. No kernel check failed, so no finding was sealed, and no benign alternative (other denominator, df or correction) was needed to clear one. The heterogeneity p was checked by hand and agrees within the printed precision.

Text-only claims not tested. The Results say higher TOP2A expression was "associated with improved clinical outcome in two cohorts (Figures 3J-3L)", while the Figure 3 legend adds a third cohort (Marisa) with the same direction. This is a wording difference about the number of cohorts, not a numeric discrepancy, and it was not sealed. The text also reports p = 0.0541 for overall survival in a five-versus-six mouse comparison, p = 0.0586 for body weight and p = 0.0588 for viability. None of these has a printed test statistic, event count or group summary that would allow recomputation.

## Limitations & Scope of Verdict

This verdict covers the five sealed checks and the by-hand values listed above. It does not cover the mouse experiments, whose statistics are printed as asterisks in the figures and whose underlying means, SDs and animal-level values were not retrieved. It does not cover the supplementary figures S1, S2 and S2F-S2G, the supplementary tables, or the metabolomics data, which were not retrieved. The verdict does not test the interpretation of the survival association or of the metabolite signature, and it does not evaluate the mechanistic claims about Dicer, serine or mitochondrial substrate use.

The checks show that the printed pooled estimate, its interval and its p value agree with one another, and that the four printed cohort intervals are centred on their printed estimates. They do not show that the log-rank p values in the R2 panels are correct, since those could not be reproduced from printed values. Reviewers who want to test those p values need the R2 sample sets and the re-analysis group sizes from the forest plot.

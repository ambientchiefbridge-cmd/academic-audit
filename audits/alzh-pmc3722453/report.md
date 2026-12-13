# Audit Report: N-truncated amyloid β (Aβ) 4-42 forms stable aggregates and induces acute and long-lasting behavioral deficits

- Work ID: `alzh-pmc3722453`
- Track: `alzheimers-neuro`
- DOI: `10.1007/s00401-013-1129-2`
- PMCID: `PMC3722453`
- Journal: Acta Neuropathologica

## Target Work & Canonical Source Anchors

- `pmc_pmc3722453` (`jats_xml`): PMC full-text XML of the published article (cached as `PMC3722453_fullText.xml`).

The target is a 2013 original paper on N-truncated amyloid-β 4-42. It reports in vitro aggregation assays (thioflavin T, transmission electron microscopy, circular dichroism, dynamic light scattering and NMR monomer consumption), primary cortical neuron toxicity, working memory after intraventricular injection of 50 pmol peptide into wild-type mice, and a transgenic line (Tg4-42) with hippocampal CA1 neuron counts by unbiased stereology and Morris water maze performance at 3, 8 and 12 months. The paper has no printed tables and seven figures. Its statistical content is in the Results text, which prints F statistics with degrees of freedom and p-values.

The precheck recorded no supplement. The Statistical analysis section names GraphPad Prism 5.04 and SPSS 17.0 and states that data are given as mean ± SEM. The group sizes are stated as n = 3 to 4 per group for the stereology and n = 10 to 15 mice per group for the water maze.

Numbers quoted from the Methods and Results are printed values unless the text marks them as derived. Values computed for this audit are labelled as derived in the sections below.

## Audited Claims & Verbatim Quotes

Claim 1 concerns the main effect of day in the acquisition phase of the Morris water maze. Quoted from the source: "two-way repeated measures ANOVA, main effect of days : Escape latency: F (4,320) = 26.920; p < 0.001; Path length: F (4,320) = 28.148; p < 0.001".

Claim 2 concerns the swimming-speed test across the five acquisition days. Quoted from the source: "(Fig. 6 d-f, two-way repeated measures ANOVA, F (4,320) = 0.596; p < 0.666)".

Claim 3 concerns the genotype effects on escape latency and path length. Quoted from the source: "two-way repeated measures ANOVA, F (2,80) = 4.905; p = 0.010" and "two-way repeated measures ANOVA F (2,80) = 3.027; p = 0.054".

Claim 4 concerns the genotype-by-age interaction on escape latency and path length. Quoted from the source: "Escape latency: F (2,80) = 0.718; p = 0.491; Path length: F (2,80) = 0.297; p = 0.744".

Claim 5 concerns the probe-trial MANOVA on target-versus-opposite preference ratios. Quoted from the source: "MANOVA, F (2,75) = 5.682; p = 0.005" and "MANOVA, F (2,75) = 4.204; p = 0.019".

Claim 6 concerns the age main effect on escape latency. Quoted from the source: "two-way repeated measures ANOVA, F (2,80) = 3.982; p = 0.022".

Claim 7 concerns the hippocampal CA1 neuron loss in Tg4-42 mice. Quoted from the source: "Hemizygous Tg4-42 showed a 38 % neuron loss (mean = 178,000, SEM ± 9,083; p = 0.01) that was even more pronounced in homozygous Tg4-42 mice with a 66 % decline (mean = 97,600, SEM ± 14,300, p = 0.001) compared to WT controls (mean = 282,700, SEM ± 15,670) at 8 months of age". The same paragraph reads "Hemizygous 12-month old Tg4-42 mice (mean = 144,100, SEM ± 9,540) displayed a 49 % neuron loss compared to same age WT (mean = 291,100, SEM ± 37,530) controls" and "Between 8 and 12 months, the neuron loss in hemizygous mice increased by 23 %."

## Deterministic Forensic Verification

Nine F tests with printed degrees of freedom were recomputed as upper-tail F probabilities. Each recomputed p-value agrees with the printed value or inequality to three decimal places. All nine checks reproduced and the verdict is REPRODUCED_CLEAN.

Check chk-1 (F(4,320) = 26.920) recomputes to p below 0.0001, consistent with the printed p < 0.001. Check chk-2 (F(4,320) = 28.148) also recomputes to p below 0.0001. Check chk-3 (F(4,320) = 0.596) recomputes to p = 0.6658, which rounds to the printed 0.666; the printed inequality "p < 0.666" is therefore true but is written with a less-than sign where an equals sign would be the usual form. Check chk-4 (F(2,80) = 4.905) recomputes to p = 0.0098, printed 0.010. Check chk-5 (F(2,80) = 3.027) recomputes to p = 0.0540, printed 0.054. Check chk-6 (F(2,80) = 0.718) recomputes to p = 0.4908, printed 0.491. Check chk-7 (F(2,75) = 5.682) recomputes to p = 0.0050, printed 0.005. Check chk-8 (F(2,75) = 4.204) recomputes to p = 0.0186, printed 0.019. Check chk-9 (F(2,80) = 3.982) recomputes to p = 0.0225, printed 0.022.

The degrees of freedom are internally consistent across the water-maze tests. The error df of 320 equals four times 80, which matches a 5-day within-subject factor with 80 error degrees of freedom for the between-subject terms. The MANOVA tests use 75 denominator degrees of freedom, which suggests a different number of mice in the probe analysis. The checks treat the MANOVA statistics as F tests because the paper prints them in F form.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the three steps of the F-test recomputation: printed F and degrees of freedom, recomputed upper-tail p-value, and the printed p-value or inequality. The recomputation is deterministic given the F statistic and degrees of freedom, so no sensitivity range is needed for the verdict; the printed statistics are rounded to three decimals and each recomputed p-value falls inside the rounding interval of its printed value.

Several neuron-count statements in the text were compared with the printed group means and standard errors. These comparisons are not counted as checks. They are recorded here so that a reader can see them.

The text states that hemizygous Tg4-42 mice at 8 months showed a 38 percent neuron loss relative to wild-type controls. From the printed means, 178,000 against 282,700, the derived loss is 37.04 percent. With each printed mean allowed a half-hundred rounding interval, the derived loss lies between 37.01 and 37.06 percent, so the printed 38 percent is not reached by rounding. The homozygous 66 percent figure derives to 65.48 percent (range 65.45 to 65.50), so the printed value is at the upper edge of the rounding range. The hemizygous 12-month figure of 49 percent derives to 50.50 percent (range 50.47 to 50.52), which the printed value does not match.

The statement that neuron loss in hemizygous mice "increased by 23 %" between 8 and 12 months has several derived readings. The loss rose from 37.0 to 50.5 percent, a change of 13.5 percentage points. The mean neuron count fell by 19.0 percent, from 178,000 to 144,100. The 8-month mean is 23.5 percent above the 12-month mean. The printed 23 percent matches only the last of these, which uses the 12-month value as the base.

The one-way ANOVA reported for neuron counts (F = 39.07, df = 2, p = 0.001) was reconstructed from the printed means and standard errors, assuming three groups (wild-type, hemizygous and homozygous at 8 months), standard deviation equal to SEM multiplied by the square root of n, and every combination of n = 3 or 4 per group. The reconstructed F ranges from 45.1 to 49.1 across the eight combinations. The printed F of 39.07 is outside this range. The group membership and the per-group n are not printed, so this comparison is recorded but not counted.

## Falsification Checks & Alternative Explanations

Each of the nine checks was run with the methods quote required for the clean verdict and the model-adjustment field recorded. The Methods state that tests were unpaired t tests, one-way ANOVA with Bonferroni post hoc comparisons, two-way ANOVA or two-way repeated measures ANOVA, or MANOVA "as indicated", and no covariate is named. The omnibus F values are therefore uncorrected for multiple testing, and that is how they were recomputed.

Alternative explanations for the neuron-count discrepancies were considered. The percentages could be computed from a different wild-type control, from medians rather than means, or from unrounded values. A different wild-type reference does not match any printed WT mean in the text, and a median is not printed. Unrounded means cannot move the derived 8-month hemizygous loss out of the 37.01 to 37.06 range. The one-way ANOVA could include a different set of groups or unequal n outside the stated range of 3 to 4; the eight tested combinations within the stated range do not reproduce 39.07. These alternatives are not established by the audit.

Other points seen and not counted. The Y-maze one-way ANOVA (F = 19.98, df = 6) prints no error degrees of freedom, so its p-value was not recomputed. The two-way ANOVA values for quadrant effects (for example F = 29.12, df = 3) also print no error degrees of freedom, and they were not recomputed.

## Limitations & Scope of Verdict

The verdict covers the nine F tests printed in the Results text of the cached article, each with its degrees of freedom, and the methods statement on tests. It does not cover the raw Morris water maze, stereology or Western blot data, which were not available. It does not cover the supplementary figures S1 to S5 that the text cites, and the precheck recorded no supplement in the cache.

The REPRODUCED_CLEAN verdict means that the printed F statistics, degrees of freedom and p-values are arithmetically consistent with one another. It does not establish that the statistical models were appropriate, that the repeated-measures sphericity assumption held, or that the group sizes are correct. The neuron-count discrepancies listed above were not counted as checks and are not part of the verdict. They may reflect rounding, a reporting convention or a transcription issue, and the audit does not establish which.

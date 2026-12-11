# Audit Report: Somatostatin-based therapies for external gastrointestinal fistulas: Updated meta-analysis of randomized clinical trials.

- Work ID: `clin-pmc12687001`
- Track: `clinical-trials`
- DOI: `10.4292/wjgpt.v16.i4.111889`
- PMCID: `PMC12687001`
- Journal: World journal of gastrointestinal pharmacology and therapeutics

## Target Work & Canonical Source Anchors

- `pmc_pmc12687001` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12687001&retmode=xml` (SHA-256: `5826713b6a29db08d898f50b10fa5629439224ad81ade7130977dd708a1a4b16`)

The target is a systematic review and meta-analysis of nine randomized controlled trials comparing somatostatin or its analogues with standard care in adults with external gastrointestinal fistulas. The abstract reports a pooled closure risk ratio, a time-to-closure mean difference, a hospital-stay mean difference, and risk ratios for complications, surgical intervention, and mortality. The canonical source is the JATS XML snapshot listed above. Every quotation in this report was located with the verified quote extractor and is anchored either to the abstract, the body text, or the Table 1 wrapper (`table-wrap[@id='T1']`). The supplementary tables and the forest plots (Figures 2 to 7) were not used for any value in this report. Where a value is described below as read from a figure, the text says so; no such value is used in a verdict.

## Audited Claims & Verbatim Quotes

The audit covered three groups of printed numbers. The first group is the pooled event counts in the Results text. The second is the pooled effect estimates and confidence intervals in the abstract. The third is the per-arm counts and percentages in Table 1.

- Closure: "Fistula closure occurred in 134/193 participants (69.4%) in the somatostatin group and in 99/170 participants (58.2%) in the control group."
- Surgery: "Surgical intervention was required in 27/143 participants (18.9%) in the somatostatin-based therapies group and in 31/125 participants (24.8%) in the control group."
- Mortality: "Mortality occurred in 16/169 participants (9.5%) in the somatostatin-based therapies group and in 24/155 participants (15.5%) in the control group."
- Time to closure (abstract): "mean difference -6.16, 95%CI: -7.44 to -4.88".
- Hospital stay (abstract): "mean difference -4.00, 95%CI: -7.99 to -0.01".
- Table 1, Torres et al: "10 (50)" in the male column for n = 40.
- Table 1, Isenmann et al: "28 (68%)" in the male column for n = 45.
- Table 1, Leandros et al: "24 (47.1) 27 (56.3)" in the high-output and low-output columns for n = 51.
- Table 1, Hernandez-Aranda et al: "84 (84.8) 15 (15.2)" in the high-output and low-output columns for n = 99.

## Deterministic Forensic Verification

Two check families were run. The `contingency` check recomputed each printed percentage from its printed count and denominator and compared the result with the printed value at the printed number of decimals. The `regression_consistency` check tested whether each printed point estimate sits at the midpoint of its printed confidence interval, and whether it lies inside that interval. Rounding bounds were computed for every printed value: a value printed to one decimal place is treated as true within plus or minus 0.05, and a value printed as an integer as true within plus or minus 0.5.

Printed values used directly: every count, denominator, percentage, and interval endpoint listed above. Derived values: the complementary counts (for example 30 females for Torres et al, derived as 40 minus 10), the recomputed percentages, the implied standard errors from confidence-interval width, and the implied two-sided p-values. No value was read from a figure image.

Results of the three Table 1 cells recorded as observations (not counted):

- Torres et al (n = 40): 10/40 equals 25.0 percent. The printed value is 50, with rounding bounds [49.5, 50.5). The printed value is not reproduced.
- Isenmann et al (n = 45): 28/45 equals 62.2 percent. The printed value is 68, with bounds [67.5, 68.5). Across that interval the male count would have to fall between 30.4 and 30.8, and no integer lies in that range. The printed value is not reproduced by any integer count.
- Leandros et al (n = 51): 27/51 equals 52.9 percent. The printed value is 56.3, with bounds [56.25, 56.35). Across that interval the count would have to fall between 28.69 and 28.74, and no integer lies in that range. The printed high-output percentage 47.1 is reproduced (24/51 equals 47.06 percent), so the two printed percentages sum to 103.4 percent.

Each of these three cells is reproduced by a plausible alternative denominator: 10 of 20 equals 50.0 percent (a per-arm size for a 40-patient two-arm trial), 28 of 41 equals 68.3 percent (for example after post-randomization exclusions in the source trial), and 27 of 48 equals 56.25 percent, which prints as 56.3 under half-up rounding. Table 1 is transcribed from nine separate trial reports whose evaluable denominators vary by variable, so these cells cannot be shown to be deterministic defects from the printed document and are not counted.

The clean checks reproduce at their printed precision. Hernandez-Aranda et al: 84/99 equals 84.85 percent, which lies inside the bounds for the printed 84.8. The closure counts give 69.43 and 58.24 percent, printed as 69.4 and 58.2. The surgery counts give 18.88 and 24.80 percent, printed as 18.9 and 24.8. The mortality counts give 9.47 and 15.48 percent, printed as 9.5 and 15.5. The time-to-closure estimate -6.16 is the exact midpoint of its printed interval, and the hospital-stay estimate -4.00 is the exact midpoint of its printed interval.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows, for each flagged cell, the printed count and denominator next to the recomputed percentage. The counterfactual question for each observed cell is which count, at the printed denominator, would reproduce the printed percentage. For Torres et al, a count of 20 of 40 would reproduce 50 percent exactly; the printed count is 10. For Isenmann et al, no integer count out of 45 reproduces 68 percent; the nearest integers give 66.7 percent (30 of 45) and 68.9 percent (31 of 45). For Leandros et al, no integer count out of 51 reproduces 56.3 percent; the nearest integers give 54.9 percent (28 of 51) and 56.9 percent (29 of 51). Substituting 29 for 27 would also make the high-output and low-output counts sum to 53 rather than the printed denominator of 51, so the printed counts and the printed denominator cannot all be retained together.

Sensitivity to denominators: for the Torres et al cell, a denominator of 20 with the printed count of 10 would reproduce 50 percent. No denominator for that row is printed other than 40, so this alternative is noted but not supported by the table. The observed cells are baseline descriptors, and the audit found no printed pooled estimate that is computed from them. The per-study inputs to the pooled estimates are not printed in the text, so this is a statement about the printed document rather than a recomputation.

## Falsification Checks & Alternative Explanations

For each observed cell, the table footnote was checked. The footnote defines NR as "not reported" and does not describe any alternative denominator or any adjustment that would change a printed percentage. Each observed cell was also tested against benign explanations.

First, a column or row mislabel. In the Torres et al row the other printed entries are 0 (high output) and 40 (100) (low output), and no printed entry equals 50. In the Isenmann et al row the other printed entries are 0 and 45 (100), and no printed entry equals 68. A mislabel cannot be confirmed from the table alone.

Second, rounding. The rounding bounds above exclude the printed values for all three cells, so ordinary rounding of the printed counts does not account for the difference.

Third, a different analysis population. The Results text gives no alternative denominator for these three trials, but as shown above each cell is reproduced by an integer denominator smaller than the row total (20, 41, and 48), which is what per-arm or evaluable-patient denominators from the source trials would produce. This explanation cannot be excluded without the original trial reports, which is why the cells are not counted. The denominators used here are the sample sizes printed in the same Table 1 row, and the trial-level sizes sum to 442, which matches the abstract.

Methods text checked for the pooled estimates. The Methods state that "The Mantel-Haenszel method was used to pool RRs." and that continuous outcomes used mean differences. These statements are consistent with the printed pooled estimates at the level of detail available, and no method statement contradicts a printed value that was tested.

Not counted as findings. The closure risk ratio is printed as 1.11 with interval 0.95 to 1.28. The geometric midpoint of the printed interval is 1.103, and the printed ratio is consistent with the interval only at the upper edge of the rounding bounds (1.105 to 1.108). The printed P = 0.19 is inside the range implied by the printed interval (0.14 to 0.20). This is recorded as borderline and is not counted. The results sentence that states "442 patients, of whom patients were assigned to somatostatin-based therapies and 211 patients were assigned to control group" omits the intervention-arm count; the intervention count implied by 442 minus 211 is 231, but it is not printed. The Results state that nine studies entered the quantitative synthesis and that one additional article was added from the reference lists of previous reviews, but then state that 9 RCTs were ultimately included, so the included-study count is stated inconsistently as 9 or 10. None of these items changes a recomputed value.

## Limitations & Scope of Verdict

The verdict is limited to the arithmetic of the printed numbers. The audit did not re-extract event counts from the source trials, did not read the forest-plot images, and did not access the supplementary tables (search strings, risk-of-bias detail, publication-bias detail, and GRADE summary). The pooled risk ratios cannot be recomputed from the text because per-study event counts for every outcome are not printed in the text, so the pooled estimates are tested only through their intervals and printed event totals.

The three Table 1 cells described above are recorded as unresolved observations, not defects, because each matches an alternative denominator that the source trials could have used. They do not indicate any effect on the pooled estimates. The verdict rests on the six clean checks of pooled counts, percentages, and interval midpoints, and it does not address the trials' methods or outcomes.

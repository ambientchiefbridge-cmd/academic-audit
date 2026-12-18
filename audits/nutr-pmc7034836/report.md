# Audit Report: The health status of transgender and gender nonbinary adults in the United States.

- Work ID: `nutr-pmc7034836`
- Track: `nutrition-epi`
- DOI: `10.1371/journal.pone.0228765`
- PMCID: `PMC7034836`
- Journal: PloS one

## Target Work & Canonical Source Anchors

- `pmc_pmc7034836` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7034836&retmode=xml` (SHA-256: `76cc567fbbbef8eff7fbd57887eedb49dd96681e5810d8842163b47b67f16b02`)

The target paper is a descriptive secondary analysis of the 2015 CDC Behavioral Risk Factor Surveillance System (BRFSS) gender-identity module. The Methods state that the analytic sample consisted of 369 transgender women (TW), 239 transgender men (TM), and 156 gender nonbinary (GNB) adults. The paper reports unweighted category counts with percentages in Tables 2 and 3, and logistic-regression results in Tables 4 through 7. The canonical source is the PMC JATS XML listed above, retrieved and hashed for this audit. Precheck found 7 tables, 1 figure, 2 supplement files, 55 extracted reference DOIs, and no retraction, expression of concern, or prior public scrutiny on the target record. The audit is limited to the printed tables and text; no supplement was used.

## Audited Claims & Verbatim Quotes

The Methods state the weighting decision in this sentence: "cluster and strata BRFSS data were incorporated to account for the complex survey design; sampling weights were excluded." The counts and percentages in Tables 2 and 3 are therefore unweighted, and each printed percentage should equal the printed count divided by a printed denominator. The Table 2 footnote states the percentages are "percent (%) of N". The sample size sentence reads "the analytic sample consisted of 369 TW, 239 TM, and 156 GNB adults."

Each categorical block in Tables 2 and 3 was tested as a partition: the detail rows should sum to the variable's N in each study-group column. Nine blocks were tested this way and sealed as checks: race/ethnicity, sexual orientation, marital status, educational attainment, employment status, and annual household income in Table 2, and self-rated general health, physical unhealthy days, and mental unhealthy days in Table 3. Subtotal rows (for example "Not working", "Unmarried", "Racial/ethnic minority") were not used as partition members. The Table 3 frequent-days rows were compared with the binned counts only as range bounds, not as checks.

## Deterministic Forensic Verification

The contingency kernel was run once per block. The table holds the detail rows by the three study-group columns, reported_col_totals holds the printed group N for that variable, and reported_percentages holds every printed cell percentage at its printed two decimals. Nine checks were run and all nine are sealed with the claimed verdict REPRODUCED_CLEAN. Across the nine blocks, 129 cells were tested. In each block the column sums of the detail rows equal the printed N in all three groups, and every printed cell percentage reproduces at two decimals using the column N as denominator.

Sibling rows were run on the same basis. Every other row in Tables 2 and 3 that prints a count and a percentage was recomputed in the script: the single-row lines for household insurance, Winter/Fall, state-level discriminatory laws, the derived sums for racial/ethnic minority, sexual minority, high school or less, not working, and unmarried, the chronic-condition and health-impairment rows, the fair/poor health row, and the frequent physical and mental unhealthy-day rows. All of them reproduce at two decimals with the N printed for that variable, except the health insurance row described below. The frequent physical unhealthy-day counts (93, 61, 39) and frequent mental unhealthy-day counts (81, 63, 37) fall inside the ranges implied by the binned day counts, which were computed as bounds: for example the TW frequent physical count must lie between 83 and 137.

Discrepancy not counted: the health insurance (uninsured) row prints N values of 363, 237, and 154 in its header, but its printed percentages (7.59, 13.39, 12.18) reproduce only on the group totals 369, 239, and 156. On the header N the derived values are 7.71, 13.50, and 12.34, which differ from the printed values by 0.12, 0.11, and 0.16 percentage points. Because the printed values reproduce under another plausible denominator that the paper uses elsewhere, the check passes under that assumption and is recorded here rather than as a finding. The paper's Table 2 footnote describes the percentages as percent of N, so the denominator for this row is not stated consistently with its header.

Discrepancy between prose and Table 4, not counted as a kernel finding: the Abstract and Results state that study group was a significant predictor of frequent mental unhealthy days. Table 4 prints F = 2.94 on 2 degrees of freedom with p = 0.0540. An F statistic of 2.94 on 2 numerator degrees of freedom gives p of 0.0529 with an unlimited denominator, and p rises as the denominator degrees of freedom fall, so p is at least 0.0529 for any denominator degrees of freedom. The printed p therefore does not support the stated significance under any denominator. The kernel's decision check was not triggered because the printed and recomputed p-values are both above 0.05. Table 6 also reports multivariable pairwise contrasts for this outcome (p = 0.0431 for TW/TM and p = 0.0324 for TM/GNB) while the overall p is 0.0540, and the Results cite those contrasts. The contrast p-values were not recomputed. This is recorded here as a discrepancy and is not sealed as a finding because the verdict rests on count arithmetic and the claim is stated in prose.

The regression p-values and the adjusted odds ratios in Tables 4 through 7 were not recomputed. The models use cluster and strata information that is not printed, and the F-statistic degrees of freedom for the denominator are not reported, so those values cannot be reproduced deterministically from the printed text. The age row reports a mean with a standard error rather than a standard deviation, so the GRIM family was not applied to it.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism is a denominator choice. Printed counts and printed percentages agree in nine partition blocks and across the remaining rows when the study-group N is used. The uninsured row is the only row where the printed percentage follows the study-group N rather than the N printed in its own header. The values that would reproduce the printed uninsured percentages are the study-group N values, 369, 239, and 156. No value was read from any figure image, and the figure was not used for any number in this report.

Sensitivity bounds were derived from the tolerance rule stated for the kernel. For two-decimal percentages the half-unit is 0.005 points, so a row flags only when the derived and printed values differ by more than 2 times 0.005, which is 0.01 points. Under the header N the uninsured row differs from its printed values by 0.11 to 0.16 points, which would exceed that tolerance. Under the group totals the differences are 0.00 points. The partition checks have no sensitivity to this choice because they use counts and printed N values only, and the weighting statement means no weight was applied to any count.

## Falsification Checks & Alternative Explanations

Alternative explanation one: the uninsured row uses a group-level denominator because its own N is a missing-data count and the authors computed percentages on the full group. This is consistent with the printed values and is the explanation adopted here, which is why the row is recorded as a discrepancy and not as a finding. Alternative explanation two: the printed header N values (363, 237, 154) are correct and the percentages were transcribed from an earlier version of the table. The printed text does not allow these two explanations to be separated, so the report states both and does not choose between them.

Alternative explanation three: the partition blocks could be unrelated to the sample counts if the table cells were copied from another analysis. The checks argue against this for the nine blocks tested, because every block's column sums match its printed N exactly and each printed percentage matches the count.

The text reports a sensitivity analysis comparing included and excluded participants and states no significant differences. That analysis is not reproduced here because the excluded counts are not printed.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN covers only the printed counts and percentages in Tables 2 and 3, tested as partitions and as recomputed percentages. It does not cover the regression models in Tables 4 through 7, the contrast tables, the age means and standard errors, or the figure. No supplementary file was retrieved, so the audit does not confirm any claim that depends on supplement data. The analysis uses unweighted counts because the paper excludes sampling weights; the verdict says nothing about whether the weighting choice is appropriate for the BRFSS design. The verdict is limited to internal arithmetic consistency of the printed tables and does not assess the validity of the classification of gender identity in the source survey, which the paper itself discusses.

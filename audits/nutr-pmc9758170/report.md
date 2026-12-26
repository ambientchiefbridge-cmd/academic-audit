## Target Work & Canonical Source Anchors

The work is "Development and validation of a metabolite index for obstructive sleep apnea across race/ethnicities," Scientific Reports (2022), DOI 10.1038/s41598-022-26321-9, PubMed Central record PMC9758170. The audit used the full-text JATS XML of that record. The abstract, the Results text, Table 1 (cohort characteristics), Table 2 (seven metabolites), Table 3 (regression estimates) and the table footnotes were read. Supplementary Tables S2 and S20 are cited in the text but are not part of the source record available to this audit. Table 1 prints five columns (female, male, AHI below 15, AHI 15 or higher, and total) with column sizes 2011, 1496, 3122, 385 and 3507 in the header row. Its footnote states that means and percentages were weighted using sampling weights.

## Audited Claims & Verbatim Quotes

The sealed checks cover Table 1 and one sentence of the Results. The table footnote reads "Means and percentages were weighted using sampling weights". The diabetes row prints "376 (18.7) 283 (18.9) 527 (16.9) 132 (34.3) 659 (15.3)" for women, men, AHI below 15, AHI 15 or higher and the total. The hypertension row prints "642 (31.9) 458 (30.6) 869 (27.8) 231 (60.0) 1100 (25.8)". The Results text says the cohort "included 3,507 participants, with a mean age of 41.72 years (SD = 15.4), of whom 50.7% were female and 10.2% were classified with moderate or severe OSA (AHI ≥ 15)."

## Deterministic Forensic Verification

Unweighted recomputation. Table 1 has 18 count-and-percentage rows. Checks chk-1, chk-2 and chk-3 recompute 17 rows in the female column (n = 2011), 17 in the AHI below 15 column (n = 3122) and 17 in the AHI 15 or higher column (n = 385). Each percentage is 100 times the count divided by the printed column n, compared at one decimal. All 51 reproduce. The diabetes row of the third column (132 of 385, 34.3) also reproduces but was not included in chk-3. The two rows left out of the first two checks miss by one unit in the last digit on the printed column n: 1382 never smokers of 2011 gives 68.7 (printed 68.8), and 1553 current drinkers of 3122 gives 49.7 (printed 49.8). Both reproduce on the sum of their own block, 2010 and 3121, which means one person has no answer. They are explained by that and are not defects.

These three columns therefore hold plain sample percentages. The table footnote says "Means and percentages were weighted using sampling weights". The male and total columns do not reproduce from unweighted counts in the same way. For example, 279 of 1496 men is 18.65% and the table prints 24.5; 659 of 3507 is 18.8% and the table prints 15.3. The total age row does behave as weighted: 40.29 and 54.20 average to 41.72 when 10.2% of the weight is on the AHI 15 or higher group, which is the printed weighted share.

Totals outside their strata. Women and men make up the whole sample, and so do the two AHI groups. A total percentage must lie between the percentages of the two groups that make it up, whatever positive weights are used. I tested every row against both splits, allowing 0.1 point for rounding. 16 comparisons fail, and each is sealed as RATIO_CI_OR_SUBGROUP_ARITHMETIC_IMPOSSIBILITY, tier 2.

| Row | Strata | Printed strata | Printed total | Check |
| --- | --- | --- | --- | --- |
| Dominican | AHI below 15 and AHI 15 or higher | 9.6 and 10.4 | 10.7 | chk-4 |
| Central American | AHI below 15 and AHI 15 or higher | 9.7 and 9.6 | 6.4 | chk-5 |
| Cuban | AHI below 15 and AHI 15 or higher | 15.3 and 20.5 | 21.5 | chk-6 |
| Puerto Rican | women and men | 16.6 and 17.8 | 16.4 | chk-7 |
| Puerto Rican | AHI below 15 and AHI 15 or higher | 17.1 and 17.1 | 16.4 | chk-8 |
| South American | AHI below 15 and AHI 15 or higher | 6.0 and 5.2 | 4.5 | chk-9 |
| Multi/other | AHI below 15 and AHI 15 or higher | 3.0 and 2.9 | 3.8 | chk-10 |
| Alcohol drinking, former | AHI below 15 and AHI 15 or higher | 32.0 and 37.7 | 29.5 | chk-11 |
| Alcohol drinking, current | AHI below 15 and AHI 15 or higher | 49.8 and 46.8 | 54.2 | chk-12 |
| Smoking, never | AHI below 15 and AHI 15 or higher | 61.1 and 48.3 | 61.5 | chk-13 |
| Smoking, former | AHI below 15 and AHI 15 or higher | 18.9 and 31.7 | 16.2 | chk-14 |
| Smoking, current | AHI below 15 and AHI 15 or higher | 20.0 and 20.0 | 22.3 | chk-15 |
| Diabetes | women and men | 18.7 and 18.9 | 15.3 | chk-16 |
| Diabetes | AHI below 15 and AHI 15 or higher | 16.9 and 34.3 | 15.3 | chk-17 |
| Hypertension | women and men | 31.9 and 30.6 | 25.8 | chk-18 |
| Hypertension | AHI below 15 and AHI 15 or higher | 27.8 and 60.0 | 25.8 | chk-19 |

The kernel compares the total with an average weighted by the printed group sizes. It also flags rows whose total lies between the strata, such as Male (40.1 and 63.4, total 49.3). Those rows can be explained by the sampling weights, so they are not sealed.

Age SD. The Results text prints a mean age of 41.72 years with SD = 15.4. Table 1 prints 41.72 (15.04) for the same sample. The gap is 0.36 against a rounding tolerance of 0.055. It is sealed as CLAIM_CONSISTENCY_MISMATCH, tier 3 (chk-20).

Tables 2 and 3 were inspected and not sealed. In Table 3, all 30 odds ratios and all 30 AHI estimates sit at the midpoint of their intervals within rounding, and the printed p-values agree with the intervals. In the text, the top-quartile odds ratios of 2.53 (1.37 to 4.70) and 2.63 (1.14 to 6.14) also pass. In Table 2, the one-sided p-values equal half the unadjusted p for odds ratios above 1 and one minus half for the ratio below 1. No standard errors are printed there.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

One reading fits all of these rows. Percentages in the female and AHI columns were printed without weights, while the total column and most of the male column were printed with weights. A weighted total can then fall outside two unweighted strata. Diabetes shows it most clearly: 376 of 2011 women is 18.7% and 283 of 1496 men is 18.9%, both unweighted, while the total is 15.3%. If the strata had been weighted as the footnote says, the total would have to lie between them.

The male column is itself mixed. Its diabetes, hypertension, smoking, OSA and hypoxemia rows match unweighted counts, while most background rows and the alcohol rows do not. The consequence for a reader is that a stratum percentage cannot be compared with the total in the same row. The Results text quotes several of these stratum percentages, such as 34.3% and 16.9% for diabetes, which are sample shares and not population estimates.

## Falsification Checks & Alternative Explanations

Sampling weights. Weights change how much each group counts, but a weighted average of two values still lies between them. The footnote therefore does not explain the sealed rows.

Missing answers. In every sealed row the two stratum counts add to the printed total count, so no cases drop out between the strata and the total. Missing answers would change the effective weights only.

A different population for the total. The table title refers to the HCHS/SOL study population. If the total column described a larger group, its means would not have to agree with the strata. The age, BMI and triglyceride means do agree with the strata at a 10.2% share for AHI 15 or higher, so the total describes the same people.

Unweighted SD in the text. The text could be quoting an unweighted SD, but the same sentence prints the weighted mean and the weighted shares of women and OSA. The paper does not say that a second definition is used.

Coincidence. It is very unlikely that 51 weighted percentages would all equal the unweighted ones at one decimal.

## Limitations & Scope of Verdict

The verdict FINDING_CONFIRMED covers the Table 1 percentages listed above and one SD in the text. The audit cannot recompute the weighted values, because the sampling weights are not printed. The statement that some columns are unweighted is an inference from the counts; the sealed result is that the printed totals cannot be averages of the printed strata. The metabolite selection, the index and the Table 3 associations do not use these percentages and are not affected. The supplementary tables were not part of the source record. The authors would need to confirm which columns were weighted.

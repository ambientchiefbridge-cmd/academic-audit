# Audit Report: Cannabidiol (CBD) content in vaporized cannabis does not prevent tetrahydrocannabinol (THC)-induced impairment of driving and cognition.

- Work ID: `psyc-pmc6695367`
- Track: `psych-behavior`
- DOI: `10.1007/s00213-019-05246-8`
- PMCID: `PMC6695367`
- Journal: Psychopharmacology

## Target Work & Canonical Source Anchors

The target is the 2019 randomized, double-blind, within-subjects crossover report of vaporized THC-dominant cannabis, THC/CBD-equivalent cannabis and placebo in 14 healthy adults with light cannabis use. The audit used the JATS full text listed below. No supplementary file was retrieved.

- `pmc_pmc6695367` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6695367&retmode=xml` (SHA-256: `a2c763cf5724694eb42c13c20ecfbd013b22200d8ca329226f3b11b7ee3252d4`)

Precheck reported 20 inferential F statistics, three tables, four figures and one supplement reference. Of the 20 F statistics, four were flagged by the automated scan at its default precision, and the other 16 were scanned as consistent.

## Audited Claims & Verbatim Quotes

The audited claims are the 20 omnibus F tests reported in the Results. They cover subjective ratings, questionnaire scores, car-following measures, the DSST, the DAT, the PASAT and four plasma measures. Each test is printed in the form "F(2, df2) = value, p = value", for example "F(2,45.81) = 70.24, p < .001" for the strength-of-drug-effect rating. The paper states that the analysis used linear mixed models, quoted as "All data were analyzed in SPSS v24". Denominator degrees of freedom are printed to three decimals in the mixed-model tests and were used as printed.

Two count rows in Table 1 were also audited: the sex split of 11 male and 3 female participants, and the race split of 13 White and 1 Asian participant, each stated against a total of 14 participants.

The between-active-condition claims in the abstract, the lane-weaving claim and the pharmacokinetic contrast are reported as pairwise p values without test statistics. They were examined and not sealed.

## Deterministic Forensic Verification

Rows run: 22. Rows sealed: 22. Of these, 20 are `nhst` checks on the printed F tests and 2 are `claim_consistency` flow checks on the Table 1 counts. All 22 returned REPRODUCED_CLEAN.

Each F test was recomputed from its printed F value and degrees of freedom, and the recomputed p was compared with the printed p at the printed precision. The table below gives the derived recomputed p and the p range implied by rounding the F statistic to two decimals (derived).

| Outcome | F(2, df2) | Printed p | Recomputed p | p range from F rounding |
|---|---|---|---|---|
| Stoned rating | 64.25 (43.27) | < 0.001 | < 0.000001 | < 0.000001 |
| Strength of drug effect | 70.24 (45.81) | < .001 | < 0.000001 | < 0.000001 |
| Sedated rating | 15.25 (59.18) | < .001 | 0.000005 | 0.000005 |
| Liking of drug effect | 17.53 (49.43) | < 0.001 | 0.000002 | 0.000002 |
| Anxious rating | 5.40 (44.52) | 0.008 | 0.007948 | 0.007917 to 0.007980 |
| STAI scores | 7.05 (51.08) | 0.002 | 0.001978 | 0.001970 to 0.001986 |
| Confident to drive | 27.68 (53.52) | < .001 | < 0.000001 | < 0.000001 |
| Driving self-efficacy scale | 20.41 (108.417) | < .001 | < 0.000001 | < 0.000001 |
| SDLP, car-following | 11.44 (31.43) | < 0.001 | 0.000185 | 0.000184 to 0.000186 |
| Mean headway | 2.73 (30.17) | 0.081 | 0.081330 | 0.080987 to 0.081675 |
| Standard deviation of headway | 4.96 (27.743) | 0.014 | 0.014401 | 0.014348 to 0.014454 |
| DSST accuracy | 2.80 (50.52) | 0.07 | 0.070270 | 0.069955 to 0.070587 |
| DSST items correct | 2.55 (49) | 0.09 | 0.088404 | 0.088004 to 0.088805 |
| DAT tracking error | 5.52 (54.73) | 0.007 | 0.006549 | 0.006522 to 0.006577 |
| PASAT correct trials | 6.30 (52.52) | 0.004 | 0.003528 | 0.003514 to 0.003543 |
| PASAT response time | 11.09 (52.93) | < 0.001 | 0.000095 | 0.000095 |
| Plasma THC | 83.35 (96.94) | < 0.001 | < 0.000001 | < 0.000001 |
| Plasma 11-OH-THC | 31.37 (93.86) | < 0.001 | < 0.000001 | < 0.000001 |
| Plasma THC-COOH | 93.35 (136.64) | < 0.001 | < 0.000001 | < 0.000001 |
| Plasma CBD | 136.61 (107.87) | < 0.001 | < 0.000001 | < 0.000001 |

The four tests flagged by the automated scan were the headway SD (df2 27.743, printed 0.014), DSST items (df2 49, printed 0.09), DAT tracking (df2 54.73, printed 0.007) and PASAT correct trials (df2 52.52, printed 0.004). Each reproduces at its printed precision: 0.014401 rounds to 0.014, 0.088404 rounds to 0.09, 0.006549 rounds to 0.007 and 0.003528 rounds to 0.004. The scan's flags do not hold at printed precision, so they are not counted as discrepancies.

The two Table 1 rows reproduce. The sex counts 11 and 3 sum to the printed 14, and the race counts 13 and 1 sum to the printed 14 (derived sums of printed values).

Near-threshold rows: PASAT correct trials (recomputed 0.003528, with the F-rounding range 0.003514 to 0.003543 lying about 0.000014 above the 0.0035 boundary); DAT tracking error (range 0.006522 to 0.006577, about 0.000022 above the 0.0065 boundary); standard deviation of headway (range 0.014348 to 0.014454, about 0.000046 below the 0.0145 boundary); and mean headway (range 0.080987 to 0.081675, which straddles the 0.0815 boundary). All four are consistent with their printed p at printed precision. Rows run: 22 sealed, with 4 near-threshold rows noted here.

Not counted: the pairwise Bonferroni p values in the text, such as the THC/CBD versus THC contrast on the PASAT, carry no test statistic and were not recomputed. The means and SDs in Tables 2 and 3 were not recomputed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram traces the printed F values and degrees of freedom through the verifier to the printed p values, and the Table 1 counts to their printed totals.

For the PASAT correct-trials test, a printed F of 6.31 or larger at df2 52.52 would give a p at or below 0.0035, which would print as 0.003 rather than 0.004 (derived). The printed F of 6.30 stays below that point across its rounding range. For the DAT tracking test, the printed p of 0.007 requires an F at or below about 5.53 at df2 54.73 (derived). For the standard deviation of headway, the printed p of 0.014 requires an F above about 4.95 at df2 27.743 (derived). These are the values at which the printed p would change. Each printed F lies on the consistent side of its threshold.

Sensitivity to the degrees of freedom was checked for the near-threshold rows. Using the integer df2 of 52 instead of 52.52 for the PASAT correct-trials test gives p 0.003548, and using 53 gives 0.003510 (derived). Both round to 0.004, so the printed p is also consistent with integer degrees of freedom in that row.

## Falsification Checks & Alternative Explanations

The alternatives considered were a different precision, a different degrees-of-freedom convention, and an unprinted correction. The first was tested directly. The scan's four flags disappear when each p is compared at its printed precision, so they are not discrepancies. The second was tested for the near-threshold rows, and the printed p is consistent with integer degrees of freedom for the PASAT row. The third does not apply, because the printed p values are uncorrected omnibus values and no correction is stated for them.

The verification also tested the sign of each comparison. Each printed operator, equal or less-than, matches the recomputed value in the kernel verifier for all 20 rows.

The falsification that matters most concerns the paper's central claim. The conclusion that THC/CBD-equivalent cannabis is no less impairing than THC-dominant cannabis rests on pairwise contrasts between the two active conditions. Those contrasts are reported as pairwise p values without test statistics or degrees of freedom, so they cannot be recomputed. The omnibus F tests verified here show that treatment had a main effect on the outcomes, but they do not by themselves test the between-active-condition contrast.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN covers 22 checks: 20 omnibus F tests and 2 Table 1 count reconciliations. It does not cover the pairwise post hoc comparisons, the means and SDs in Tables 2 and 3, the lane-weaving contrast, the pharmacokinetic contrast between the two active conditions, or the supplement, which was not retrieved. No raw data or mixed-model output were available, so the verification used only the printed degrees of freedom and p values.

Figures were not digitized, and no value in this report was read from a figure. All numbers are printed or derived from printed values. The study has 14 participants, and the audit does not reassess design, randomization, blinding or the clinical interpretation of the results.

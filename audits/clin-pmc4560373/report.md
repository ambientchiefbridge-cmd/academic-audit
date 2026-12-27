# Audit Report: Dietary Omega-3 Fatty Acid Supplementation Reduces Inflammation in Obese Pregnant Women: A Randomized Double-Blind Controlled Clinical Trial.

- Work ID: `clin-pmc4560373`
- Track: `clinical-trials`
- DOI: `10.1371/journal.pone.0137309`
- PMCID: `PMC4560373`
- Journal: PloS one

## Target Work & Canonical Source Anchors

The audited article is a randomized, double-masked trial of omega-3 fatty acid supplementation in overweight and obese pregnant women, registered as NCT00957476. The canonical source is the JATS full text of PMC4560373 (anchor `pmc_pmc4560373`, SHA-256 as listed above). The cached text contains three printed tables: Table 1 (anthropometric characteristics at visit 1), Table 2 (maternal fatty acid profile at visits 1 and 2, in plasma, adipose tissue and placenta) and Table 3 (metabolic parameters at visits 1 and 2 with change scores). The ClinicalTrials.gov record for NCT00957476 is present in the cache, but no check in this report depends on it.

The printed participant flow in the Results text is 36 women randomized to each arm (72 in total), 24 placebo and 25 omega-3 completers (49), and 11 placebo and 10 omega-3 losses to follow-up (21). The Statistical analysis section states that the data were analysed by intention to treat, while the table headers print group sizes of 24 and 25. Figures 1 to 3 and supplementary figures S1 and S2 were not retrieved; no claim that rests only on a figure is tested.

## Audited Claims & Verbatim Quotes

Four claims were sealed as failing kernel checks. Each is quoted from the cached JATS text.

1. Placebo flow: "In the placebo group, 11 were lost to follow up ... and 24 subjects completed the study", following "36 were randomly assigned to the ω-3 FA supplement arm and 36 to the placebo arm."
2. Omega-3 flow: "In the ω-3 FA group 10 subjects ... were lost to follow-up and 25 subjects completed the study."
3. Abstract CRP claim: "Plasma CRP concentrations were reduced (p<0.001)." Table 3, CRP row, change column: p = 0.05. The Results text gives p<0.05 for the same change.
4. Results visit-2 DHA: "DHA (3.53 ± 0.02 vs. 2.43 ± 0.11)." Table 2, DHA row, visit 2, omega-3 treated plasma: "3.53 ± 0.2."

Further printed claims were checked by hand and are listed in the Falsification section. They were not sealed because no kernel mode can test them.

## Deterministic Forensic Verification

Rows run and sealed: 4 kernel checks were run (2 participant-flow sums, 1 abstract-to-table p-value comparison, 1 text-to-table dispersion comparison). All 4 fail and all 4 are sealed as CLAIM_CONSISTENCY_MISMATCH. No substantive passing check was sealed, so the verdict rests on the failures.

Participant flow: the placebo arm sums to 35 (24 + 11) against 36 printed randomized, and the omega-3 arm sums to 35 (25 + 10) against 36. Both are integer counts, so there is no rounding tolerance. Each would close if one printed count were changed by one digit. The derived all-arm total is 70 (49 + 21) against 72.

P-value comparison: the abstract prints p<0.001 for the CRP reduction. The Table 3 change p-value is 0.05. The gap of 0.049 exceeds the combined half-unit tolerance of 0.0055, and the Results text (p<0.05) agrees with Table 3.

Dispersion comparison: the Results text prints the omega-3 visit-2 DHA dispersion as 0.02 and Table 2 prints 0.2. The means match at 3.53. The gap of 0.18 exceeds the combined half-unit tolerance of 0.055.

Hand recomputation, not sealed (no kernel mode covers these): Table 3 has 14 change-score rows (7 variables in 2 arms). The change scores are described as visit 2 minus visit 1, and both visits have the same completers, so each printed change should match the difference of the printed visit means within rounding. Eleven of the 14 do. Three omega-3 rows do not: IL-8 (derived 0.7 to 0.9 against printed 0.6), adiponectin (derived -1.7 to -1.5 against printed -1.9) and leptin (derived 9 to 11 against printed 12). The kernel has no mode for a difference of two printed means, so these are reported here as inconclusive.

Table 1 p-value for weight (printed 0.03): no t statistic or df is printed. The Student t computed from the printed means and SDs is 2.16 with df 47, giving p = 0.036. Across the rounding bounds of the means and SDs, p ranges from 0.018 to 0.066, which includes the printed 0.03. This row is not a finding.

The other 24 between-group p-values in Tables 1 and 3 were recomputed the same way, with Student and Welch t tests. Three printed values fall outside the recomputed range: gestational age at randomization (14.2 ± 2 against 14.3 ± 2, printed 0.2, recomputed at least 0.64), visit-1 insulin (printed 0.06, recomputed 0.030 to 0.045) and the CRP change (printed 0.05, recomputed 0.022 to 0.033). They are unsealed because the kernel needs a printed t statistic and none is given.

Table 1 count sums: ethnicity (6 + 11 + 7 = 24; 11 + 10 + 4 = 25) and parity (5 + 19 = 24; 7 + 18 = 25) reconcile with the printed group sizes. These are count-only sums and are not substantive.

Printed-versus-derived values used in this report: printed values are the means, SDs, counts and p-values quoted above. Derived values are sums, differences and ratios computed from printed values. No value was read off a figure image.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the printed flow for each arm and the derived totals. For the placebo arm, the printed components give 35 against 36. For the omega-3 arm they give 35 against 36. Changing the placebo completer count from 24 to 25, or the lost count from 11 to 12, would close the placebo gap. Changing the omega-3 completer count from 25 to 26, or the lost count from 10 to 11, would close the omega-3 gap. The paper prints no count that closes either gap.

For the CRP p-value, the gap closes only if the abstract value rounds to 0.05, for example if the abstract read p<0.05. For the DHA dispersion, the gap closes if the text read 0.2 rather than 0.02.

Derived ratios that are not sealed, with the printed inputs: the omega-3/omega-6 visit-2 ratio is 0.16/0.09 = 1.78 (bounds 1.63 to 1.94), against the abstract's 1.5. The sum of DHA and EPA at visit 2 is 1.05 + 3.53 = 4.58 for omega-3 and 0.18 + 2.43 = 2.61 for placebo, a ratio of 1.75, against the abstract's 5.8 fold. The 5.8 value equals the EPA-only ratio 1.05/0.18 = 5.83, so the sum-based claim does not reproduce from the printed values. The Discussion's 6-fold CRP decrease does not reproduce either: the visit-2 means are 10.4 and 13.6, a ratio of 0.76.

## Falsification Checks & Alternative Explanations

Participant flow. The run-in exclusions (84 women who failed the run-in) occur before randomization and are not part of the 36. The printed reasons for loss (7 missed visit 2, 1 spontaneous abortion, 2 unable to contact, 1 moved away in the placebo arm; 7, 1, 1, 1 in the omega-3 arm) sum to 11 and 10. The paper mentions one stillbirth after gestational diabetes in the omega-3 arm but does not state whether that participant is among the 25 completers, and that event is not among the printed losses. No printed sentence describes a further post-randomization exclusion of one participant per arm. The phrase "approximately 1/3 ... (21)" is worded as approximate, but the exact figure of 21 is printed and sums with the arm losses.

Intention-to-treat statement. The Statistical analysis section says the data were analysed by intention to treat. The table headers and Results text use group sizes of 24 and 25, which are the completers. This is a conflict between a stated method and the printed analysis sizes. It is reported, not sealed, because no kernel mode tests an analysis-population statement.

CRP p-value. A different analysis (log scale, intention-to-treat, or a different time point) could give p<0.001. No such value appears in the cached Results text, Table 3 or the figure legends. Table 3's visit-2 CRP p-value is 0.2 and the visit-1 value is 0.8, so no printed table value is below 0.001. The abstract value is therefore not supported by any printed table value.

DHA dispersion. The Statistical analysis section states mean ± standard deviation for presented data, and the EPA and placebo DHA values in the same sentence match Table 2's SD column. The Methods section states standard error for change scores only. The sentence therefore uses the same dispersion as Table 2, and the 0.02 value does not match the printed 0.2 under either reading.

Unit and dispersion label for the CRP change in Results. The text prints -3110 ± 5227 and 778 ± 6793 with no unit. If the text is in ng/ml and Table 3 in μg/ml, the mean difference is within the combined tolerance (3.11 against 3.2, a gap of 0.09 against 0.10). The SD 6.793 lies outside the printed 6.9 (range 6.85 to 6.95). The Methods section labels these changes as SEM, while Table 3 labels them as SD. The unit and the dispersion label are not stated, so this is not sealed.

Planned enrollment. The Methods section gives a sample size of 120 (60 per arm) with 16.7% dropout to 50 per arm. The Results section gives a planned enrollment of 100 subjects. These may refer to a randomization target and a completer target. The paper does not say so, so the two numbers are not compared as the same quantity.

HOMA-IR. The Results text says the change in HOMA-IR is the same in both groups. No HOMA-IR values are printed in the cached text, so this claim is untested.

Figures. The Results text states p<0.001 for mRNA changes of IL6, IL8, TNFα and TLR4 in adipose and placental tissue (Figure 2), and the in vitro results rely on Figures 3 and S2. Figure images were not retrieved, so these claims are untested.

## Limitations & Scope of Verdict

The verdict is FINDING_CONFIRMED on the basis of four sealed checks. Each check reflects a mismatch in printed values: two integer participant-flow sums, one abstract-to-table p-value and one text-to-table dispersion. None of the four is a question about the trial's conclusions, and each could have an explanation the authors would need to supply, such as an unreported exclusion, a typographical error, or a different analysis. The verdict is provisional for that reason.

The scope is the cached JATS full text and its three tables. Figures 1 to 3, supplementary figures S1 and S2 and the ClinicalTrials.gov record were not used for any check. Within-group change-score rows, derived ratios, the unit of the CRP change, the planned enrollment figure and the intention-to-treat statement were reported by hand and not sealed, because the available kernel modes do not test them. The Table 1 p-value for weight is consistent with rounding bounds and is not a finding.

The statistical tests named in the Methods (Student t test and chi-square or Fisher exact test) could not be run through the kernel, because the test statistics and degrees of freedom are not printed. The t-test rows were recomputed by hand from the printed means and SDs, and the results are listed above as unsealed.

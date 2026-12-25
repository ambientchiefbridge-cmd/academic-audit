# Audit Report: Therapeutic modulation of the gut-brain axis in alcohol use disorder: A systematic review.

- Work ID: `clin-pmc13578459`
- Track: `clinical-trials`
- DOI: `10.1016/j.metop.2026.100495`
- PMCID: `PMC13578459`
- Journal: Metabolism open

## Target Work & Canonical Source Anchors

- `pmc_pmc13578459` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13578459&retmode=xml` (SHA-256: `de5395ffec3abd1f453cc0ed59f591dbcb58eeacb70e85fb634b489762c20587`)

The cached source is the PMC full-text JATS XML for a PRISMA 2020 systematic review of interventional studies that target the gut-brain axis in alcohol use disorder. The review reports protocol registration (PROSPERO CRD420251108876), a search run to 31 July 2026, and eleven included studies. Its numeric content sits in Table 1 (study characteristics), Table 2 (population characteristics) and the Results text in Sections 3.2 to 3.5. Figures 1 and 2 were not examined as images, and the supplementary figures and supplementary Table 1 were not retrieved. Each value in this report is labelled as printed (quoted from the source), derived (computed from printed values by the author of this audit), or read from a figure image (none were used).

## Audited Claims & Verbatim Quotes

Seven checks are sealed in `proof.json`. Their source text is quoted there. The main quoted claims are the following.

- Inulin relapse counts: "alcohol relapses occurred in 12/25 (48%) inulin vs 8/25 (32%) placebo participants" (Section 3.3).
- LGG probiotic outcome counts: "16 of 24 (66.7%) LGG-treated patients" and "4 of 22 (18.2%) placebo-treated patients" (Section 3.3).
- Sex proportions with Table 2 counts: "75% male, mean AUDIT" (synbiotic study), "71% female, mean age 39.9 years" (semaglutide study), and "60% male" (exenatide study, 127 participants).
- Days-abstinent estimate: "days abstinent (-10.5 days, 95% CI -2.6 to 23.4; p = 0.11)" (Section 3.4).
- Total participants: "total sample size across all studies was 779 participants" (Section 3.2), set against the printed sample sizes in Table 1.

## Deterministic Forensic Verification

Seven checks were sealed. Five are contingency checks in which printed counts reproduce the printed percentages: the inulin relapse counts, the LGG counts, the synbiotic study sex share, the semaglutide study sex share and the exenatide study sex share. These five are substantive and carry REPRODUCED_CLEAN. Two checks fail and carry the finding verdict. The first is a containment check on the days-abstinent estimate, where -10.5 lies outside the printed interval of -2.6 to 23.4. The second is a denominator-conservation check, where the printed sample sizes of the eleven studies (Farokhnia counted as two studies) sum to 678 (derived), against a printed total of 779. The total is stated as the sum across all studies in the text, and no exclusions are declared.

Fifteen further items were computed by hand and not sealed, each with a stated reason in the examination inventory. Items that depend on a test, degrees of freedom or unit the paper does not name were not sealed. Among them, the Bajaj craving counts (9/10 vs 3/10) reproduce a two-sided Fisher exact p of 0.020 (derived), which matches the printed p = 0.02 under that test, but the test is not named. The Vatsalya counts give an uncorrected chi-square p of 0.0009 (derived), consistent with the printed p < 0.001. The inulin counts give an uncorrected chi-square p of 0.248 (derived), consistent with the printed p = 0.25.

Items that sit near a threshold or do not reconcile are listed here. The dulaglutide ratio p = 0.04 falls inside the range 0.024 to 0.039 (derived, normal approximation on the log scale over the rounding of the printed limits), so it is close to the printed value only at the upper edge, and its test is not named. The Table 2 sex counts for the Vatsalya study sum to 45 against a Table 1 sample of 46 (a one-digit change closes the gap), and the Amadieu sex counts sum to 43 against a sample of 50. The Probst sample size of 151 in Table 1 does not match the 129 of 255 in the text. The exenatide six-month p = 0.93 cannot be derived from the printed estimate and interval under any degrees of freedom (Wald p between 0.075 and 0.19 across degrees of freedom from 1 to infinity, derived), but its test is not named.

The semaglutide trial with 54 participants per arm (Klausen 2026) has two different p values for the same comparison of heavy drinking days. The text prints "41.1% vs. 26.4%, P = 0.015", and Table 3 prints p = 0.0015 with a middle-dot decimal. The values differ by a factor of ten, and both are below 0.05. This is a discrepancy in the printed values. It was not sealed because a middle-dot decimal cannot be bound as a number.

Three F tests printed with degrees of freedom reproduce: F(1,8) = 6.66 gives p = 0.033, F(1,17) = 6.38 gives p = 0.022, and F(1,17) = 5.77 gives p = 0.028 (derived), each equal to the printed value.

Counts of rows: 7 kernel checks were run and sealed. Items computed by hand and not sealed: 15. The paper's overall verdict is FINDING_CONFIRMED on the two failing checks.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the total participant count, the printed sample sizes sum to 678 (derived). The gap to 779 is 101 (derived). Alternative readings do not close the gap. Using 61 for the Philips cohort (the text figure) gives 704, a gap of 75. Using 255 for the Probst cohort (the text figure) gives 782, a gap of -3. Dropping Farokhnia study 2 gives 667, a gap of 112. Using both the Philips and Probst text figures gives 808, a gap of -29. No single alternative reproduces 779. All printed sample sizes are integers, so no rounding bound applies.

For the days-abstinent estimate, the midpoint of the printed interval is +10.4 (derived), with the opposite sign to the printed estimate of -10.5. If the two bounds were printed in reverse order (-23.4 to 2.6), the midpoint would be -10.4 (derived). A normal approximation with half-width 13.0 gives a standard error of 6.63 (derived). The printed estimate of 10.5 divided by that standard error gives z = 1.58 and a two-sided p of 0.11 (derived), which matches the printed p; the midpoint of 10.4 would give p = 0.12 (derived). Under rounding of the printed values, the estimate ranges over -10.55 to -10.45 and the reversed midpoint over -10.45 to -10.35 (derived), so the two ranges meet only at -10.45. The paper does not state which reading is correct, so the sealed finding records the printed values as printed.

For the percentages in the five contingency checks, each exact value is within half a unit of its printed value: 48.0, 32.0, 66.67 (printed 66.7), 18.18 (printed 18.2), 75.0, 70.83 (printed 71) and 59.84 (printed 60). No rounding bound was needed beyond these.

## Falsification Checks & Alternative Explanations

The days-abstinent finding was tested against the alternatives that the paper does not rule out. A sign error in the estimate alone does not explain a printed interval that excludes its own estimate. A reversed interval explains the printed p but still leaves the printed interval and estimate inconsistent as printed. No table footnote addresses this estimate.

The total-participant finding was tested against the alternatives in the counterfactual section, and none reproduces 779. The paper does not state whether the totals are randomised or analysed participants. The Table 1 Probst label ("participants with AUD") differs from the text's definition of 129 analysed participants, which shows that Table 1 sample sizes may not share one definition. Even so, no combination of the printed alternatives produced a sum equal to 779, so the finding is sealed as printed.

Several other items were not sealed because they depend on something the paper does not state. The Vatsalya and Amadieu Table 2 sex counts describe "characteristics of population of the included studies" but do not state a time point or whether they cover all randomised participants. The Philips sample size of 35 in Table 1 does not state which arm it counts. The p-values for the dulaglutide, semaglutide oral, exenatide six-month and Bajaj abstinence comparisons depend on a test or degrees of freedom the paper does not name.

## Limitations & Scope of Verdict

The audit covers the cached JATS XML body, Table 1 and Table 2 text, and the quoted Results paragraphs. The supplementary figures and supplementary Table 1 were not retrieved. The primary trial reports for the included studies were not retrieved, so the printed values were checked only against this review's own text and tables. No figure image was examined, and no value was read from one. Study-level risk-of-bias judgements were not recomputed. The verdict is limited to internal arithmetic consistency of the printed values; it does not assess the validity of the included studies or of the review's conclusions.

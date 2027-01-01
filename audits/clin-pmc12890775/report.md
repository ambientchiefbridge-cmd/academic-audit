# Audit Report: Injection-site and dermatologic reactions associated with glucagon-like peptide-1 receptor agonists

- Work ID: `clin-pmc12890775`
- Track: `clinical-trials`
- DOI: `10.1111/dom.70382`
- Journal: Diabetes, Obesity and Metabolism (2026)

## Target Work & Canonical Source Anchors

- `pmc_pmc12890775` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12890775&retmode=xml` (SHA-256 as recorded in the source snapshot)

The source is a JATS full text with two printed tables and three figures. Table 1 lists the study characteristics of the randomised trials (study ID, phase, blinding, setting, locations, interventions, number randomised and durations). Table 2 lists disproportionality results from the FAERS adverse-event database (N, PRR, chi-square, LB ROR, IC025) for five GLP-1 receptor agonists and several reaction terms. The abstract reports a pooled meta-analysis of 14 trials with 4861 patients and 396 injection-site reaction (ISR) events. Registry records for 30 NCT identifiers were cached with the source. The supplementary material was not downloaded and was not checked.

## Audited Claims & Verbatim Quotes

The checked claims are the ratios and confidence intervals printed in the Results for the pooled ISR analysis and the dermatologic outcomes, and the FAERS values printed in the abstract and in Table 2.

- Pooled ISR analysis: "RR, 3.55; 95% CI, 2.35-5.36; I 2 = 41.4%; 14 trials" (the dash in the range is an en dash in the source).
- Dermatologic outcomes: pruritus RR 3.49 (95% CI 0.55 to 22.05), rash RR 0.68 (0.26 to 1.76), urticaria RR 1.74 (0.57 to 5.32), nodules RR 3.84 (0.26 to 57.22), hypersensitivity RR 0.99 (0.23 to 4.33).
- Abstract: "Exenatide was associated with injection-site haemorrhage (PRR: 27.6; LB ROR: 29.4; IC 025 : 4.6)" and "Dulaglutide showed disproportionate reporting for injection-site haemorrhage (PRR: 11.5; LB ROR: 11.5; IC 025 : 3.4)".
- Table 2, injection site haemorrhage: "Dulaglutide 2689 11.5 24 413.6 11.5 3.4" and "Exenatide 5497 27.6 125 499.9 29.4 4.6".
- Methods (abstract): "Random-effects meta-analysis synthesised trial evidence."

## Deterministic Forensic Verification

Twelve checks were run and all twelve pass. Six are `table_ratio_and_subgroup` checks in the `log_ratio_ci_midpoint` mode. Each tests whether the printed ratio sits at the midpoint of its printed confidence interval on the log scale, to two decimals. Every interval is wider than 0.05 on the log scale, so none of these is a containment-only test. The midpoints are: pooled RR 3.55 (log midpoint exp(1.2667) = 3.550); pruritus 3.49 (3.47 to 3.50 across the rounding range of the bounds); rash 0.68 (0.676); urticaria 1.74 (1.741); nodules 3.84 (3.82 to 3.89 across the rounding range); hypersensitivity 0.99 (0.986 to 1.009 across the rounding range). Each printed ratio lies within the rounding range of its log-midpoint.

Six are `claim_consistency` matched checks comparing the abstract with Table 2: exenatide PRR 27.6, LB ROR 29.4 and IC025 4.6; dulaglutide PRR 11.5, LB ROR 11.5 and IC025 3.4. All six values are identical in the abstract and in the table row for the same drug and reaction. These are text-against-table matches, so they are reported together with the recomputed midpoints above, and the verdict does not rest on them alone.

Rows run: 12 checks, 12 passed, 12 sealed. The count was taken from the sealed proof.json after the final seal.

Hand checks, not sealed. The absolute risk difference of 5.9% is consistent with the printed 8.1% and 2.3% once unrounded values are considered, and the NNH of about 17 equals 100 divided by 5.9. The pooled ISR risk of 8.1% equals the crude proportion of 396 events among 4861 patients (8.15%, printed 8.1%), but the paper does not state that the pooled estimate is a crude proportion, so it is reported as consistent rather than tested.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The printed ratios would only be inconsistent with their intervals if the interval were not centred on the log scale. Each CI was centred at the printed ratio to within the rounding of its bounds, so no alternative analysis scale or rounding convention changes a result. The largest log-midpoint difference is for nodules (printed 3.84; range 3.82 to 3.89), which is within the rounding range of the printed bounds (0.26 and 57.22). Hypersensitivity (0.99) lies inside its rounding range (0.986 to 1.009).

The FAERS statistics cannot be recomputed. PRR and the chi-square statistic require the counts for the target drug and reaction against all other drugs and reactions in the extract. LB ROR and IC025 require the same counts. Only the report count N is printed, so the sensitivity of these values to the denominator cannot be assessed from the paper.

## Falsification Checks & Alternative Explanations

Alternative explanation 1: the trial ratios are not on a log scale, so the midpoint test does not apply. The ratios are labelled risk ratios and the intervals are asymmetric, which is what a log-scale interval produces, and the midpoint test passes for all six, so the log scale is consistent with the printed numbers.

Alternative explanation 2: the abstract and table values refer to different FAERS extracts. The abstract gives no separate extract, and the table does not name one. Both describe FAERS data through Q1 2025 as stated in the Methods. The six matched values agree exactly, which is consistent with a single extract.

Inconsistent trial identifier (not sealed). Table 1 prints NCT00917267 for two rows, Ji et al. and Onishi et al. The cached registry record for NCT00917267 describes an Asian exenatide once-weekly trial, which matches the Ji et al. row. The Onishi et al. row describes a single-centre Japanese study with a different design, so the identifier on that row does not match its description. No kernel mode tests trial identifiers, so this is reported and not sealed.

Table 1 duplicate (not sealed). Diamant et al. appears twice with NCT00641056, with different reference numbers and durations. This is consistent with two publications from one registration and no numerical claim depends on it.

Untestable items (not sealed). The fourteen trials contributing to the pooled analysis are not named in the text, so their randomised totals cannot be summed from Table 1. The FAERS values for the other Table 2 rows cannot be recomputed because the report counts for the comparator drugs and the total reports are not printed.

## Limitations & Scope of Verdict

The verdict covers twelve checks: six log-scale midpoint tests of printed ratio intervals and six text-against-table matches of FAERS values. No check recomputes a pooled estimate from per-trial counts, because per-trial data are not printed in the text. The pooled estimate and its heterogeneity (I2 = 41.4%) are therefore reported as printed. The FAERS disproportionality statistics are tested only for agreement between abstract and table; their underlying counts are not printed. The supplementary material, including the risk-of-bias table, was not downloaded and was not checked. The identifier conflict in Table 1 is reported but not sealed. The verdict states that the printed numbers in this paper are internally consistent on the tested points and makes no statement about the underlying trial data or about the clinical conclusions.

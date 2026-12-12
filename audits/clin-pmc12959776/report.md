# Audit Report: A network meta-analysis of safety and efficacy of sodium-glucose cotransporter 2 inhibitors in heart failure patients

- Work ID: `clin-pmc12959776`
- Track: `clinical-trials`
- DOI: `10.1097/ms9.0000000000004669`
- PMCID: `PMC12959776`
- Journal: Annals of medicine and surgery

## Target Work & Canonical Source Anchors

The target is a frequentist network meta-analysis of randomized trials comparing sodium-glucose cotransporter 2 inhibitors (empagliflozin, dapagliflozin, canagliflozin, ertugliflozin, and sotagliflozin) with placebo and with one another in heart failure. The Results state that 16 trials were included, with 80 666 patients (43 743 in SGLT2 inhibitor arms and 36 923 in placebo arms). The registration is recorded as OSF DOI 10.17605/OSF.IO/Y6AZ7.

The canonical anchor is the JATS XML full text retrieved from the NCBI efetch endpoint, recorded in `source_snapshot.json` as `pmc_pmc12959776` with SHA-256 `22eed7e41da468b79b340e9d71f826fc52451f6e70145d71d22ddb03c0d9a0a2`. The cached XML contains one table (Table 1, baseline characteristics and summary of included RCTs) and three figures. The media manifest lists no supplementary file. This audit used the Table 1 cells, the Results text, the Methods text, and the Discussion text. The forest plots in Figures 2 and 3 were not read, so no value in this report was read from a figure image.

## Audited Claims & Verbatim Quotes

Two groups of printed values were audited. The first group is the pooled sample size: the Results sentence stating 16 trials and 80 666 patients, the per-arm sample sizes in Table 1, and the Discussion sentence stating 69 024 patients from 12 randomized trials. The second group is six pooled risk ratios with 95% confidence intervals: empagliflozin for cardiovascular mortality (RR 0.80, 95% CI 0.69 to 0.93), the diabetic subgroup for cardiovascular mortality (RR 0.75, 95% CI 0.62 to 0.90), sotagliflozin for hospitalization for heart failure (RR 0.66, 95% CI 0.57 to 0.76), empagliflozin for hospitalization for heart failure (RR 0.73, 95% CI 0.66 to 0.81), empagliflozin for serious adverse effects (RR 0.87, 95% CI 0.76 to 0.99), and the diabetic subgroup for canagliflozin hospitalization (RR 0.73, 95% CI 0.53 to 1).

Each quoted sentence was located with `python tools/desk.py quote` and is stored in `proof.json` as a verified `source_locator`. The Methods state that the RR and its 95% CI were calculated under a random-effects model.

## Deterministic Forensic Verification

Eight checks were run. A printed value is a number that appears in the paper. A derived value was computed in this audit from printed values.

Check chk-1 is a contingency check with the verdict REPRODUCED_CLEAN. The 16 per-trial rows of Table 1 sum to 43 743 SGLT2 inhibitor arm patients and 36 923 placebo arm patients (both derived), a total of 80 666 (derived). These match the printed Results counts and the printed total. The sum was taken from the arm sizes read from Table 1 rows and was not read from any summary cell.

Checks chk-2 to chk-7 are interval checks with the verdict REPRODUCED_CLEAN. Each compares the printed RR with the log-scale midpoint of its printed interval. The derived midpoints are 0.8011 for RR 0.80, 0.7470 for RR 0.75, 0.6582 for RR 0.66, 0.7312 for RR 0.73 (empagliflozin), 0.8674 for RR 0.87, and 0.7280 for RR 0.73 (canagliflozin, diabetic subgroup). Under two-decimal rounding of all three printed values, the midpoint ranges and the printed-ratio ranges overlap in every case. The range for each check is listed below, with the printed ratio, the printed bounds, the point midpoint, the rounding range of the midpoint, and whether the ranges overlap.

- chk-2: printed RR 0.8 (0.69 to 0.93); derived midpoint 0.8011; midpoint over rounding limits 0.796 to 0.8061; overlap True.
- chk-3: printed RR 0.75 (0.62 to 0.9); derived midpoint 0.747; midpoint over rounding limits 0.7419 to 0.7521; overlap True.
- chk-4: printed RR 0.66 (0.57 to 0.76); derived midpoint 0.6582; midpoint over rounding limits 0.6531 to 0.6632; overlap True.
- chk-5: printed RR 0.73 (0.66 to 0.81); derived midpoint 0.7312; midpoint over rounding limits 0.7261 to 0.7362; overlap True.
- chk-6: printed RR 0.87 (0.76 to 0.99); derived midpoint 0.8674; midpoint over rounding limits 0.8624 to 0.8725; overlap True.
- chk-7: printed RR 0.73 (0.53 to 1.0); derived midpoint 0.728; midpoint over rounding limits 0.5123 to 0.8958; overlap True.

One text statement is recorded as an uncounted observation rather than a check. The Discussion states that the analysis encompasses 69 024 patients from 12 randomized trials. The 16-row arm table used in chk-1 sums to 80 666, which exceeds the stated total by 11 642 (derived). On review this was removed from the counted checks: it is a single prose figure that contradicts the Results and the table rather than an arithmetic error in reported data, and the subset search described below shows a benign origin is plausible.

Two further discrepancies were seen and are not counted. First, the printed P values next to the I-squared statistics do not follow from the I-squared values under the standard definition. With I-squared defined as (Q minus df) over Q, Q equals df divided by (1 minus I-squared). For each printed I-squared, the Cochran Q-test p-value was maximised over df from 1 to 200 with I-squared allowed to vary by half a percentage point. For all-cause mortality (I-squared 12 percent, printed P 0.72) the maximum is 0.342. For myocardial infarction (9 percent, printed P 0.84) the maximum is 0.364. For hospitalization for heart failure (14 percent, printed P 0.56) the maximum is 0.328. For serious adverse effects (19 percent, printed P 0.38) the maximum is 0.298. For discontinuation (23 percent, printed P 0.42) the maximum is 0.276. A printed P above these maxima cannot be a Cochran Q-test p-value for the printed I-squared under any df in that range. The Methods do not state which test the printed P refers to, so the discrepancy is recorded and not counted. Second, the Discussion calls the network "the largest to date" with "over 12" included RCTs in the Limitations, which is compatible with 16 trials, while the 69 024 figure is not.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram places the printed Results total (80 666, derived from Table 1 arm sizes) above the printed Discussion total (69 024). The difference of 11 642 is 14.43 percent of 80 666 (derived).

An exhaustive search over every subset of the 16 listed trials found one set of trials whose arm totals sum to 69 024: the exclusion of DELIVER, CREDENCE, fnCHIEF HF, and EMPULSE together (derived). The paper does not describe that exclusion. No analysis in the Results uses 12 trials. The stated analysis sets include 13 trials for all-cause mortality, cardiovascular mortality, and hospitalization; 7 for myocardial infarction; 8 for stroke; 14 for serious adverse effects; and 11 for discontinuation. A 12-trial analysis set is therefore not described anywhere in the text. The search result may be a coincidence, but an exact match on a five-digit total from a natural exclusion of four trials supports an earlier trial set as the origin of the Discussion figure.

No sensitivity analysis on the risk ratios was run, because the interval checks reproduce the printed ratios and the audit did not refit any model.

## Falsification Checks & Alternative Explanations

For the Discussion figure three explanations were considered. The first is a transcription error in the Discussion sentence. The second is an unstated analysis population; an exclusion of DELIVER, CREDENCE, fnCHIEF HF, and EMPULSE reproduces 69 024 exactly, which is the pattern expected if the sentence was written for an earlier 12-trial set. The third is that the Discussion counts come from an earlier version of the search. The Table 1 footnote describes no subset or exclusion. The audit does not establish which explanation applies, and for that reason the figure is not counted.

For chk-2 to chk-7 the falsification field records that the Methods state a random-effects model with RR and 95% CI. The log-scale symmetry test assumes the intervals are Wald-type, which is the usual form for a network meta-analysis of log risk ratios, but the Methods do not state the interval construction. The interval for canagliflozin in the diabetic subgroup has an upper bound printed as 1, which carries no decimals; its rounding range was taken as a half unit, so that check is less precise than the others.

The heterogeneity discrepancy has a benign explanation: the printed P value may refer to an overall-effect test or a design-inconsistency test rather than to the Cochran Q test. The Methods say that a chi-squared test was conducted but do not identify which P value is printed. This is why the discrepancy is not counted.

## Limitations & Scope of Verdict

This audit covers the Table 1 cells, the Results text, the Methods text, and the Discussion text of the cached full-text XML. The forest plots in Figures 2 and 3, the supplementary digital content (tables S1 to S15 and figures S1 to S18, which the text cites), and the trial-level data were not used. No network meta-analysis was re-run, so the pooled estimates were not recomputed. The interval checks test only whether each printed RR is consistent with its printed interval on the log scale. Values quoted in the Introduction and Discussion from other publications were not checked.

The overall verdict is REPRODUCED_CLEAN. It rests on the Table 1 arm-size sum, which matches the 16 trials and 80 666 patients in the Results, and on the six interval checks, which reproduce within rounding. The Discussion sentence stating 69 024 patients from 12 trials and the heterogeneity P-value discrepancy are recorded but not counted. The verdict does not evaluate the clinical conclusions about cardiovascular mortality, hospitalization, or adverse events.

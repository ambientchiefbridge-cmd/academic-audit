# Audit Report: Vericiguat and mortality in heart failure and reduced ejection fraction: the VICTOR trial.

- Work ID: `nutr-pmc13089535`
- Track: `nutrition-epi`
- DOI: `10.1093/eurheartj/ehaf655`
- PMCID: `PMC13089535`
- Journal: European heart journal

## Target Work & Canonical Source Anchors

- `pmc_pmc13089535` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13089535&retmode=xml` (SHA-256: `b5f4faabaa81fb1355955b6ed4787af6b71a17cff2647962f98aab6053d510e4`)
- `ctgov_nct05093933` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT05093933` (SHA-256: `fb1887ddb1f5b8fded26997cab0e4b3894a1062bb7294a066ea89aa180bfbee9`)

The target is the VICTOR randomized, placebo-controlled trial of vericiguat in heart failure with reduced ejection fraction, registered as NCT05093933. Table 2 prints arm sizes of N = 3053 (vericiguat) and N = 3052 (placebo); their sum, 6105, is derived. Table 2 reports four mortality outcomes with printed event counts, percentages, rates per 100 patient-years, hazard ratios with 95% confidence intervals, and P values. Table 3 repeats the cardiovascular and all-cause mortality outcomes across baseline medical-therapy and device splits. Table 1 gives baseline characteristics for survivors (N = 5467) and non-survivors (N = 638) of cardiovascular death. Those two groups are defined by outcome, not by randomized allocation. The Methods section states that hazard ratios came from Cox proportional hazards analyses with unadjusted nominal P values. The six figures were not used, and no value in this report was read off a figure.

## Audited Claims & Verbatim Quotes

The following printed claims were extracted with `desk.py quote` and checked:

1. Cardiovascular death, Table 2: "0.83 (0.71-0.97) .020".
2. All-cause mortality, Table 2: "0.84 (0.74-0.97) .015".
3. Sudden cardiac death, Table 2: "0.75 (0.56-0.99) .042".
4. Heart-failure-related death, Table 2: "0.71 (0.54-0.94) .016".
5. Composite primary endpoint, Results text: "HR 0.93, 95% CI 0.83-1.04", for time to cardiovascular death or hospitalization for heart failure.
6. Discussion text: "17% relative risk reduction for cardiovascular death" and "16% relative risk reduction for all-cause" mortality. These percentages equal one minus the printed hazard ratios, 0.83 and 0.84 (derived). The article calls the estimates relative risk reductions although they are hazard ratios.
7. Table 1, women: "1307 (23.9)" among survivors and "133 (20.8)" among non-survivors.

## Deterministic Forensic Verification

Five `table_ratio_and_subgroup` checks in `log_ratio_ci_midpoint` mode were run, each with the verdict REPRODUCED_CLEAN:

- Cardiovascular death: ratio 0.83, CI 0.71 to 0.97, reported P 0.020, decimals 2. The geometric midpoint of the printed CI is 0.8299 (derived), and the P value recomputed from the CI is 0.0192 (derived).
- All-cause mortality: ratio 0.84, CI 0.74 to 0.97, reported P 0.015. The midpoint is 0.8472 (derived), and the recomputed P is 0.0116 (derived).
- Sudden cardiac death: ratio 0.75, CI 0.56 to 0.99, reported P 0.042. The midpoint is 0.7446 (derived), and the recomputed P is 0.0478 (derived).
- Heart-failure-related death: ratio 0.71, CI 0.54 to 0.94, reported P 0.016. The midpoint is 0.7125 (derived), and the recomputed P is 0.0154 (derived).
- Composite primary endpoint: ratio 0.93, CI 0.83 to 1.04, with no printed P value. The midpoint is 0.9291 (derived).

Each midpoint lies inside the rounding bounds computed by allowing every printed endpoint to move by 0.005. The printed P values lie inside the bounds computed from the printed hazard ratio and CI rounding. The checks were run in addition to the following recomputations, which are reported here but not counted as verified checks:

- Table 2: all eight percentages match the printed one-decimal values when computed as events divided by the arm size.
- Table 2: events divided by the printed rate give implied person-years. The four outcomes agree within each arm. The overlap of their rounding intervals is 5129 to 5168 (derived) for vericiguat and 5087 to 5116 (derived) for placebo.
- Table 3: all 34 rows, or 68 percentage cells, match the printed one-decimal values. For all 16 subgroup splits (eight per outcome, including the three-level therapy count), the subgroup Ns sum to 3053 and 3052, and the event counts sum to 292 and 346 for cardiovascular death and to 377 and 440 for all-cause mortality. Implied person-years summed across each split fall within the bounds implied by Table 2 for every split.
- Table 1: all 30 n (%) cells match the printed one-decimal percentages computed on the printed group sizes. NYHA classes sum to 5467 and 638. Region categories also sum to 5467 and 638.
- Interaction P values: for the 14 binary subgroup splits, a Wald approximation from the printed subgroup hazard ratios and CIs gives values that differ from the printed P values by at most 0.028 (derived). All 14 printed values lie inside the rounding bounds computed over the six printed inputs of each split.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the derivation path from printed counts and rates to the checks. The crude rate ratios are derived from the printed rates per 100 patient-years, with rounding bounds of plus or minus 0.05 on each rate. They are 0.838 (0.825 to 0.852) for cardiovascular death, 0.849 (0.838 to 0.860) for all-cause mortality, 0.727 (0.689 to 0.767) for sudden cardiac death, and 0.708 (0.673 to 0.745) for heart-failure-related death. These are unadjusted ratios. They are not expected to equal the stratified Cox estimates, and they overlap the printed rounding intervals of the hazard ratios.

For the P values, the rounding bounds are 0.0119 to 0.0293 for cardiovascular death, 0.0063 to 0.0195 for all-cause mortality, 0.0379 to 0.0591 for sudden cardiac death, and 0.0111 to 0.0208 for heart-failure-related death (all derived). The sudden cardiac death bounds span 0.05, so the significance decision at alpha 0.05 is not fixed by rounding for that row. For the other three outcomes, every rounding-compatible value lies below 0.05. A printed cardiovascular-death P value would have had to lie outside 0.0119 to 0.0293 to contradict the printed CI.

For the subgroup interaction P value of 0.050 for loop-diuretic use on cardiovascular death, the rounding bounds computed from the printed subgroup estimates are 0.040 to 0.059 (derived). Its position relative to 0.05 is therefore not fixed by rounding. The printed values for the other binary splits lie inside their bounds. No printed value needed to be replaced to reproduce the printed figures.

## Falsification Checks & Alternative Explanations

- Precheck lead, Table 1 baseline (Carlisle-type test): the precheck flagged six baseline variables. The test assumes randomized allocation to arms, and Table 1 compares survivors with non-survivors. Differences in age, haemoglobin, ejection fraction, and renal function between outcome-defined groups are expected and do not establish an allocation problem. The lead was therefore not counted.
- Race rows, Table 1: the printed categories sum to 5630 for survivors (printed N 5467; excess 163, or 102.98 percent, derived) and to 662 for non-survivors (printed N 638; excess 24, or 103.76 percent, derived). Footnote a states that the Black row includes participants who self-identified as multi-racial including Black, which indicates overlapping categories. The size of the overlap is not printed, so the excess is not attributed numerically and was not counted.
- eGFR categories, Table 1: the survivor categories sum to 5360, which is 107 short of 5467 (1.96 percent, derived). The non-survivor categories sum to 626, which is 12 short of 638 (1.88 percent, derived). No missing-category row is printed. The shortfall is noted and was not counted.
- Terminology: the article describes hazard-ratio effects as relative risk reductions. The percentages in the Discussion match one minus the printed hazard ratios, so the numbers are consistent with the printed estimates.
- Unadjusted nominal P values are stated in the Methods, and no multiplicity adjustment is described. The subgroup and outcome P values are therefore nominal. This does not change the arithmetic results above.
- The Table 3 "Events, %" column with its confidence intervals appears to use time-to-event estimates. It cannot be recomputed from the printed counts and was not checked.

## Limitations & Scope of Verdict

The verdict covers arithmetic consistency among the printed values in Tables 1 to 3 and the quoted text. The five kernel checks cover the four Table 2 mortality outcomes and the composite primary hazard ratio. The verdict does not assess trial design, outcome adjudication, the choice of model, or clinical interpretation. No individual participant data were available, so no patient-level reanalysis was performed. The precheck recorded one supplementary file reference. It was not retrieved, and no claim in this report depends on it. The six figures were not read. Rounding bounds assume that printed decimals are rounded values rather than truncated values. The Carlisle-type and interaction outputs from precheck were treated as leads only, and the report states which values were recomputed in this audit.

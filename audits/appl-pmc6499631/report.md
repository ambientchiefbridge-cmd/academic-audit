# Audit Report: Effect of a maternal and newborn health system quality improvement project on the use of facilities for childbirth

- Work ID: `appl-pmc6499631`
- Track: `applied-econ`
- DOI: `10.1111/tmi.13220`
- PMCID: `PMC6499631`
- Journal: Tropical Medicine & International Health

## Target Work & Canonical Source Anchors

The article reports a cluster-randomised study of a maternal and newborn health quality improvement programme (MNH+) in four rural districts of Pwani Region, Tanzania. Twelve of 24 primary care facilities were randomly allocated to the intervention, and their catchment areas were compared with twelve control facilities using difference-in-differences analysis of facility delivery. The article was published in 2019. The canonical source is the PMC JATS record (`pmc_pmc6499631`, `jats_xml`), whose hash and retrieval endpoint are listed in the bundle metadata. The Results, Methods, Discussion, Tables 1 to 3 and the figure captions were read from that record.

The primary outcome is the proportion of women whose most recent delivery occurred in a health facility. The household survey covered 6083 observations from 5992 unique women across baseline (2012) and endline (2016), with midline data collected in 2014. Table 1 reports descriptive statistics by arm and round, Table 2 reports risk ratios and difference-in-differences effects, and Table 3 reports intermediate outcomes. The supporting information (Appendices S1 to S7) and the ISRCTN registry record were not retrieved, so their contents are not tested here.

## Audited Claims & Verbatim Quotes

Primary estimate, Results, verbatim: "This translates to an absolute increase of 6.7 percentage points (95% CI: 0.6, 12.8) in a linear model". The Abstract prints the same interval as "(95% Confidence Interval: 0.6, 12.8)".

Discussion, verbatim: "The increased relative risk of 10% corresponds to an absolute increase in utilisation of 6.7 percentage points (95% CI: 0.06, 12.8)." This is the only printed lower limit that differs from 0.6.

Table 2, effect row, verbatim: "Effect of MNH+ 1.10 1.00, 1.21 0.041 1.08 0.98, 1.19 0.112 1.42 1.17, 1.71 <0.001". The columns are full population unadjusted, full population adjusted, and previous home birth, unadjusted.

Results text for the adjusted estimate, verbatim: "The adjusted relative risk is 1.08 with a 95% CI of 0.98, 1.19 (Table 2)". For the home-birth subgroup: "The intervention was associated with a 40% relative increase in facility delivery (RR: 1.42, 95% CI: 1.17, 1.71)." The next sentence reads "Adjusting for covariates resulted in an adjusted RR of 1.43 and 95% CI of 1.14, 1.79 (Table 2)".

Model statement, verbatim: "We used generalised estimating equations with an exchangeable correlation structure and a log link to estimate risk ratios."

## Deterministic Forensic Verification

The bundle holds 6 submitted checks. Four are REPRODUCED_CLEAN (three log-ratio midpoint checks and one text-to-table match) and two are CLAIM_CONSISTENCY_MISMATCH. Every check has an inventory entry with a status.

Ratio cells: 54 printed ratios with intervals were recomputed by rounding-bound arithmetic on the log scale (script count after the last change). These are 24 cells in the Table 2 effect, year, intervention and district blocks, 14 covariate cells in the adjusted block, and 16 cells in Table 3. All 54 contain the printed ratio inside the rounding-bound midpoint range. Of these, three full-population and home-birth rows were taken to the kernel (`chk-ratio-full-unadjusted`, `chk-ratio-full-adjusted`, `chk-ratio-home-unadjusted`), and all three passed. The kernel sealed no other ratio row. The Age covariate (1.00, 1.00 to 1.00) has a zero-width interval and was treated as containment only.

P values: 24 printed p values in the Table 2 effect, year, intervention and district blocks were tested against the p range implied by their printed interval under rounding bounds. Every printed value lies in its range; the printed "<0.001" entries are inequalities and are consistent. No nhst check was run because no test statistic is printed. Rows run: 24; passed: 24; sealed: 0.

Text-to-table: the Results text's home-birth RR (1.42, 1.17 to 1.71) matches Table 2 exactly (`chk-text-table-home-rr`, pass). The primary interval in the Results and Abstract is internally consistent: (0.6 + 12.8) / 2 = 6.70, equal to the printed estimate.

Discrepancy: the Discussion lower limit 0.06 differs from the Results and Abstract value 0.6 (`chk-ci-lower-discussion`, CLAIM_CONSISTENCY_MISMATCH, does not affect the headline). The check uses the same endpoint, unadjusted linear model, population and unit on both sides. The midpoint test makes the error visible: (0.06 + 12.8) / 2 = 6.43 (derived), which does not equal the printed 6.7.

Second discrepancy: the Methods give the media index range as "(range 0–9)", and the Table 1 footnote reads "Media index range (0, 12)" (`chk-media-index-range`, CLAIM_CONSISTENCY_MISMATCH, does not affect the headline). The upper limits differ by 3 points for one index, against a tolerance of 1.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the discrepancy, the two candidate lower limits give different midpoints. With 0.6, the midpoint is 6.70 (derived), matching the printed estimate. With 0.06, it is 6.43 (derived). The printed estimate and upper limit therefore favour 0.6. The sign of the interval does not change under either value, because both lower limits are above zero. The significance decision for the primary linear estimate is unchanged, and the headline estimate of 6.7 percentage points is the same in every place it appears.

For the ratio checks, the rounding-bound midpoints are narrow. For the full-population unadjusted RR, the midpoint range is 1.0950 to 1.1050 (derived), which contains 1.10. For the adjusted RR it is 1.0749 to 1.0849 (derived), which contains 1.08. For the home-birth RR it is 1.4094 to 1.4196 (derived), which contains 1.42. None of these depends on a modelling choice beyond the printed interval.

The adjusted home-birth estimate is cited as RR 1.43 (1.14, 1.79), but Table 2 prints only an unadjusted column for that group. The printed values are internally consistent, since sqrt(1.14 x 1.79) = 1.4285 (derived), which rounds to 1.43, but the cited table does not contain the estimate. It is reported as inconclusive.

Crude difference-in-differences. The printed percentages give 71.7 to 85.3 in the intervention arm (a rise of 13.6 points) and 72.3 to 81.1 in the control arm (a rise of 8.8 points). The crude contrast is 4.8 points and a ratio of 1.06 (both derived), against the printed 6.7 points and RR 1.10. The article estimates its effects with GEE models that include district fixed effects and facility clustering, and those weights are not printed. The gap is therefore not a deterministic error, and it is reported as inconclusive.

## Falsification Checks & Alternative Explanations

Discrepancy. Alternative 1: a different model produces the lower limit 0.06. The adjusted linear interval printed in the Results is -0.8 to 13.1, which does not give 0.06 either. Alternative 2: the Discussion refers to a different estimate. The Discussion repeats the same 6.7 estimate and 12.8 upper limit, so the only printed difference is the lower limit. Alternative 3: rounding. The half-units at the printed precision are 0.05 and 0.005, and the gap is 0.54, far outside either.

Home-birth adjusted RR. Alternative 1: the 1.43 estimate is a different model printed in a table not retrieved. The article cites Table 2, which does not print it, so the citation cannot be matched. Alternative 2: an internal arithmetic error. The interval midpoint reproduces 1.43, so the printed interval is internally consistent. Reported as inconclusive rather than a finding.

Sample counts. The Results state 3019 interviews at baseline and 3575 at endline, with 3146 endline women eligible. Table 1 column n sums are 2979 at baseline (1586 and 1393) and 3104 at endline (1739 and 1365), and together they give the stated 6083. The baseline gap of 40 and the endline gap of 42 are not explained by the 72 on-the-way removals, which the article gives as a single total without a round split. No count covers these gaps, so they are reported as inconclusive.

Table 1 percentages. Every percentage is printed as a whole number at column n values of 1365 to 1739. At these sizes every whole percent is reachable by some integer count, so no percentage can fail and none is sealed. The previous-home-delivery figures in the Results (40.5 and 38.1) are consistent with 100 minus the Table 1 previous-facility shares (59 and 62), within rounding.

Labels and scales. Table 3's row 'Content of ANC care (index of 9 items, mean (SD))' prints risk ratios. A wrong label has no numeric kernel mode, so it is reported as inconclusive.

Media index range. Alternative 1: one range is the possible range and the other the observed range. An observed maximum of 12 cannot exceed a possible maximum of 9, and the paper does not say that 9 is an observed value. Alternative 2: two indices. The paper describes one, built from radio, newspapers and TV. The printed means of 3.18 to 3.38 fit either range.

## Limitations & Scope of Verdict

The verdict is FINDING_CONFIRMED on two printed discrepancies, neither of which affects the headline. It rests on the article body and its tables. The Supplementary appendices (S1 to S7), the ISRCTN record and the figures were not retrieved or read as values, so the sensitivity analyses and the pre-specified analysis plan were not checked. The article's own disclosure that the home-birth subgroup was added after baseline data were seen is noted; it was not tested.

The checks test arithmetic consistency between printed intervals, estimates, percentages and p values. They do not test the randomisation, the outcome measurement, the handling of missing data, or the causal reading. The crude difference-in-differences and the model-based estimates cannot be reconciled from aggregates alone, and this limit is stated rather than resolved.

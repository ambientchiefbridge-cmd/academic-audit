# Audit Report: Impact of community masking on COVID-19: A cluster-randomized trial in Bangladesh.

- Work ID: `clin-pmc9036942`
- Track: `clinical-trials`
- DOI: `10.1126/science.abi9069`
- PMCID: `PMC9036942`
- Journal: Science (New York, N.Y.)

## Target Work & Canonical Source Anchors

The target is a 2022 cluster-randomized trial of community mask promotion in rural Bangladesh, published in Science. The canonical source is the JATS XML record `pmc_pmc9036942` (SHA-256 `daffaf74e220096b426df340777e3798ad7561255cb9bca2b97a8713908f0bc5`). The paper reports baseline information from 342,183 adults, with 572 villages in the analysis. Villages were paired, and one village in each pair was assigned to an intervention that combined mask promotion with in-person reinforcement. The primary outcome is symptomatic SARS-CoV-2 seroprevalence, measured from blood samples collected at endline from symptomatic participants who consented.

The registry anchor is `ctgov_nct04630054` (SHA-256 `55c4f1edc870e381f9c4e0ba6c47bc0ca6a2442470c330a9ab261e4d1a9de9f1`). Its first posting date is 2020-11-16, its enrollment is recorded as 350,000 actual participants, and its primary outcome is symptomatic SARS-CoV-2 infection assessed by antibody testing at 12 weeks after baseline among people reporting symptoms at week 5 or week 9. The paper's primary outcome is described in different words, and the comparison is reported in the verification section. The registry lists an enrollment of 350,000 with the type recorded as actual. It is not compared with the analysed sample, whose size the paper's own tables define.

## Audited Claims & Verbatim Quotes

The audit covers the printed tables and the sentences that state numeric results. The main-text tables are Table 1 (mask-wearing and physical distancing regressions), Table 2 (symptomatic seroprevalence prevalence ratios), Table 3 (WHO-defined symptoms) and Table 4 (seroprevalence by age and mask type, with two samples).

The primary claim is the all-village prevalence ratio in Table 2, printed as "0.905**[0.815, 0.995]". The mask-wearing result in Table 1 is printed as "0.288*** (0.012)", and the text states the regression-adjusted increase as "28.8 percentage points (95% confidence interval = [0.26, 0.31])". The physical distancing coefficient is printed as "0.051*** (0.005)" and described as "0.05 [0.04, 0.06]". The Table 3 all-village symptom ratio is printed as "0.885***[0.834, 0.934]".

Table 4 reports two samples. For the preregistered sample, the surgical-mask all-age ratio is printed as "0.889** [0.780, 0.997]", the cloth-mask 40-49 ratio as "0.713** [0.459, 0.967]", and the cloth-mask 50-59 ratio as "0.838 [0.524, 1.153]". The sample-description sentence reads "Of these, 27,160 (8.0%) reported COVID-19-like symptoms during the 9 weeks since the study began", and a later sentence reads "27,160 (8.1%) reported experiencing COVID-19-like illnesses". On in-person reinforcement, the Results print "regression adjusted estimate = 0.19 [−0.33, −0.05]".

## Deterministic Forensic Verification

Seven checks were sealed: five reproduced cleanly and two are findings. The clean checks are the Table 2 and Table 3 all-village ratios and the Table 4 surgical all-age ratio (interval midpoint containment), and the Table 1 mask-wearing and physical distancing coefficients against their text intervals. The primary-outcome comparison with the registry record was run and left unsealed, for the reason given in the falsification section.

The first finding is the effect of in-person reinforcement, printed as 0.19 with a 95% interval of -0.33 to -0.05. The estimate lies outside its own interval. The midpoint of the interval is -0.19, so the two differ in sign and agree in size.

The second finding is a percentage. The count of 27,160 symptomatic participants out of 336,010 with symptom data is 8.083%, which rounds to 8.1%. One sentence prints 8.0% and another prints 8.1%. At 8.0% the implied count would be 26,713 to 27,048. The two group counts, 13,853 and 13,307, sum to 27,160.

All 32 ratio intervals in Tables 2, 3 and 4 were recomputed. In every one the printed ratio is the arithmetic midpoint of the interval within 0.001, and every significance mark agrees with a normal test on the ratio scale. On the log scale, eight of the intervals would carry a different mark. The intervals were therefore built on the ratio scale, which is what the delta method gives after a Poisson model with a log link. A test for a log-scale midpoint flags two wide rows, the cloth-mask ratios 0.713 [0.459, 0.967] and 0.838 [0.524, 1.153]. Both are exactly centred on the scale the tables use, so they are not errors and are not sealed.

Several derived values were computed by hand and were consistent with the text. The consent share is 10,790 / 27,160 = 39.7%, which matches the printed 39.7%. The 9,512 tested samples are 88.16% of the 10,790 consenting participants, which matches the printed 88.2%. The 336,010 participants with symptom data are 98.2% of the 342,183 baseline participants, which matches the printed 98%.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the two findings. For in-person reinforcement, reversing one sign closes the gap: an estimate of -0.19, or an interval of 0.05 to 0.33. The size of the effect quoted in the text, 19.2 percentage points, is the same either way.

For the 8.0% figure, the rounding bound at one decimal is 0.05 points. The exact value 8.083% lies 0.033 points above 8.05%, so 8.1% is the correctly rounded figure and 8.0% is not. The correction does not change any ratio, interval or test in the paper.

The headline all-village ratio 0.905 [0.815, 0.995] is centred in its interval and is not touched by either finding. The headline mask-wearing coefficient 0.288 with standard error 0.012 gives an interval of 0.2645 to 0.3115, which is consistent with the printed 0.26 to 0.31 after rounding. Raw group means of 13.3% and 42.3% differ by 29.0 points, while the adjusted coefficient is 28.8. The difference is consistent with adjustment for pair fixed effects and covariates, and the raw means are printed to one decimal place, so the gap is not treated as a finding.

The reported reductions of 9.5% and 11.6% follow from the printed ratios: 1 - 0.905 = 9.5% and 1 - 0.884 = 11.6%. The counts of 105 fewer symptomatic seropositives, 1,541 fewer symptomatic people and 354 estimated seropositives prevented are not derived in the text. The stated nonconsenter assumption, scaled by the printed consent share, does not reproduce 354 from 105, and the derivation is not recorded as a finding.

## Falsification Checks & Alternative Explanations

For the reinforcement estimate, the benign explanation is that the regression compared the pilot without reinforcement against the later one, giving a negative coefficient, and the text reversed the sign of the estimate but not of the interval. That explains the mismatch and does not remove it: the printed pair is inconsistent. Table S10, which holds the regression, was not retrieved.

For the ratio intervals, the kernel's midpoint test assumes a log scale. The paper does not name the interval method in the main text and refers to appendix K, which was not retrieved. The tables settle the scale themselves: 32 of 32 intervals are centred arithmetically, including wide ones where the log midpoint differs by up to 0.06.

For the 8.0% figure, the benign explanation is a typographical choice between two sentences. The paper's own data availability and supplement were not used to recompute the count. The count and denominator are printed in the same sentence, and the error is one of rounding.

For the registry comparison, the kernel reports a low lexical overlap between the registered and the published wording of the primary outcome. Overlap of words alone is not a finding. The Methods define endline as 10 to 12 weeks from the start of the intervention, which fits the registered 12 weeks, and both sources define the outcome as symptoms plus a positive antibody test. Amendment history was not searched.

Two further differences were read and left unsealed. The structured abstract gives 12,784 and 13,287 people with symptoms, against 13,307 and 13,853 in the Results; the abstract figures fit the smaller regression sample of Table 3. The p value of 0.066 given for symptoms in cloth mask villages fits the Table 3 column without baseline controls (implied p = 0.067) and not the column with them (implied p = 0.030); the sentence does not say which one it reports.

A public critique thread on the paper was recorded as prior scrutiny. Its content was not reviewed for this audit, and no check depends on it.

For the regression checks, the benign explanation for any gap between the raw group means and the adjusted coefficient is covariate and fixed-effect adjustment. That explanation was tested by recomputing the interval from the standard error, which reproduced cleanly.

## Limitations & Scope of Verdict

This audit used the JATS full text of the paper and the ClinicalTrials.gov record for NCT04630054. Supplementary tables S1 to S10 and appendix K were not downloaded, so the covariate sets, the interval method and the sample definitions in the supplement were not checked. Figure images were not read numerically. The microdata, the village-level counts and the replication files were not available to this audit, so no count-level recomputation of the seroprevalence rates was possible.

The verdict is limited to the printed tables, the printed text and the registry's primary outcome. The findings concern one sign in a secondary result and one rounded percentage in the sample description. They do not assess the validity of the randomization, the measurement of mask-wearing, the choice of outcome or the causal interpretation. The pooled primary ratio and the mask-wearing result are not affected by any finding recorded here.

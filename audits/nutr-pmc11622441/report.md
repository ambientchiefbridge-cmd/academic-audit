# Audit Report: Interactive effects between extreme temperatures and PM2.5 on cause-specific mortality in thirteen U.S. states

- Work ID: `nutr-pmc11622441`
- Track: `nutrition-epi`
- Journal: Environmental Research Letters (2025)
- PMCID: `PMC11622441`

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS full text for PMC11622441, cached at audit time. The study is a time-stratified, bidirectional case-crossover analysis of 6,073,575 deaths from internal causes in thirteen U.S. states between 2000 and 2016. Exposures are daily PM2.5 from a 1 km prediction model, daily minimum and maximum temperature from the Daymet V4 surface, and locally defined extreme heat and extreme cold. Conditional logistic regression estimates the effect of a 10 µg m−3 increase in the 2-day moving average of PM2.5, the effect of extreme temperature, and their interaction, for all internal, circulatory and respiratory deaths. Relative excess risk due to interaction (RERI) is reported with bootstrap intervals.

The printed tables are Table 1 (data sources, no numbers), Table 2 (characteristics of the cases), Table 3 (assessed exposures for cases and controls) and Table 4 (odds ratios, intervals and RERIs). Figures 4 to 6 and Supplements 1 to 13 were not retrieved. The cached source contains no registration identifier.

Group sizes used by the checks are printed in the tables and text: Table 2 gives 6,073,575 cases, the Results give 6 073 575 deaths after exclusions, and Table 3 gives 6,073,535 cases and 20,636,682 controls. The Table 2 and Table 3 headers therefore disagree on the case count, which is one of the sealed findings below.

## Audited Claims & Verbatim Quotes

Claim A, sex distribution of the cases. Quote: "Sex Male 4 918 239 (48.05%) Female 3 155 155 (51.98%) Unknown 181 (0.00%)", under the header "Among cases ( n = 6,073,575)". The three counts sum to 8,073,575, not 6,073,575.

Claim B, case count across tables. Quote from Table 3: "Among cases ( n = 6,073,535) Among controls ( n = 20,636,682)". Table 2 and the Results give 6,073,575.

Claim C, controls per case. Quote: "Controls per case N/A 3.38 (0.49)". Printed controls divided by printed cases is 20,636,682 / 6,073,535 = 3.3978.

Claim D, interaction odds ratios. Quote: "1.013* (1.000, 1.026) 0.013* (0.003, 0.021)" and "1.024* (1.002, 1.046) 0.020* (0.008, 0.031)" and "1.033 (0.991, 1.077) 0.017 (-0.015, 0.036)". The Results repeat these values in text.

Claim E, percentage increase in the PM2.5 coefficient. Quote from the Results: "These represent 75%, 156%, and 214% increases in the coefficient estimates (log-odds ratio) for PM2.5 on those days compared to non-extreme heat days."

## Deterministic Forensic Verification

Kernel runs. All eighteen odds ratios in Table 4 (six PM2.5 effects, six extreme-temperature effects, six interactions) were run through the log-ratio midpoint test. All 18 reproduce: none shows an asymmetry or midpoint gap beyond the printed rounding. Seven of them have intervals wider than 0.05 on the ratio scale and are sealed as passing checks. The other 11 have intervals of 0.05 or less and no reported p, so the test can only check containment there and they are not sealed. The interval method for the odds ratios is not named in the Methods, so the symmetric log-scale test was applied; the RERI intervals are stated to be bootstrap intervals and were not tested.

Table 2 sums. Seven count blocks were added: sex, race, education, residence state, RUCA group, Köppen–Geiger class and type of death. Six of the seven sum exactly to 6,073,575. The sex block sums to 8,073,575, which is 2,000,000 more than the header. Changing the first digit of the male count from 4 to 2 gives 2,918,239, which makes the block sum exactly 6,073,575 and gives 48.05% of the header n. The sealed check records this single-digit alternative.

Table 2 percentages. Of the 35 printed percentages in Table 2 (the three sex rows, four race rows, four education rows, 13 state rows, four RUCA rows, four Köppen rows and three death-type rows), 33 reproduce on 6,073,575 when rounded to the printed decimals. The two that do not are the sex rows. Male at 48.05% reproduces only with a count of 2,918,239; the printed male count gives 80.98%. The printed female percentage 51.98% does not follow from the printed count 3,155,155, which gives 51.95%. Summed, the three printed sex percentages give 100.03, outside the 99.985 to 100.015 range that rounding can produce for three exclusive parts. Because the counts print with spaces between digit groups, the gate cannot bind them, so these percentages are reported by hand and not sealed.

Table 3. Extreme-event counts sum exactly: heat 63,110 and cold 74,040 make 137,150, and controls 213,763 and 245,149 make 458,912. The printed percentages 46.02, 53.98, 46.58, 53.42, 2.26 and 2.22 reproduce on those denominators (6 of 6 checked values reproduce when recomputed by hand). The controls-per-case mean of 3.38 does not: printed controls divided by printed cases gives 3.398, which rounds to 3.40. No kernel checks a per-case mean against printed totals, so this is reported and not sealed.

Table 2 and Table 3 case counts. The Table 2 header gives 6,073,575 cases and the Results give 6 073 575 deaths remaining, which is the sum of the exclusions subtracted from 9 620 761. The Table 3 header gives 6,073,535. The two headers describe the same case set. Their difference is 40 deaths, which is 40 times the one-death tolerance (two half-units) allowed for whole-number counts. This is sealed.

Results text against the tables. The mean temperature, mean PM2.5 and extreme-event counts quoted in the Results match Table 3. The age mean and SD match Table 2. The text's percentage increases were recomputed from the printed odds ratios with rounding bounds: 75% (all internal, heat): point 76.6%, rounding range 72 to 82%, printed value inside range: True; 156% (circulatory, heat): point 159.3%, rounding range 151 to 168%, printed value inside range: True; 214% (respiratory, heat): point 218.1%, rounding range 208 to 229%, printed value inside range: True; 51% (all internal, cold): point 50.7%, rounding range 47 to 55%, printed value inside range: True; 51% (circulatory, cold): point 50.6%, rounding range 46 to 55%, printed value inside range: True; 148% (respiratory, cold): point 144.1%, rounding range 137 to 152%, printed value inside range: True. Each printed value lies inside its range, so none is sealed.

Sealed results. 2 checks were sealed as findings: the sex-block sum (supplement conservation) and the Table 2 and Table 3 case count (matched claim consistency). 7 checks were sealed as passing: the seven wide-interval odds ratios. Rows run: 18 odds ratios, 18 passed, 7 substantive, 11 containment-only. Rows sealed: 9 in total.

Leads. The leads scan returned no count or percentage leads and no estimate-versus-interval leads for this paper.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The two sealed findings are arithmetic disagreements within the descriptive tables. The sex block would close with one digit changed (male count 2,918,239 in place of 4,918,239). The case count would close with one digit changed in the Table 3 header (6,073,575 in place of 6,073,535). Neither change feeds the interaction odds ratios in Table 4, which are estimated from the case-crossover data and are not derived from the Table 2 or Table 3 headers.

Sensitivity to the midpoint test. The seven substantive odds ratios have midpoint gaps between 0.0001 and 0.0008 on the ratio scale, far smaller than the printed rounding. Under a different interval method the midpoint would move, so the passing result rests on the symmetric assumption. The PM2.5 and interaction rows, where the printed intervals are narrow, are containment-only and are not evidence for the midpoint assumption.

Significance wording. The Results say that for the 2-day moving average, significant interactions with extreme heat were observed only for circulatory deaths. Table 4 marks the all-internal interaction 1.013 (1.000, 1.026) with an asterisk. The printed limits give an approximate z of 1.97 by the symmetric approximation, consistent with the asterisk. The sentence and the table therefore disagree on the all-internal row. A matched comparison cannot encode the word "only", so this is reported and not sealed.

## Falsification Checks & Alternative Explanations

Alternative 1, a different denominator for the sex block. A denominator other than the header n does not close the block: the sex counts sum to 8,073,575 with any denominator, so the sum itself is the discrepancy. Changing the first digit of the male count to 2 closes the sum and also gives the printed 48.05%. Changing the first digit of the female count to 1 closes the sum too, but gives 19.02% against the printed 51.98%. The source of the error is stated as a possibility, not assumed.

Alternative 2, Table 2 and Table 3 describe different case sets. The table captions and headers both describe deaths from internal causes after exclusions in the same window, and the Results give the same count as Table 2. No stated exclusion accounts for 40 deaths, so the matched comparison stands.

Alternative 3, controls per case counted over a subset. If controls with missing exposure were dropped, the per-case mean would fall, but the paper does not say so. The 3.38 value is therefore unexplained by the printed text and is reported as inconclusive.

Alternative 4, rounding of the percentages. The Table 2 sex percentages were recomputed at the printed precision. The female value would need a count between 3,156,741 and 3,157,347 to reproduce 51.98%, and the printed count lies outside that range.

Alternative 5, the Table 4 interval method. If the paper used profile or bootstrap limits for the odds ratios, the symmetric test would not apply. The Methods do not name an interval method for the odds ratios, so this cannot be ruled out from the text. The seven substantive passing rows are consistent with the symmetric method.

Unsealed items. Table 2 female percentage and sex percentage sum (not binding), Table 3 controls-per-case mean (no kernel), the significance sentence (quantifier), the 16-year and seventeen-year wording, the Michigan GEOID listing, and the RERI point estimates (component odds ratios not printed). Supplements 1 to 13 and Figures 4 to 6 were not retrieved.

## Limitations & Scope of Verdict

The verdict rests on the printed tables and text. The case-crossover data, the supplementary tables, the figure images and the bootstrap RERI intervals were not retrieved, so model fits and stratified results are not checked. The findings are arithmetic on printed values: count sums, a per-case ratio of printed totals, and the header case counts of two tables. They do not claim that the underlying analysis is wrong. The interaction odds ratios in Table 4 reproduce from their printed intervals. The two sealed findings do not touch those estimates and are rated as not affecting the headline result.

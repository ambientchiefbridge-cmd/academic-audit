# Audit Report: The Impact of Integrated Community Case Management of Childhood Diseases Interventions to Prevent Malaria Fever in Children Less than Five Years Old in Bauchi State of Nigeria.

- Work ID: `appl-pmc4742484`
- Track: `applied-econ`
- DOI: `10.1371/journal.pone.0148586`
- PMCID: `PMC4742484`

## Target Work & Canonical Source Anchors

- `pmc_pmc4742484` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=4742484&retmode=xml` (SHA-256: `131a21149545ddc72f3200607a63971a639547914f7a3e54c7a5fe1db06e1a6a`)

The article reports a pre- and post-intervention study in four local government areas of Bauchi State, two intervention and two control, with household fever as the outcome. The Methods describe 3,910 sampled households, 2,277 before and 1,633 after the intervention, and the Results report 5,814 under-five children (3,077 and 2,737). Table 1 gives baseline and end-line characteristics, Table 2 gives contingency-table proportions and odds ratios, and Table 3 gives the logistic regression. No supplementary file appears in the cached record, and no registration number is printed, so no registry comparison was made.

## Audited Claims & Verbatim Quotes

The Abstract reports fever prevalence falling from 56.6 percent to 42.5 percent, and an intervention odds ratio of 0.52 (95% CI 0.48 to 0.66). The Results report the bed-net odds ratio of 0.783 with the interval "0.67-0.95", the interaction odds ratio of 1.703 with the interval "1.64-3.15", and the overall protection of 43.4 percent. The Discussion reports "the collective intervention provided as much as 58.1% protection" and "the children in the highest socioeconomic group had 16.7% increased odds of fever". Table 2 prints the bed-net interval as "(0.67-0.92)" and Table 3 prints the treatment odds ratio as 0.562 (0.480 to 0.659) and the interaction as 1.703 (1.357 to 2.138).

The Methods sentence "2277 and 1633 households in the pre- ... and post-intervention periods" conflicts with the Abstract's "from 1,588 and 1601 households". The post-intervention row of Table 2 prints a total of 1631, while Table 1 and the Methods give 1633.

## Deterministic Forensic Verification

Sixteen checks were run and sealed. Nine are contingency checks: three blocks of Table 1 (bed-net, socioeconomic and fever) and six rows of Table 2 (bed nets, no bed nets, intervention, control, pre-intervention and post-intervention). Seven are matched text-to-table or text-to-text comparisons, including one of direction. Four checks pass: the Table 1 bed-net block, the Table 1 socioeconomic block, the Table 2 bed-net row and the Table 2 post-intervention row. Twelve do not pass.

Table 1 bed-net and socioeconomic blocks: every column total reproduces the printed group sizes (1,120; 1,157; 2,277; 730; 903; 1,633), and every printed percentage matches the count divided by its column total at one decimal with half-up rounding.

Table 1 fever block: the post-intervention counts do not sum to the printed totals. Control: 327 plus 402 gives 729, against the printed 730. Intervention: 366 plus 536 gives 902, against 903. Total: 693 plus 938 gives 1,631, against 1,633. Four printed percentages (44.9, 40.6, 42.5 and 57.5) reproduce on the implied denominators 729, 902, 1,631 and 1,631, not on the printed totals, which give 44.8, 40.5, 42.4 and 57.4. The bed-net row of the same table sums to the printed totals, so the fever row and the bed-net row disagree on the same children or households.

Table 2 rows. The pre-intervention proportion 1,289 of 2,277 is 56.61 percent, printed 56.5. The control proportion 1,003 of 1,849 is 54.25 percent, printed 54.4. The intervention proportion 979 of 2,059 is 47.55 percent, printed 47.6. The no-bed-net proportion 457 of 823 is 55.53 percent, printed 55.6. These four rows miss by 0.1 to 0.2 percentage points, and each is sealed separately. The printed 54.4 is reproduced on implied denominators of 1,843 to 1,845, and the printed 47.6 on 2,058. The printed 56.5 is reproduced only on 2,280 to 2,283, and the printed 55.6 on 822. Table 2 totals for the control and intervention groups (1,849 and 2,059) equal the Table 1 pre-intervention group sizes plus the fever-row post-intervention sums (729 and 902), not the printed Table 1 totals (730 and 903).

Difference-in-differences direction (`chk-cc-did-direction`). The Abstract states that "the interventions significantly reduced occurrence of fever in the intervention group (OR = 1.70, 95% CI: 1.36–2.14)". Table 3 prints the same estimate as the interaction of treatment and time period, 1.703 (1.357 to 2.138). The Methods code control as 0 and intervention as 1, and pre as 0 and post as 1, with fever as the outcome. Under that coding the implied post/pre fever odds ratio is 0.390 in the control group and 0.390 x 1.703 = 0.664 in the intervention group (derived). Fever fell in both groups and fell less in the intervention group. The raw counts agree: prevalence fell from 60.4 to 44.9 percent in control and from 53.0 to 40.6 percent in intervention, with post/pre odds ratios of 0.534 and 0.606 (derived). The printed estimate has the opposite direction to the stated effect.

Other matched comparisons, all sealed as mismatches. (1) Bed-net odds ratio upper bound: 0.95 in the Results text, 0.92 in Table 2. (2) Intervention odds ratio: 0.52 in the Abstract, 0.562 in Table 3; the Results text gives 0.56. (3) Interaction lower bound: 1.64 in the Results text, 1.357 in Table 3; the Results interval matches the constant term's interval in Table 3 (1.635 to 3.150). (4) Pre-intervention households: 2,277 in the Methods, 1,588 in the Abstract. (5) Highest socioeconomic odds increase: 17.9 percent in one Discussion paragraph, 16.7 percent in another; Table 3 gives 1.179, which is 17.9 percent. (6) Post-intervention households: 1,633 in the Methods, 1,601 in the Abstract.

Overall protection, not sealed. The Results and Abstract give 43.4 percent for post- against pre-intervention. A later Discussion paragraph says the "collective intervention provided as much as 58.1% protection". No estimator is stated for 58.1 and no printed value yields it, so the two may be different quantities.

Hand checks not sealed. All Table 2 odds ratios and their intervals were recomputed from the printed counts with the Woolf (log) method. The bed-net odds ratio 0.7829 and the intervention odds ratio 0.7646 reproduce, and the intervals (0.671 to 0.914 and 0.674 to 0.867) agree with the printed values at two decimals except for the bed-net upper bound (0.914 against 0.92) and the post-versus-pre upper bound (0.644 against 0.65). The paper does not state how its intervals were computed, so these two differences were not sealed as findings. The post-versus-pre odds ratio of 0.5663 reproduces. The prevention fractions equal one minus the odds ratio, and their intervals follow from the odds-ratio intervals in the same way. Table 3 standard errors, z values and intervals were spot-checked for the bed-net, time, treatment and interaction rows and agree within the rounding of the printed standard errors. The adjusted regression itself cannot be rebuilt from the printed table, so no regression check was sealed.

Rows run: 16 sealed checks (9 contingency, 7 claim-consistency). Rows sealed: 16. Checks that pass: 4. Checks that record a discrepancy: 12. Hand checks listed above: the Table 3 spot checks and the Woolf interval comparisons.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Each counterfactual summary states the value that would reproduce the printed figure. For the Table 1 fever row, the implied denominators are 729, 902 and 1,631, and the printed totals would require the fever counts to be 328, 367 and 695 with the same no-fever counts. Only the fever counts change under that reading, and the total would then give 42.6 percent, not the printed 42.5, so the single-count reading does not close every cell. For the Table 2 rows, the summaries give the implied denominators directly.

Rounding bounds were derived from each printed value at its printed precision. None of the four Table 2 proportions is inside the half-unit tolerance of its printed value, so none is treated as rounding. The bed-net upper bound of 0.92 would fall inside the rounding tolerance only under an interval method that gives 0.915 or more; the Woolf method gives 0.914, and no other method was identified in the analysis, so the difference is recorded as unresolved. The intervention interval matches at printed precision and needs no such reading.

Sensitivity to the choice of denominator is the main mechanism in the Table 1 and Table 2 misses. If the printed totals (730, 903, 1,633) are correct, the fever row is short by one or two in each cell; if the fever row is correct, the printed totals are high by the same amounts. The paper does not state which, and the text does not name the individuals whose classification would reconcile the two.

## Falsification Checks & Alternative Explanations

Weighting was tested as a benign explanation. The Methods state that the logistic regression was weighted with inverse probability sample weights. That statement covers the regression only, and the contingency analysis is described without weights. The Table 1 bed-net and socioeconomic blocks reproduce as unweighted counts, which argues against weighting in the descriptive tables.

Missing data was tested. The Methods state that all under-five children in each household were included, which is the only statement on exclusions. No missing-data footnote appears in Table 1 or Table 2. The shortfalls in the fever row therefore cannot be attributed to a documented exclusion.

Unit of analysis was tested. The Methods describe the analysis of household fever, and the Abstract and Results report child counts (3,077 and 2,737). The table totals match the household counts in the Methods, not the child counts. A child-level reading would not explain the printed Table 1 totals, which sum to the household numbers.

The Table 2 interval method was tested under the Woolf (log) approach. Other standard methods were not recomputed, so the two differences in the odds-ratio bounds are recorded as unresolved rather than as errors.

The direction of the interaction was tested against two alternatives. Reversing one base category would invert the odds ratio, but Table 3 prints "base = baseline" and "base = control", and reversing both leaves the interaction unchanged. Reversing the outcome is excluded because the paper reads the odds ratios below 1 for period and treatment as less fever. The unadjusted ratio of odds ratios from Table 1 is 1.13, which is above 1 as well. The size of the adjusted estimate, 1.703, cannot be reproduced from the printed aggregates, and only its direction is used here.

A missing fever answer for two post-intervention records would explain the fever-row totals of 729, 902 and 1,631. The paper does not state this.

## Limitations & Scope of Verdict

The verdict covers the three tables, the Abstract and the Results and Discussion text as cached. No supplementary file appears in the cached record. The regression model, its weights and its covariance matrix are not printed, so the adjusted odds ratios were not recomputed. The Woolf method was applied to the unadjusted contingency tables; the paper does not state its method for those intervals. Figures were not extracted and no figure value was used. The cached record prints no registration number.

Printed values are every entry of Tables 1 to 3 and each number quoted in the Abstract, Results and Discussion. Derived values are the percentages recomputed for checking, the odds ratios and Woolf intervals computed from printed counts, the implied denominators, and the unadjusted ratio of odds ratios. No value was read off a figure image. The verdict FINDING_CONFIRMED rests on arithmetic failures in printed counts and percentages, on printed text that disagrees with printed tables, and on the direction of the difference-in-differences estimate. That last item affects the headline claim. It does not show that the program had no effect: fever fell in both groups, the study is not randomized, and the areas differed at baseline. The findings are sealed as provisional because the authors have not been asked to reconcile the two sets of totals.

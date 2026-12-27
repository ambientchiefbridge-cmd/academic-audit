# Audit Report: Preferences for COVID-19 Vaccination Campaign Features in the US Public: A Discrete Choice Experiment

- Work ID: `nutr-pmc8378751`
- Track: `nutrition-public-health`
- PMCID: `PMC8378751`
- Journal: PLOS ONE; fieldwork 15 to 22 March 2021

## Target Work & Canonical Source Anchors

- `pmc_pmc8378751` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8378751&retmode=xml` (SHA-256: `2daf26050f3b31dbab4ec1495594efbfe06dc4f2c2d28464d4702413178650bc`)

The article reports a nationally representative discrete choice experiment of N = 2,985 US adults according to the Results and Table 2; the Abstract gives N = 2,895. Mixed logit models give mean preferences, latent class analysis gives four phenotypes (six subgroups in the Results text), and a weighted multinomial logit model (Table 3) gives relative risk ratios (RRR) for latent class membership against the "social proof" group. The cached XML contains three tables and five figures. Figure images were not read as numerical sources. The seven supplementary files named in the article (S1 to S4 Tables and appendices) were not retrieved, so no value that appears only in them was tested. The article states no trial registration.

## Audited Claims & Verbatim Quotes

The audit covers the abstract and results statements of preference estimates with their intervals, the Table 2 characteristics and intention counts, the Table 3 relative risk ratios, and the Results statements that quote those ratios.

Results, mean preference for annual over one-episode vaccination: "annual (booster) vaccinations compared to one vaccination episode for long-term immunity (mean preference 0.79; 95%CI: -0.89 to -0.70)". The Abstract gives the same contrast as "vaccinating once rather than annually (mean preference: -0.79; 95%CI: -0.89 to -0.70)".

Results, age and political affiliation predictors: "those who were older in age were more likely to prioritize vaccination service features (per 10-yr increased age: RRR 1.16; 95%CI: 1.28 to 3.12) or inherent vaccine features (per 10-yr increased age: RRR 2.00; 95%CI: 1.28 to 3.12)". The Republican and Black/African American RRRs are quoted in the same paragraph as RRR 1.73, 2.36, 2.16 and 2.00.

Results, sample count: "Of 2,985 survey respondents 38% had already received at least one vaccine dose. Of those who were unvaccinated (1,821 respondents), 41.6% reported that they would definitely get vaccinated, 28.6% would probably get vaccinated, 18.4% would probably NOT get vaccinated and 9.8% would definitely NOT get vaccinated."

Table 3, age row: "Age (per 10-year increase) 1.14 0.99 1.33 0.077 1.18 1.06 1.32 0.002". Table 3, Republican row: "Republican 1.69 0.96 2.95 2.31 1.48 3.60 2.13 1.36 3.34". Table 3, Black/African American row: "1.10 0.60 2.04 1.61 1.03 2.51 1.97 1.25 3.10".

Table 2 header and intention columns: "Total (N = 2,985) Already vaccinated (N = 1,137) Definitely get a vaccine (N = 796) Probably get a vaccine (N = 530) Probably NOT get a vaccine (N = 340) Definitely NOT get a vaccine (N = 182)".

Table 2 male row: "Male gender 1,111 (37.2%) 448 (39.4%) 329 (41.3%) 175 (33.0%) 101 (29.7%) 58 (31.9%)". The Other race footnote lists N = 50, 8, 39, 1 and 37.

## Deterministic Forensic Verification

Seventeen checks were sealed: eleven FINDING_CONFIRMED checks and six REPRODUCED_CLEAN checks. The eleventh finding is the sample size: the Abstract prints N = 2,895 for the experiment, while the Results text and the Table 2 header print 2,985. The difference of 90 is far outside the rounding tolerance of a count. The six clean checks are three Table 2 percentage rows across the five intention columns (male, Hispanic/Latino and Black/African American, each with its own column N and printed percentages), one footnote conservation check (the Other race subgroup counts 50, 8, 39, 1 and 37 sum to the printed 135), and two log-scale midpoint checks on Table 3 ratios (age, vaccine features, 1.18 with 1.06 to 1.32, p = 0.002; no college versus some college, vaccine features, 1.55 with 1.03 to 2.33, p = 0.036). The verification tool reports the sealed verdict and the check list.

Finding, mean preference (`chk-annual-pref-containment`). The Results sentence prints the mean preference as +0.79 with a 95% interval of -0.89 to -0.70. A value of +0.79 lies outside this interval under any rounding of the printed values. The Abstract prints the same contrast as -0.79 with the same interval, and the Results text describes the contrast as a negative preference. The sign is therefore a transcription difference in the Results sentence.

Finding, age RRR for service delivery (`chk-age-svc-containment`). The Results sentence prints an RRR of 1.16 with a 95% interval of 1.28 to 3.12. The point estimate lies outside its own interval. Table 3 prints 1.14 (0.99 to 1.33, p = 0.077) for the same row. The interval that the text prints for this row is the interval printed for the two other age and race RRRs in the same paragraph, and it does not match any row of Table 3.

Findings, text against Table 3 (`chk-age-vacc-rrr`, `chk-age-svc-rrr`, `chk-rep-svc-rrr`, `chk-rep-vac-rrr`, `chk-rep-ind-rrr`, `chk-blk-ind-rrr`). Six RRRs quoted in the Results paragraph on predictors of latent class membership differ from the Table 3 values for the same contrast, group and reference: age for vaccine features (text 2.00, Table 3 1.18), age for service delivery (text 1.16, Table 3 1.14), Republican for service delivery (text 1.73, Table 3 1.69), Republican for vaccine features (text 2.36, Table 3 2.31), Republican for indifferent (text 2.16, Table 3 2.13), and Black/African American for indifferent (text 2.00, Table 3 1.97). Each gap is larger than the two half-units of the printed two-decimal values, so the matched comparison fails in every case. The article describes the Table 3 model as the demographic model and the text cites Table 3 for these predictors. No second set of demographic coefficients is printed, and the article does not state that the text uses another specification.

Finding, unvaccinated count (`chk-unvax-flow`). The Results give 1,821 unvaccinated respondents. The four intention columns of Table 2 are disjoint and sum to 796 + 530 + 340 + 182 = 1,848. The total of 2,985 less the 1,137 already vaccinated is also 1,848. The printed 1,821 differs from both by 27.

Finding, percentages of the unvaccinated group (`chk-unvax-pct-text`). On the printed denominator of 1,821, the four percentages of the Results sentence do not reproduce: 41.6% against 43.7%, 28.6% against 29.1%, 18.4% against 18.7%, and 9.8% against 10.0%. On the Table 2 denominator of 1,848 (derived, not a printed token and therefore not bound), 18.4% and 9.8% reproduce, while 41.6% (43.1%) and 28.6% (28.7%) do not.

Clean checks. The male row reproduces on five columns: 448 of 1,137 (39.4%), 329 of 796 (41.3%), 175 of 530 (33.0%), 101 of 340 (29.7%) and 58 of 182 (31.9%). The Hispanic/Latino row reproduces: 142 of 1,137 (12.5%), 122 of 796 (15.3%), 95 of 530 (17.9%), 52 of 340 (15.3%) and 32 of 182 (17.6%). The Black/African American row reproduces: 225 of 1,137 (19.8%), 155 of 796 (19.5%), 156 of 530 (29.4%), 107 of 340 (31.5%) and 59 of 182 (32.4%). Each of these rows also sums to the printed total column (1,111, 443 and 702).

Rows run and not sealed. The intention columns partition the sample, and the race, schooling, political-affiliation and reasons-for-hesitancy blocks sum exactly to their printed totals (for example 225 + 155 + 156 + 107 + 59 = 702, 189 + 180 + 158 + 109 + 76 = 712, and 407 + 103 + 198 are the printed hesitancy totals over the 522 respondents who did not intend to vaccinate, derived as 340 + 182). The Region and Setting blocks do not reproduce the Total column: the Definitely-get column sums to 795 against the printed 796, and the Total column for Region sums to 2,984 against 2,985 (647 + 610 + 1,196 + 531). The printed percentages in those rows reproduce on 795 (for example 700 / 795 = 88.1% for urban, definitely get), so the block omits one respondent who did not report a region or setting. The article does not state a missing-data denominator for these rows, so the shortfall is listed here and not sealed.

Race rows in the cached XML place the already-vaccinated count before the total; each cell was matched to its column by its denominator. The Table 2 block for Region has the columns in the same order in some rows. Two Table 2 values flagged by the leads listing, for example 1,913 (64.1%) for White respondents in the already-vaccinated column, are the total column in the cached layout and reproduce on 2,985. Table 3 p values for the race and political-affiliation blocks are block-level tests and were not recomputed.

Other rows checked by hand. The Table 2 counts of deliberative (407, 78%), distrustful (198, 37.9%) and dissenting (103, 19.7%) reasons reproduce on the 522 respondents who did not intend to vaccinate (for example 407 / 522 = 78.0%). The four preference-group shares (46.1%, 8.8%, 13.2% and 31.9%) sum to 100.0% but cannot be recomputed from printed counts. Several subgroup intervals in the Results text contain their point estimates, for example -4.51 (-5.21 to -3.80) and 3.73 (3.31 to 4.15).

The Results sentence "Two vaccination doses were less preferred than a single vaccination dose (mean preference -0.29 to -0.37 to -0.20)" prints a malformed interval. The Abstract prints the same contrast as -0.29 (-0.37 to -0.20). The Results sentence was not sealed because the malformed interval cannot be bound to a single printed interval.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the sign finding, the counterfactual is a sign of -0.79 in the Results sentence. That value lies inside the printed interval and matches the Abstract, so the finding depends only on the Results transcription. For the age finding, the counterfactual is an RRR of 1.14 with the Table 3 interval 0.99 to 1.33 (p = 0.077), which is not significant at 0.05. The Results sentence presents the same age association as significant, so the sensitivity of that claim is not to rounding but to the choice between the text and the table.

For the six RRR findings, the largest gap is 0.82 (the age RRR for vaccine features, 2.00 against 1.18), and the smallest is 0.02 (the age RRR for service delivery, 1.16 against 1.14). A matched value within two half-units would be 0.01 or less at two decimals, so the gaps are not rounding effects.

For the unvaccinated-count finding, the counterfactual that reproduces the printed 1,821 would require one of the four intention columns to be 27 smaller than printed. No single printed column is within rounding of that value, and the Table 2 intention columns sum exactly to 1,848 with the total minus the already-vaccinated column.

For the percentage finding, the counterfactual denominator is 1,848, which leaves two of four shares unreproduced. The 41.6% and 28.6% shares would reproduce on neither 1,821 nor 1,848.

## Falsification Checks & Alternative Explanations

For the sign finding, the Abstract gives the sign as negative, and the Results text describes a negative preference, so a benign reading of +0.79 as a magnitude is excluded by the interval itself.

For the age RRR finding and the six RRR text differences, the Table 3 model is the demographic multinomial logit described in the Methods, and the text cites Table 3 for the same predictors. The article says that a separate model used vaccination status as the predictor. The Results sentence about age, Republicans and Black/African Americans is in the demographic paragraph, so the vaccination-status model is not the source of the quoted values. The paper does not state a different specification for the quoted values, so no alternative was accepted. The RRRs were not rerun from the choice data, which are not published.

For the unvaccinated-count and percentage findings, possible explanations include a respondent excluded from intention (for example an unsure or missing answer), or a different base for the text. The Table 2 eligibility rows (Yes 1,716, No 928, Unsure 341) and the intention columns for unvaccinated respondents total 2,985 and 1,848, and the article gives no exclusion that explains 27 respondents.

For the Region and Setting shortfall, one respondent without a region or setting is the explanation that the percentages support. The article prints no missing-data footnote for those rows, so this explanation is listed and not sealed.

For the Table 2 race rows, the cached layout has the already-vaccinated column before the total in some rows. This does not change any count or percentage, since every cell reproduces on its own column N.

## Limitations & Scope of Verdict

This verdict covers the printed numbers in the cached JATS XML. The survey instrument, the choice-task design, the sampling weights, the mixed logit and latent class estimates and their standard errors, and the Figures were not recomputed, because the choice-level data and the supplementary tables were not retrieved. Table 3 weights are printed as weighted, but the weights are not published, so no weighted recomputation was possible.

The verdict is FINDING_CONFIRMED on eleven table and text entries. The findings are classed as not affecting the headline. The Abstract's preference estimates and preference-group shares are not contradicted, and its conclusions do not mention age. One Results claim is affected: the text presents older age as a significant predictor of the service-delivery group, while Table 3 gives an interval that includes 1 (0.99 to 1.33, p = 0.077). The verdict does not test whether the conclusions about vaccine enforcement or delivery preferences are correct, which depend on the unpublished choice data.

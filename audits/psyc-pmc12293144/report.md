# Audit Report: Strengthening Early Childhood Protective Factors Through Safe and Supportive Classrooms: Findings from Jump Start + COVID Support.

- Work ID: `psyc-pmc12293144`
- Track: `psych-behavior`
- DOI: `10.3390/children12070812`
- PMCID: `PMC12293144`
- Journal: Children (Basel, Switzerland) (2025)

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS full text, `pmc_pmc12293144`. Every quotation in this bundle is taken from that text. The paper reports a cluster randomized trial in 30 early childhood education centers in South Florida, with 608 children and 190 teachers in the analysis tables. Table 1 gives child demographics by intervention group (JS+CS and HC2), Table 2 gives teacher demographics, and Table 3 gives child outcome estimates (four DECA subscales and three SDQ subscales) at baseline and follow-up. The Results also report 70 mediation models (Supplementary Tables S1 and S2). The ClinicalTrials.gov record for NCT05445518 is listed in the examination inventory and was not compared with the paper. The supplementary tables were not retrieved. No figure image was read, and no value in this report was read off a figure.

![Mechanism diagram](diagrams/mechanism.svg)

## Audited Claims & Verbatim Quotes

Five statements were checked against tables in the paper and were sealed as claim or table conflicts. First, the Table 2 teacher ethnicity test is printed as chi-square with 2 degrees of freedom, 10.03, and p = 0.007. Second, Results 3.1 gives p < 0.0001 for the JS+CS effect on DECA attachment/relationships (beta = -2.4879), while Table 3 prints p = 0.0105 for the same treatment row. Third, Methods 2.2 states that 608 children participated, while the Table 3 baseline column headers give N = 304 for JS+CS and N = 367 for HC2, which sum to 671. Fourth, Methods 2.1 and the Abstract place the study in 30 ECE centers, while Methods 2.4 gives 24 centers randomly assigned. Fifth, the Table 1 header gives 287 and 317 children by arm, which sum to 604, beside a total of 608. The exact quotations are in the `source_locator` and `additional_locators` fields of the five sealed checks.

Other claims were checked and are recorded in the examination inventory. These include the Table 3 p values, the Table 1 and Table 2 chi-square tests, and the printed percentages. The Results text also states that no treatment-by-time interaction was significant, which Table 3 supports (all interaction p values are above 0.05).

## Deterministic Forensic Verification

The paper has three tables, five figures and one supplement. Percentages were recomputed on the sum of their own block. In Table 2, the Total column sums to 185 for education and 188 for ethnicity, so 12/188 = 6.38 is the ethnicity value, printed 6.4.

Rows run: 12 chi-square tests (six in Table 1, six in Table 2), 159 printed percentages in Tables 1 to 3, 21 Table 3 p values checked against their printed estimate and SE, 29 mediation Z values checked for tail probability (24 in Results 3.2, three in the Results 3.3 change-score models, and two in the GEE indirect-effect models), two weighted-mean overall values (Table 1 and Table 2 age), and four cross-table or text-table statistics. Rows sealed: 5 (chk-1 to chk-5). Rows that miss: 5 (chk-1 to chk-5). Rows near a threshold: the change-score indirect effect p = 0.017 (Results 3.3) recomputes to 0.01635 to 0.01656, which is inside the rounding of the printed inputs but at the upper edge. The GEE indirect effect p = 0.078 (protective factors, Results 3.3) recomputes to 0.0779 to 0.0805 and is also at the edge.

Chi-square tests: all 11 tests other than the Table 2 ethnicity test reproduce at printed precision. For example, Table 1 race gives 13.25 with df 5 and p = 0.02115, Table 1 English proficiency gives 4.897 with p = 0.0269, and Table 2 education gives 6.862 with df 7 and p = 0.4434.

Percentages: every printed percentage in Tables 1 and 2 reproduces to one decimal on its own block sum. The block sums are 278, 307 and 585 for Table 1 race (JS+CS, HC2, Total), 284, 315 and 599 for Table 1 ethnicity, 82, 103 and 185 for Table 2 education, 84, 104 and 188 for Table 2 ethnicity, and 75, 86 and 161 for Table 2 secondary language. The column N values differ from these sums because of footnoted missing data. Table 3 missing counts reproduce on their column N (304 or 367) to one decimal.

Table 3 p values: each of the 21 printed p values reproduces from its printed estimate and standard error under a normal reference, within the rounding of the printed estimate and SE. The printed p = 0.0105 for the attachment treatment effect is among these 21 and is consistent with its own estimate and SE.

Sealed checks:
- chk-1, contingency, Table 2 teacher ethnicity. Printed chi-square(2) = 10.03 and p = 0.007. The printed 2 by 5 counts give Pearson chi-square(4) = 11.33, p = 0.0231. The kernel classes this as a margin-level impossibility (CONTINGENCY_MARGIN_IMPOSSIBILITY) because the p mismatch does not change the decision at alpha = 0.05.
- chk-2, claim consistency (matched), treatment effect on DECA attachment/relationships. Text p < 0.0001 against Table 3 p = 0.0105.
- chk-3, claim consistency (matched), children at baseline. Methods 2.2 gives 608 against 304 + 367 = 671 in the Table 3 headers.
- chk-4, claim consistency (matched), ECE centers. Methods 2.1 and the Abstract give 30 against 24 randomized in Methods 2.4.
- chk-5, claim consistency (flow), Table 1 header. 287 + 317 = 604 against the printed total of 608.

Not sealed, with reasons:
- Mediation significance statements (Results 3.2 and 3.3). The Results call several Z values significant. Four of these do not reach 0.05 under either tail: job demands to externalizing (Z = 1.553; two-sided p = 0.120, one-sided 0.060), job demands to total behavior problems (Z = 1.605; 0.109, 0.054), teacher resilience to total protective factors (Z = -1.607; 0.108, 0.054), and HERS-C to externalizing (Z = 1.572; 0.116, 0.058). Nine more are significant under one tail only, including safety practices to attachment (Z = 1.818; 0.069, 0.035) and safety practices to externalizing (Z = -1.699; 0.089, 0.045). No kernel mode binds a verbal significance call to a printed Z without a printed p, so these are reported here and not sealed. The paper does not state whether its tests are one- or two-tailed.
- Estimating model. Methods 2.5 describes generalized estimating equations. The Table 3 footnote says the effects are from mixed-effects models. Which model produced the Table 3 estimates is not stated. The p values recompute from the printed estimates and SEs, but the estimates themselves cannot be recomputed from the text.
- Weighted overall means. The Table 1 overall age mean (3.46) reproduces only with the 604 non-missing children, not the printed N of 608 (3.436). The Table 2 overall age mean (44.39) implies 186 teachers from its F degrees of freedom, not 190. Both overall means depend on per-arm n values the paper does not print, so they are recorded as inconclusive.
- Registry. The ClinicalTrials.gov record lists an actual enrollment of 1,505 and lists the Health Environment Rating Scale as a primary outcome. The paper's Results do not present that scale as a primary outcome. A registry comparison was not run.

## Counterfactual Mechanism & Sensitivity Analysis

For chk-1, the teacher ethnicity test, the printed statistic and p are internally consistent (chi-square 10.03 with df 2 gives p = 0.0066), but the printed counts do not produce that statistic. Pearson chi-square on the printed 2 by 5 table gives 11.33 with df 4 and p = 0.0231. A permutation test with 20,000 relabelings (seed 1) gives p = 0.0175. Merging the five categories into three groups (all 25 partitions) does not reproduce chi-square 10.03, and dropping two categories gives values between 1.75 and 8.23. At alpha = 0.05 both the printed and recomputed p values are significant. At alpha = 0.01 the decision differs.

For chk-2, the printed estimate (-2.4879) and SE (0.9724) give z = -2.558 and a two-sided p of 0.0105. A p below 0.0001 would need |z| of about 3.9, which the printed SE rules out. The text's p < 0.0001 therefore cannot come from the printed SE under the same estimate.

For chk-3, Table 3 prints N = 304 and N = 367 at baseline and the same N values at follow-up. Their sum, 671, exceeds the 608 children stated in Methods 2.2 by 63. Table 1 gives per-arm n values of 287 and 317, which differ from the Table 3 N values by 17 and 50.

For chk-4, the study reports 30 centers in Methods 2.1 and the Abstract, and 24 centers randomized in Methods 2.4 (12 per arm). The difference is 6 centers.

For chk-5, the two arm counts in the Table 1 header fall 4 short of the total. The gender rows also sum to 604, so the header may count children with recorded gender. The age test in the same table prints F(1, 606), which uses 608 children in two groups.

For the sensitivity of the mediation statements, a one-tailed or two-tailed reading changes which Z values are significant (see the list above). Four statements are not significant under either reading, so the conclusion from those four does not depend on the tail choice.

## Falsification Checks & Alternative Explanations

For chk-1, the paper labels the test as chi-square and prints df 2, but a 2 by 5 table has df 4. The Table 2 footnote describes missing data and within-group percentages, and the Ethnicity row sums (84 and 104) match the printed block sums, so the footnote does not explain the mismatch. The Methods describe no covariate model for teacher demographics. Permutation and Pearson p values both differ from the printed 0.007. The printed table could have been collapsed or filtered in a way the paper does not state, but none of the 25 three-group collapses or 10 three-category subsets reproduces the printed statistic.

For chk-2, the paper gives GEE in Methods 2.5 and mixed-effects models in the Table 3 footnote. A different model could yield a p below 0.0001 for the same estimate, but the paper prints no second p value for this estimate and does not state which model the text refers to. The alternative is recorded and not cleared.

For chk-3, Table 3's N values could count children with any record at any time point, but the paper does not state this and gives no other count. Table 3's missing counts are computed on the same N values, which supports reading N as the denominator the paper uses.

For chk-4, the paper does not state whether 6 centers were excluded before randomization or whether 30 counts centers approached rather than centers enrolled. The reading is not supported by the text and is recorded as unresolved.

Table 1 and Table 2 footnotes state that percentages are calculated within intervention groups and that sample sizes vary by characteristic because of missing data. These footnotes explain the gaps between column N values and block sums. They do not explain the Table 2 ethnicity mismatch, the Table 1 arm totals or the Table 3 child count.

## Limitations & Scope of Verdict

The overall verdict is FINDING_CONFIRMED on five conflicts between the text and the tables, or within a table's own statistics. It is not a verdict on the intervention's effectiveness or on the paper's conclusions. The estimating model for Table 3 is not stated, so the estimates cannot be recomputed. The supplementary tables, including the 70 mediation models, were not retrieved. The mediation significance claims were not sealed because no kernel mode binds them to a printed p. The registry record was not compared. Each sealed check is provisional and is limited to the printed values named in its source locators. The headline impact is recorded as unclear for chk-1 to chk-4; chk-5 does not affect a headline result.

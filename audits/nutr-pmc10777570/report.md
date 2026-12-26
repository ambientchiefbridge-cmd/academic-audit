# Audit Report: Trajectories of health conditions and their associations with the risk of cognitive impairment among older adults: insights from a national prospective cohort study.

- Work ID: `nutr-pmc10777570`
- Track: `nutrition-epi`
- DOI: `10.1186/s12916-024-03245-x`
- PMCID: `PMC10777570`
- Journal: BMC medicine

## Target Work & Canonical Source Anchors

- `pmc_pmc10777570` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=10777570&retmode=xml` (SHA-256: `95ab74d3d4cea8424547bcaeca2e464fec7df354298bea8be09db22ee9878b0d`)

The study is a prospective cohort analysis of 4,319 adults aged 60 years or older from eight waves of the Health and Retirement Study (2002 to 2018). Latent class trajectories of sleep disturbances, depressive symptoms, ADL limitations, IADL limitations and multimorbidity were estimated from four examinations between 2002 and 2010. Cognitive impairment (a 27-point HRS cognitive score of 11 or less) was then followed from 2010 to 2018 with Cox models. The paper reports 1,230 incident cases over 25,914 person-years. The audit used the JATS full text in the source snapshot. The Additional file 1 supplement (Tables S1 to S10 and Figure S1) was not retrieved and is not downloaded, so no value from it is used.

## Audited Claims & Verbatim Quotes

The audited claims were the printed counts and percentages in Table 1 (baseline characteristics by cognitive status) and Table 2 (case counts, class sizes and hazard ratios with 95% confidence intervals for each trajectory, in three models), together with the numbers quoted in the Results text for trajectory class sizes.

Verbatim quotes used for the text-versus-table comparison:

- "characterized by maintaining low scores (ADLs limitations = 4080 [94.5%]; IADLs limitations = 3906 [90.4%])"
- "ADLs limitations = 239 [5.5%]; IADLs limitations = 3906 [90.4%]"
- Table 2, IADLs limitations block: "IADLs limitations Low 1158/4193 (27.6)" and "Increasing 72/126 (57.1)"

The text states that the low IADL trajectory contains 3906 participants (90.4%) and that the increasing IADL trajectory contains 3906 participants (90.4%). Table 2 prints 4193 participants in the low class and 126 in the increasing class. The Table 2 counts sum to the analytic cohort of 4,319 (derived); the two text counts sum to 7,812 (derived).

![Mechanism diagram](diagrams/mechanism.svg)

## Deterministic Forensic Verification

Thirty-nine kernel checks were run on printed values, and all thirty-nine are sealed. Sixteen are contingency checks: eleven cover Table 1 (ten blocks, each a partition with its own printed P value, plus the normal and impaired N row), and five cover the cases-over-N percentages in Table 2. Twenty-one are log-scale midpoint checks on every printed hazard ratio with its 95% interval in Table 2 (Models 1 to 3). Two are matched claim-consistency checks comparing the text's IADL class sizes with Table 2.

Table 1 percentages reproduce in every block against the printed column denominators (3,089 normal, 1,230 impaired, 4,319 overall). The printed P values reproduce as follows. For the 2x2 blocks for gender (0.582), residence (0.37) and smoking (0.501) the Yates-corrected chi-square matches the printed value; the uncorrected value does not. For the other blocks, the uncorrected Pearson chi-square matches. The paper does not name its test, so each block is sealed with the variant that reproduces it, and this choice is stated for each check. All Table 2 percentages reproduce as printed. Every hazard-ratio interval is centred on its estimate on the log scale within the rounding bounds of the three printed values. No Table 2 hazard ratio falls outside its interval.

Two checks fail. Both compare the Results text with Table 2 and are sealed as CLAIM_CONSISTENCY_MISMATCH. The low-class size is printed as 3906 in the text and 4193 in Table 2 (difference 287). The increasing-class size is printed as 3906 in the text and 126 in Table 2 (difference 3,780). Table 2 class sizes (4193 and 126) sum to 4,319, which matches the cohort count in the flow description, so the table values are internally consistent. The Table 2 counts with percentages reproduce, so the disagreement lies between the text and the table.

Table 1 flow arithmetic from the Methods reconciles: 23,212 at baseline minus the printed exclusions (329, 14,447, 366, 2,150, 710, 294, 506 and 91) equals 4,319. This is a count-sum check only and is not counted as substantive. The printed case counts in Table 2 for each trajectory block sum to 1,230, which matches the cognitive-impairment column of Table 1 and the Results text.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the two failing checks the counts that reproduce the printed percentage and the surrounding totals are as follows. The printed 90.4% of 4,319 is 3,906, so the text's own percentage and count agree with each other. The Table 2 totals for the IADL block give a low class of 4,193 (97.1%) and an increasing class of 126 (2.9%). If the text's 3,906 for the low class were correct, the increasing class would be 413, which is not the figure printed in Table 2. The 3,906 figure coincides with the printed depressive-symptoms low-class count (3,906 of 4,319), which suggests a transcription copy. This is an inference, and the paper does not confirm it.

Sensitivity: changing the text value does not alter any printed hazard ratio, because the Table 2 hazard ratios and intervals are computed from the Table 2 class counts, and those counts are internally consistent. The discrepancy therefore concerns the descriptive class sizes and the percentage printed with them. Under the rounding bounds of each printed percentage, 90.4% of 4,319 lies between 3,903 and 3,906, so the text's count is consistent with its own percentage at the printed precision.

## Falsification Checks & Alternative Explanations

For the two text-versus-table checks the alternatives considered were: (a) a different analytic population, which is ruled out because both Table 2 class sizes sum to the full 4,319; (b) a different time window, which is ruled out because the text and Table 2 both describe the 2002 to 2010 trajectories; and (c) a different adjustment, which is ruled out because class sizes are unadjusted counts. No benign alternative reproduces 3,906 as the IADL low or increasing class size.

Items not sealed, with the reason for each:

- Subgroup interaction P values (urban P = 0.049; smoking P = 0.033) are printed in the text. The paper does not state which interaction test was used, so the value cannot be recomputed deterministically. A two-group z test on the printed subgroup estimates, treated as independent because the subgroups are disjoint, gives P of about 0.09 for urban versus rural and about 0.005 for smoker versus non-smoker. That is a different test from the one the paper reports and is not used as a finding.
- Subgroup hazard ratios printed in the Results text (rural 1.39, urban 2.30, non-smoker 1.27, smoker 2.77) come from Figure 3. Their intervals are log-symmetric within rounding, but the figure was not inspected, so the values are reported as printed in the text only.
- The total-score hazard ratio of 1.49 (1.32 to 1.67) per risk trajectory point is printed in the text but does not appear in any retrieved table. Its interval is log-symmetric within rounding, but the estimate cannot be reproduced from the paper.
- The adjusted models behind Table 2 are described only in general terms, and the individual data are not downloaded, so the hazard ratios cannot be refitted. Only the printed values were checked.

## Limitations & Scope of Verdict

The verdict covers the printed numbers in the JATS full text: Table 1, Table 2, the Methods flow and the Results text. The HRS source data are not downloaded, so no model was refitted. The Additional file 1 supplement, including the adjusted disease models (Table S6) and subgroup tables (Tables S7 to S10), was not retrieved and is not downloaded, so claims that depend on it are outside the scope of this audit. The two failing checks are discrepancies between printed values in the same paper; they do not establish which value is correct. The sealed verdict is FINDING_CONFIRMED with headline impact does_not_affect_headline: the headline hazard ratios are reported in Table 2 with class counts that are internally consistent, and the text counts do not enter them.

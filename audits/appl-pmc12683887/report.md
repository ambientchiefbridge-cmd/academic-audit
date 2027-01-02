# Audit Report: Approval of extreme right-wing organizations and social movements and support for political violence in the United States: findings from a nationally representative survey.

- Work ID: `appl-pmc12683887`
- Track: `applied-econ`
- Journal: Injury epidemiology (2025)
- PMCID: `PMC12683887`

## Target Work & Canonical Source Anchors

- `pmc_pmc12683887` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12683887&retmode=xml` (cached JATS full text; the source digest is recorded in the bundle's `source_snapshot.json`)

The study is a cross-sectional online survey of US adults drawn from a probability-based panel. Of 15,449 invited panel members, 8,620 completed the survey (completion rate 55.8%). Respondents were classed by their approval of 8 organizations and movements into non-approval, weak, moderate and strong approval groups. Respondents who could not rate most of the organizations were left unclassified (3,794). The outcomes are weighted percentages, adjusted prevalence differences (aPDs) and q-values. The supplement (Additional file 1, Tables S1 to S3 and the model comparisons) was not retrieved. The survey weights are not printed in the article.

## Audited Claims & Verbatim Quotes

The Results text gives an adjusted prevalence difference for expecting to shoot someone, and cites Table 3: "would shoot someone (aPD 16.2pp, 95% CI 6.7pp, 27.7pp; q = 0.03) (Table 3 )". Table 3 prints "16.2 (6.7,25.7; 0.03)" in the strong approval column of the same item. The upper limits differ.

The abstract gives four percentages with their 95% confidence intervals. Each one is also printed in a results table, so each was compared with its table cell:

Strong approvers, willing to kill (abstract): "29.1% (95% CI 18.4%, 39.8%) of strong approvers were very or completely willing to kill someone"

Strong approvers, very or extremely likely to shoot (abstract): "18.1% (95% CI 8.5%, 27.7%) thought it very or extremely likely that they would shoot someone"

Non-approvers, willing to kill and very or extremely likely to shoot (abstract): "prevalences among non-approvers were 0.9% (95% CI 0.5%, 1.2%) and 0.6% (95% CI 0.3%, 0.9%), respectively"

Matching table cells: "Very or completely willing 25 13.4 (7.8,19.0) 26 29.1 (18.4,39.8)" (Table 2, kill item); "Very or Extremely likely 12 6.0 (2.3,9.8) 14 18.1 (8.5,27.7)" (Table 3, shoot item); "Very or completely willing 29 0.9 (0.5,1.2) 22 3.0 (1.6,4.4)" (Table 2, kill item, non-approval column); "Very or Extremely likely 17 0.6 (0.3,0.9) 12 1.8 (0.7,3.0)" (Table 3, shoot item, non-approval column).

The Methods state how the percentages were produced: "To generate prevalence estimates, we calculated unadjusted and adjusted weighted percentages and 95% CIs using the survey and srvyr packages in R."

## Deterministic Forensic Verification

Five checks are sealed, each a claim_consistency matched comparison of one printed value and its two printed limits at one decimal. One fails and four pass.

The failing check is `chk-shoot-apd-upper-ci-text-vs-table3`. The estimate (16.2), lower limit (6.7) and q-value (0.03) agree between the Results text and Table 3. The upper limit is 27.7 in the text and 25.7 in the table, a gap of 2.0 points against a combined tolerance of 0.1. I compared all 14 adjusted differences that the text quotes from Tables 1 to 4. The other 13 match their table cells exactly, including limits and q-values.

The four passing checks compare the abstract with the tables. All gaps are 0.0.

1. `chk-kill-strong-abstract-vs-table2`: 29.1 (18.4, 39.8) in the abstract and in Table 2. Pass.
2. `chk-shoot-strong-abstract-vs-table3`: 18.1 (8.5, 27.7) in the abstract and in Table 3. Pass.
3. `chk-kill-nonapprover-abstract-vs-table2`: 0.9 (0.5, 1.2) in the abstract and in Table 2. Pass.
4. `chk-shoot-nonapprover-abstract-vs-table3`: 0.6 (0.3, 0.9) in the abstract and in Table 3. Pass.

The passing checks show that the abstract and the tables print the same numbers. They do not show that the weighted estimates are correct.

Items that were not sealed are listed below with the reason for each.

- Block totals of weighted percentages (Tables 1 to 4). There are 54 blocks and 108 block-columns. Of these, 86 sum to less than 100 by more than the rounding bound, which is half a unit for each printed category. The sums range from 96.2 to 100.1, and 16 are below 98. The categories are not stated to be exhaustive, and the paper prints no missing or don't-know category for these items. Unanswered items could explain the shortfall, but the paper does not say so, so the shortfall is unsealed. The full list of block sums is available from the table cells cited above.
- Unweighted n for each item block against the approval-group sizes in the Results text. The text gives non-approval 3,724, weak 778, moderate 247 and strong 77. The Table 2 block totals are 3,710 to 3,717 for non-approval, 774 to 775 for weak, 244 to 246 for moderate and 76 to 77 for strong, depending on the item. The differences are small. Item-level nonresponse could explain them, and the paper does not rule it out. Unsealed.
- The sum of the approval-group sizes and the unclassified group. 3,724 + 778 + 247 + 77 + 3,794 = 8,620, which equals the stated number of respondents. This is a count-only sum, which has no power to detect an error in the estimates, so it is reported here and has no sealed check.
- Adjusted prevalence differences, q-values and their CIs. Each CI printed in the tables is symmetric around its difference within rounding. The one text interval that is not symmetric is the sealed finding. The adjusted models are in the supplement, so the differences cannot be recomputed, and q-values depend on a false-discovery family that is not fully printed. Untested.
- The word "frequently" in the abstract's statement that aPDs exceeded 30 percentage points. 18 of the 84 printed aPD cells across Tables 1 to 4 exceed 30 points. The claim has no stated threshold, so it is not tested.
- The weighted group prevalences in the Results (1.4%, 3.3%, 8.6% and 39.5%). These cannot be recomputed because the weights are not printed and no table prints them.
- Cronbach alpha (0.87, 95% CI 0.82 to 0.91). Item-level data are not printed.

![Mechanism diagram](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

For the failing check, the midpoint of 6.7 and 25.7 is 16.2, which equals the printed estimate. The midpoint of 6.7 and 27.7 is 17.2 (both derived). Every adjusted difference in Tables 1 to 4 sits at the midpoint of its limits within rounding, so the table value 25.7 is the one that fits. If the text printed 25.7, the two places would agree. The interval excludes zero with either limit, so the conclusion for this item does not change.

For each passing check, the counterfactual is the value that the table would need to print for the abstract value to be wrong, or the reverse. For these four the two sources agree, so no change to either value is needed. The sensitivity question is whether a different reading of the printed values could create a disagreement. The only possible source of disagreement is rounding, and a gap of 0.1 or more would be needed at one decimal to exceed the combined tolerance of 0.1. None of the four checks shows a gap of that size.

The weighted percentages depend on the survey weights. Those weights are described in the Methods as Ipsos KnowledgePanel weights with raking adjustments, but the weights themselves are not printed. Because the weights and the design variance are not printed, no alternative weighting scheme can be tested against the printed values. A different design effect would change the CIs, but the checks here compare printed CIs with printed CIs, so a design-effect change would not affect any of them.

The block-sum shortfalls could have two explanations that the printed numbers cannot separate. One is unanswered or don't-know responses that are not printed as categories. The other is a mistake in the printed percentages. If the shortfall were caused by unanswered items, the categories printed in each block would be expected to sum to less than 100 by amounts that vary with the item, which is what the tables show. No single printed value is enough to decide which explanation applies, so the rows are listed rather than sealed.

## Falsification Checks & Alternative Explanations

For the failing check, rounding cannot produce a 2.0-point gap. A different model or comparison group would be expected to move the estimate, lower limit or q-value, and all three are identical. Table 3 prints 27.7 in the row above, as the upper limit of the unadjusted percentage 18.1, so the text value may have been carried over from that cell. The paper does not say so, and this remains a possibility only.

For each passing check, the alternative explanation tested is a difference in population, time or adjustment between the abstract and the table. In all four cases the abstract cites the same item, the same approval group and the same unadjusted weighted percentage as the table. The abstract's "respectively" pairs its two non-approver values with the kill and shoot items in the order the table uses, so the pairing does not create a mismatch.

A second alternative is that the abstract and the table report different quantities that happen to share a value. The item wording and the response categories are the same in each pair (for example, "very or completely willing" for the kill item and "very or extremely likely" for the shoot item). The passing checks therefore compare the same quantity.

The third alternative is that the tables print a value that was later corrected in the text. The four agreeing values do not show this, because the abstract and the tables agree with each other. They do not rule out an error that appears in both places.

The unsealed block sums were tested against two alternatives. The first is a category of unanswered or don't-know responses that the table does not print. That alternative would make block sums fall short by amounts that vary from item to item, which is what the tables show. The second is a misprinted digit in one category. A single misprint could explain one block, but it cannot account for 86 shortfalls spread across 54 blocks, and the paper does not state that the printed categories are exhaustive, so no deterministic check applies.

## Limitations & Scope of Verdict

The verdict covers the printed values in the JATS full text. The supplementary tables, the adjusted models, the survey weights and the underlying respondent data were not retrieved. The five sealed checks compare text and table values only. The finding concerns one upper confidence limit and does not affect the direction or significance of the result. The weighted percentages cannot be recomputed from the printed data, so the four passing checks do not validate the estimates. The verdict does not assess whether the survey sample, the weighting or the outcome questions are valid. It does not assess the causal or policy conclusions of the paper. Any reader who wants a stronger test would need the supplement and the survey weights.

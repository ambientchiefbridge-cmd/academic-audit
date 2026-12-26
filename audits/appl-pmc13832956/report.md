## Target Work & Canonical Source Anchors

The audited article is "Association between dense breast legislation and psychological distress among women undergoing screening mammography in the United States" (PLOS ONE, 2026; DOI 10.1371/journal.pone.0363339; PMCID PMC13832956). The canonical source is the PMC JATS XML, cached and hashed in source_snapshot.json. The checks use the four main-text tables. The Methods describe a quasi-experimental MarketScan analysis (2014-2019) of women aged 40-64 years. The Table 2 header prints the group sizes used as denominators: notification required 1,106,292 and not required 596,940; ultrasound coverage law 211,225 and no law 1,492,007; MRI coverage law 174,281 and no law 1,528,951. The total N is 1,703,232. Supplementary Tables S1 to S8 and Figure S1 were not retrieved, so no check depends on them.

![Path of the Table 2 percentage check](diagrams/mechanism.svg)

## Audited Claims & Verbatim Quotes

The audit covers five groups of printed numbers. First, the Table 1 counts and percentages (age group, urban and rural residence, Charlson comorbidity index groups, insurance type, notification requirement, and the ultrasound, MRI and personal-history rows). Second, the Table 2 counts and percentages for psychological distress, depression, anxiety and stress at 3 and 6 months, and the P column. Third, the 31 odds ratios with 95% confidence intervals and P values in Table 3 (16 rows) and Table 4 (15 rows). Fourth, the joint Wald test reported in the event-study Results, quoted as "9.82, P = 0.133". Fifth, abstract and Results figures that repeat table values, including 3.8% distress within three months, 65.0% in notification states, 12.4% and 10.2% in insurance-law states, and the odds ratios 0.89 (0.80-0.99), 1.02 (0.99-1.05) and 0.93 (0.91-0.95). The contingency and joint-test checks carry input bindings that point to their verbatim quotations; the odds-ratio checks carry the quotation of their row as the source locator. The abstract figures match the table values they describe. The Results figures of 3.5% and 3.9% for ultrasound-law states and 3.6% and 3.9% for MRI-law states also match Table 2.

## Deterministic Forensic Verification

Forty checks were sealed. Six are Table 1 contingency checks: five partitions (age groups, residence, Charlson groups, insurance type and notification) whose printed counts sum to N = 1,703,232, and one single-count check for the ultrasound, MRI and personal-history rows. One Table 2 check covers the 49 printed cells of seven outcome rows, and a second covers the seven printed cells of the 6-month anxiety row. Both pass. The 31 odds-ratio checks use the log-scale midpoint of the printed interval and the interval-versus-P decision. The joint Wald check is a chi-square test with 6 degrees of freedom.

Derived values: the Table 1 age-group counts sum to 1,703,232, and the printed percentages reproduce at one decimal (28.4, 19.3, 19.8, 18.4, 14.1). All 56 count and percentage cells of Table 2 reproduce at one decimal. In each of the eight outcome rows, the Yes and No counts of all three law comparisons add to the printed total (for 6-month anxiety, 7,646 + 58,980 = 66,626). The cell closest to a rounding boundary is the ultrasound "No" cell for 6-month anxiety: 58,980 / 1,492,007 = 3.9531%, which rounds to the printed 4.0.

Table 2 P column: the Methods name chi-square tests. Recomputed with Pearson chi-square (scipy), all 24 printed P values match at printed precision; examples are the 3-month anxiety MRI row (computed 0.0151, printed .015) and the 3-month stress ultrasound row (computed 0.0106, printed .011). These P values were not sealed as separate kernel checks, so they are reported here as recomputed outside the kernel.

Odds ratios: all 31 checks pass. For each row, the printed ratio and the log-scale midpoint of the printed interval agree within the rounding bounds. The overlap between the two rounding ranges is between 0.0039 and 0.0113 on the log scale; the narrowest overlaps are Table 3 personal cancer history (0.0039), Table 3 insurance 'Others or missing' (0.0045), Table 4 HDHP (0.0046), and Table 3 age 45-49 and Table 4 notified-only dense-breast group (both 0.0047). Table 4 insurance "Others or missing" (0.95, 0.91-1.00, P .034) prints an upper limit of 1.00, which contains 1 at printed precision, while P .034 is below 0.05. The P value implies an upper limit of about 0.9961 (derived from the P value), which rounds to 1.00; the printed values are consistent, but the decision is set by a rounding margin.

Joint Wald test: chi-square(6) = 9.82 gives P = 0.13244 (derived). Over the rounding bounds of the statistic (9.815 to 9.825) the P runs from 0.13222 to 0.13266. The printed 0.133 requires P of at least 0.1325, so the printed value is consistent only with the upper part of that range. It is reported as consistent, close to the rounding edge.

## Counterfactual Mechanism & Sensitivity Analysis

The percentage checks are sensitive to small changes in a printed value. The 6-month anxiety cell for the ultrasound "No" group shows this. Its exact percentage of 3.9531% lies 0.0031 points above the 3.95 rounding boundary, so a count of 58,934 or lower would print as 3.9 instead of 4.0. The printed count of 58,980 is 46 above that limit. The check would therefore detect a change of about 50 women in 1.49 million in this cell. Most other cells lie further from a boundary and would tolerate a larger change.

The odds-ratio checks respond to a change of one unit in the second decimal of an interval limit in the rows with the narrowest overlap (0.0039 to 0.0047 on the log scale). Rows with wide intervals, such as a Charlson index of 3 or over, are less sensitive.

The headline estimates are the 3-month distress proportion (3.8%), the ultrasound-law odds ratio of 0.89 (0.80-0.99) and the notification odds ratio of 1.02 (0.99-1.05). The first is 65,461 / 1,703,232 = 3.84%. The other two are consistent with their printed intervals and P values (.032 and .241).

## Falsification Checks & Alternative Explanations

Rounding: each percentage was compared at its printed precision with no added slack. Every cell of Tables 1 and 2 passes on the denominator printed in its own column header.

Missing data: no missing-data footnote is printed under Table 2. The printed group sizes sum to the total in each comparison (1,106,292 + 596,940; 211,225 + 1,492,007; 174,281 + 1,528,951 = 1,703,232). The Table 1 insurance category "Others or missing" is a separate printed category and is not a Table 2 exclusion.

Subsample alternatives: the Results describe a notification-law analysis subset of 1,070,350 women after exclusions. That subset is not used by any Table 2 row, and its supplementary table (S3) was not retrieved, so it does not affect the Table 2 checks.

Rows not sealed: the standardized risks and risk differences (3.867% vs 3.802%; 3.489% vs 3.894%) come from Supplementary Tables S5 and S6, which were not retrieved. They are a different quantity from the raw Table 2 percentages. The missing-state comparison (4.7% distress; 16.9% rural vs 11.7%) comes from Supplementary Table S8, not retrieved. The notification subgroup shares (67.3%, 32.7%, 51.5%) come from Supplementary Table S3, not retrieved. Each of these is listed as unavailable in examination_inventory with its reason.

Alternative explanations for the odds ratios: the checks test internal consistency of the printed intervals and P values. They do not re-estimate the regression, and they cannot tell whether the model adjustment differs from the printed description. The model is described in the Methods as a logistic regression with an extended difference-in-differences design.

## Limitations & Scope of Verdict

The verdict covers only what is printed in the main-text tables and the Results sentences quoted above. No microdata, code or supplementary table was used. The verdict is REPRODUCED_CLEAN: the printed counts, sums, percentages, odds ratios, intervals and the joint Wald test reproduce within rounding in the checks that were run. The 24 Table 2 P values were recomputed outside the kernel and are not sealed. The verdict does not evaluate the study design, the choice of covariates or the policy interpretation.

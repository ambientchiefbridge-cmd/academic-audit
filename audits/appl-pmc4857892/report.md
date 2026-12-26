# Audit Report: The Impact of Repeat HIV Testing on Risky Sexual Behavior: Evidence from a Randomized Controlled Trial in Malawi.

- Work ID: `appl-pmc4857892`
- Track: `applied-econ`
- DOI: `10.4172/2155-6113.1000549`
- PMCID: `PMC4857892`
- Journal: Journal of AIDS & clinical research

## Target Work & Canonical Source Anchors

- `pmc_pmc4857892` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=4857892&retmode=xml` (cached as the full-text JATS XML of the article)

The study randomized 170 serodiscordant couples in Zomba, Malawi to repeated couple HIV testing every four months and 167 couples to a control group that received no additional testing until study completion. After 12 months the analysed samples were 115 treatment and 136 control couples. The article reports seroconversion (Table 3), unadjusted one-year sexual behavior differences (Table 4), couple fixed-effects marginal effects (Table 5), balance at baseline (Table 1) and beliefs about HIV (Table 6). The appendix tables (A1 to A12) and the supplementary material were not retrieved, so the attrition, sensitivity and instrumental-variable results are not tested here.

## Audited Claims & Verbatim Quotes

The Results state that "only 9 of 246 couples seroconverted after one year" and that the seroconversion difference "was not statistically significant (95% CI -2.0%, 7.9%)". Table 3 prints the same difference as "-2.0% - 7.7%". The Results also state that "the treatment group was 15.6 percentage points less likely to report usually having sex without a condom (p=0.013)", while Table 4 prints the same unadjusted difference as "-15.4% **". Table 5 gives the adjusted average marginal effects, and the text states "13 percentage points less likely to report never using a condom (p<0.001)" next to the printed value -0.137 for that row.

## Deterministic Forensic Verification

Six checks were sealed. Four are contingency checks that recompute printed percentages from printed counts and their denominators: the seroconversion counts in Table 3 (3/131 and 6/115), the condom-use block of Table 4 (two arms, three categories, totals 135 and 115), the sex-frequency block of Table 4 (two arms, five categories, totals 135 and 113), and the usually and ever rows of Table 4 (denominators 135 and 114). All 22 printed percentages in these blocks equal the exact count divided by the denominator, rounded half-up to one decimal, and the category counts in each arm sum to the printed arm total. These four checks reproduce.

The fifth check is a claim-consistency comparison of the seroconversion difference's upper 95% bound. The text prints 7.9% and Table 3 prints 7.7%. The matched tolerance is the sum of the two half-units at one decimal, which is 0.1 points. The gap is 0.2 points, so the check fails. An unpooled Wald interval for the difference of 3/131 and 6/115 gives an upper bound of 7.73 and a lower bound of -1.88, so the table value agrees with the interval and the text value does not. The lower bound printed as -2.0 in both places is not reproduced by that interval (-1.9), but the method for the difference is not stated, so the lower bound is not sealed. The check is sealed as a finding.

The sixth check compares the unadjusted difference for usually having sex without a condom. The text prints 15.6 points less likely and Table 4 prints -15.4%. The size of the reduction was compared; the table's minus sign and the text's "less likely" state the same direction. The gap is 0.2 points against a tolerance of 0.1, so the check fails. The printed counts give 15.61, which supports the text value.

Rows that were run but not sealed:

- Table 4 unadjusted differences. Recomputed from the printed counts, the one-year differences are -15.6 (usually, printed -15.4), -11.9 (ever, printed -11.8), -17.3 (never, printed -17.2), -6.0 (4+ times per week, printed -6.1) and 8.3 (couple of times a month, printed 8.2). The other printed differences reproduce. No kernel mode checks a printed difference between two proportions. The text figures 15.6 and 11.9 match the recomputed values. The text-table pair 15.6 and 15.4 is sealed as the sixth check. The pairs 11.9 and 11.8, and 17.3 and 17.2, differ by 0.1, which is inside the matched tolerance.
- Table 5, "13 percentage points less likely to report never using a condom" against the printed -0.137 for that row (13.7 points). The units differ and no binding converts them. Rounded to whole points, 13.7 is 14, so the text figure is off by one point. This pair is unsealed on the unit rule.
- Table 3 control interval (-0.3% to 4.9%). An unpooled Wald interval for 3/131 gives -0.27 to 4.85, which matches. The treatment interval (1.2 to 9.3) also matches Wald. The difference interval does not match Wald at its lower bound. The footnote says only "tests for proportions," so the method is not stated and nothing is sealed.
- Table 4 interval endpoints. For example, the usually row prints (-28.0, -3.2), while a Wald interval from the same counts gives about (-27.9, -3.4). The method is not stated, so these are not sealed.
- Table 5, "1-3 times per week" row: the estimate -0.034 has the interval (-0.07, 0.07). A symmetric interval about the estimate would not be centred on zero. The estimate lies inside the interval, so containment holds and no regression check applies without a standard error.
- Table 1, female control decision block ("Who makes decisions about FP"): 22.1 + 14.7 + 50.0 + 0.0 + 12.5 = 99.3. No count or total is printed for this block, so the 0.7-point shortfall is listed as unsealed.
- Table 3 control denominator (131) against the 136 control couples analysed. The footnote text says denominators are the people tested at the follow-up session, and the paper prints no count of control couples untested, so the five-couple gap is not explained.
- Table 1 and Table 6 percentages are printed without counts or denominators, so they were tested only by summing exhaustive blocks, as described in the Table 1 item above.

Six checks were sealed (four reproduced, two findings). Further rows and statements were recomputed by hand, and each one that does not reproduce is listed above as unsealed with its reason.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the seroconversion finding, the text value that would reproduce Table 3 is 7.7 (the value printed in the table, which agrees with the unpooled Wald upper bound of 7.73). Neither interval method tested reproduces the text value: the unpooled Wald bound is 7.73 and the pooled Wald bound is 7.63, and both differ from 7.9 by more than the 0.1-point tolerance, so the mismatch is not explained by rounding.

The seroconversion and condom-use conclusions are not changed by this discrepancy. The interval (-2.0, 7.7) still includes zero, so the reported non-significance of the seroconversion difference holds with either upper bound.

For the Table 4 difference column, the largest recomputed gap is 0.2 points for the usually row (printed -15.4, recomputed -15.6). The gap is about four times the one-decimal rounding tolerance of 0.05 points, and it is sealed through the text-against-table comparison. The other rows of that column are listed as unsealed because no kernel mode recomputes a printed difference. The printed significance stars for these rows are consistent with the printed intervals (for example, the usually row interval excludes zero at the two-star level).

For Table 5, the 13 versus 13.7 point gap would be closed by reporting 14 points in the text, which is one point more than the paper prints.

## Falsification Checks & Alternative Explanations

For the four passing contingency checks, the alternative denominators were tested. The Table 4 condom-use arms use 135 and 115 and the sex-frequency arms use 135 and 113. Each arm total equals the sum of its printed cell counts, so the printed denominators are the only bases that reproduce the printed percentages. The stated classification rules (least frequent value for condom use, most frequent value for sex frequency, and couple-level outcomes) are quoted in the methods and were used for the denominators.

For the seroconversion finding, the alternatives considered were an unpooled Wald interval (upper 7.73), a pooled Wald interval (upper 7.63) and a text-only typo. The pooled interval gives 7.6 and so also does not match the text value 7.9. The table value 7.7 is reproduced by the unpooled interval, but the paper does not name a method. Under every alternative tested, the text value 7.9 is not reproduced, so the finding is not cleared.

The unadjusted Table 4 differences were checked against the printed counts. The text states 15.6, 11.9 and 17.3 for usually, ever and never, which match the counts. The printed table values differ from those by 0.1 to 0.2 points. The table is labelled unadjusted, so no adjustment explains the difference.

## Limitations & Scope of Verdict

The verdict covers the printed tables and text of the cached article only. The appendix tables, the supplementary material and the data were not retrieved, so the attrition, instrumental-variable and alternative-definition results cited in the text are not tested. The attrition arithmetic in the text is internally consistent: treatment couples 170 less 55 lost gives 115, control couples 167 less 31 gives 136, the treatment losses (23 + 6 + 10 + 12 + 4) sum to 55, and the control losses (17 + 3 + 4 + 7) sum to 31. These are count sums and were not sealed.

The headline behavior result rests on the adjusted estimates in Table 5. The sealed findings concern an interval bound in the seroconversion table and one unadjusted Table 4 difference. They do not affect those estimates or the seroconversion conclusion. The discrepancies left unsealed are listed above with the reason for each. None of the unsealed items changes the direction of any reported effect.

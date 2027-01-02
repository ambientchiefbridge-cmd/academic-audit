# Audit Report: The Association of Work Overload with Burnout and Intent to Leave the Job Across the Healthcare Workforce During COVID-19.

- Work ID: `nutr-pmc10035977`
- Track: `nutrition-epi`
- DOI: `10.1007/s11606-023-08153-z`
- PMCID: `PMC10035977`
- Journal: Journal of general internal medicine

## Target Work & Canonical Source Anchors

The target is a cross-sectional survey analysis of healthcare workers, conducted between April and December 2020 and published in 2023. The sample consists of 43,026 respondents from 206 organizations: 15,142 physicians, 11,040 nurses, 5,730 other clinical staff and 11,114 non-clinical staff (Table 1 column totals, which sum to 43,026). Outcomes are burnout (Mini-Z single item), intent to leave within two years, and self-rated work overload. Role-specific estimates come from propensity-weighted, two-level logistic models with standard errors clustered by organization (Tables 3 and 4). Table 2 gives the raw proportions, and Table 5 gives marginal percentages by practice setting.

The canonical source is the PubMed Central full-text JATS XML, cached for this bundle (source `pmc_pmc10035977`, SHA-256 recorded in `source_snapshot.json`). The supplementary DOCX (132 KB) was not retrieved. No retraction, expression of concern or correction is flagged for this article by the precheck.

## Audited Claims & Verbatim Quotes

The audit covered five groups of printed figures: the percentages and column totals of Table 1; the proportions of Table 2; the Results text figures for the inpatient share, the share of the full sample, the regional organization counts, the female respondents, and the burnout cases; the ratio intervals of Tables 3 and 4; and the percentages of Table 5. Quotations are limited to the printed cells that each check cites, for example the Table 1 row cells `2257 20.5` (nurses, 1 to 5 years in practice) and the Table 3 cell `6.46 (5.97, 7.39)` (nurses, adjusted odds ratio). Each sealed check carries its own source locator. The contingency checks bind each numeric parameter to a printed cell in the cached source, and the sum and ratio checks cite the printed rows they rely on.

## Deterministic Forensic Verification

Twenty checks are sealed, all as failing checks. Sixteen are contingency checks on a single printed percentage against its printed count and denominator (chk-01 to chk-16). Four are denominator-conservation checks on printed counts (chk-17 to chk-20). No passing check was sealed. One ratio interval (nurses, Table 3) sits near the midpoint tolerance and is listed below without a seal.

Counts from the final bundle:

- Table 1 percentage cells: 107 recomputed, 96 reproduce at the printed precision, 11 sealed (chk-01 to chk-11). Seven non-missing nurses race cells reproduce on the block's non-missing subtotal of 10,122 instead of the column N of 11,040; they are counted as passing on that basis.
- Table 1 column sums over the blocks for race and ethnicity, self-reported gender, years in practice, setting and specific roles: 20 block-column sums, 19 conserve to the column N, and the non-clinical gender block sums to 11,184 against 11,114 (chk-17).
- Table 2: 12 printed proportions, all 12 reproduce at one decimal. The four burnout role denominators sum to 40,322 against the printed 40,301 (chk-20). The intent-to-leave denominators sum to 15,465, which matches the printed total.
- Results text: five percentages checked (chk-12 to chk-16), and all five fail at the printed precision. The text and Table 1 counts are also checked against their role-level sums (chk-17 to chk-20).
- Table 3 and Table 4: 16 ratio intervals run through the kernel's log-ratio midpoint check. All 16 return no anomaly. The nurses adjusted odds ratio in Table 3 (6.46, interval 5.97 to 7.39) lies 0.18 below its log-scale midpoint of 6.64, inside the kernel's tolerance of 0.19 (3% of the ratio), and is listed as near the threshold. Every printed ratio lies inside its own interval.
- Table 5: not recomputable, because it gives marginal percentages and p values with no counts or standard errors.

The verdict is FINDING_CONFIRMED. Every failing check carries a severity tier and a headline impact. Each is recorded as not affecting the headline associations, which the abstract states as adjusted risk ratios (ARR 2.21 to 2.90 for burnout and 1.73 to 2.10 for intent to leave). All 20 sealed checks are at the tier2 or tier3 level.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Every value below was recomputed from printed counts and denominators. No value was read from a figure image, because the article contains no figures. Printed values are the counts, the denominators (column N or a printed total) and the printed percentages. Derived values are the exact quotients and the sums.

For each failing percentage, the exact quotient and the range of integer denominators that would reproduce the printed value at its printed precision are:

- Other clinical staff, Asian/Pacific Islander, 328 at 5.5%: exact 5.72%; reproduces only on denominators from 5,910 to 6,018, and the column N is 5,730.
- Other clinical staff, White, 3,372 at 58.9%: exact 58.85%; reproduces on denominators from 5,721 to 5,729. The clinical-staff denominator of 5,728 in Table 2 falls inside this range, so that is the one printed alternative.
- Non-clinical staff, White, 6,885 at 62.0%: exact 61.95%; reproduces on denominators from 11,096 to 11,113. The non-clinical work-overload denominator of 11,103 falls inside this range.
- Non-clinical staff, non-binary/third gender, 105 at 0.3%: exact 0.94%. A printed 0.3% on 11,114 corresponds to a count from 28 to 38. Closing the non-clinical gender block to its column N requires 35 in place of 105.
- Nurses, 1 to 5 years, 2,257 at 20.5%: exact 20.44%; reproduces on denominators from 10,983 to 11,036. The nurses' N of 11,040 lies just outside.
- Other clinical staff, more than 20 years, 1,395 at 24.4%: exact 24.35%; reproduces on denominators from 5,706 to 5,728.
- Non-clinical staff, 11 to 15 years, 1,061 at 9.6%: exact 9.55%; reproduces on denominators from 10,995 to 11,109.
- Physicians, outpatient, 5,928 at 39.2%: exact 39.15%; reproduces on denominators from 15,104 to 15,141, and the column N is 15,142.
- Other clinical staff, occupational therapists, 232 at 4.1%: exact 4.05%; reproduces on denominators from 5,591 to 5,728.
- Other clinical staff, social workers, 1,080 at 18.9%: exact 18.85%; reproduces on denominators from 5,700 to 5,729.
- Non-clinical staff, food service, 183 at 1.7%: exact 1.65%; reproduces on denominators from 10,458 to 11,090.

For the text figures, the exact values are: 20,466 of 43,026 is 47.57% against the printed 47.77%, and reproduction needs a denominator from 42,839 to 42,847; 40,301 of 43,026 is 93.67% against the printed 93.6%, and reproduction needs a denominator from 43,034 to 43,079; 26 of 206 is 12.62% against the printed 12.5%, and reproduction needs a denominator of 208; 32,135 of 43,026 is 74.69% against the printed 66.2%, and reproduction needs a denominator from 48,506 to 48,578; 21,469 of 40,301 is 53.27% against the printed 49.9%, and reproduction needs a denominator from 42,981 to 43,067.

For the sums, the four burnout role counts (6,514, 5,672, 2,928 and 5,015) total 20,129, which is 1,340 below the printed 21,469. The four female counts total 28,213, which is 3,922 below the printed 32,135. The four burnout role denominators total 40,322, which is 21 above the printed 40,301.

For the ratio, the interval 5.97 to 7.39 has a log-scale midpoint of 6.64 and an arithmetic midpoint of 6.68. The printed ratio of 6.46 lies 0.18 below the log midpoint. Rounding the limits and the ratio by their half-units moves the log midpoint by about 0.01 at most, so the gap is not a rounding effect. The gap is 2.8% of the ratio, below the kernel's 3% relative tolerance, so it was not sealed. The paper does not state that its limits were computed on the log scale, which leaves the scale of the interval unstated; the item is recorded here as near the threshold.

## Falsification Checks & Alternative Explanations

Each failing check was tested against the benign alternatives that the article's printed structure allows.

The first alternative is a block's own subtotal. Table 1 prints a Missing row in each block, and these rows sit inside each column N, so the column N is the block total. The only block whose percentages reproduce on a smaller base is the nurses race block, which reproduces on its non-missing subtotal of 10,122. That explanation was accepted for those seven cells and was not applied to the cells sealed here, because on the subtotal the other clinical and non-clinical cells do not reproduce.

The second alternative is another printed denominator for the same population. The denominators of 5,728, 11,103 and 208 reproduce individual cells, but 5,728 and 11,103 come from Table 2 and describe a different set of respondents, and 208 is not printed and conflicts with the regional counts summing to 206. These were recorded and not treated as the stated basis.

The third alternative concerns the burnout sentence. Rerun on 43,026, the printed 21,469 and 49.9% reproduce (21,469 / 43,026 = 49.90%). The sentence, however, names 40,301 respondents as its base, and the role-level counts sum to 20,129, which gives 49.9% on 40,301 (exact value 49.947%). The paper therefore does not support the 43,026 base, and the check stays sealed.

The fourth alternative is a missing-data rule. The paper states that some respondents did not answer the burnout and intent-to-leave questions. It prints no count of unanswered items that would close any of the sealed gaps, so no missing-data rule was applied to remove any of them.

The fifth alternative is a different test or correction. The ratio intervals are reported as adjusted odds ratios from random-intercept logistic models with clustered standard errors. The paper does not state that its limits were computed on the log scale, so the log-scale midpoint check is used as the deterministic test and the asymmetry is recorded in the check's falsification fields.

Checks that were examined and not sealed: the Table 2 proportions reproduce at the printed precision; the burnout and intent-to-leave role percentages reproduce; the intent-to-leave denominators sum to 15,465; the ratio intervals other than the nurses' odds ratio lie within one printed unit of their log-scale midpoints. The Table 5 percentages and p values cannot be tested, because no counts are printed.

Two further statements are listed and not sealed. The intent-to-leave sentence reads "28.7%; n = 15,465". The four role counts sum to 4,442, and 4,442 of 15,465 is 28.7%, so 15,465 is the base and not the number of cases. The neighbouring sentences print the number of cases in that position, but an n in brackets can also name the base, so the reading is not fixed by the text. The Results also state that the 206 organizations had a mean of 144.9 physician respondents. That would give about 29,849 physicians, against 15,142 in the sample. The paper leaves resident physicians out of its physician category and does not say whether this mean includes them or which organizations it covers, so the two figures need not describe the same group.

## Limitations & Scope of Verdict

The verdict covers the printed tables, the Results and Discussion text, and the Methods text of the cached JATS XML. The supplementary DOCX was not retrieved, so the appendices with demographic comparisons and balance tables were not checked, and the survey instrument in Appendix 1 was not examined beyond the Methods text. The Table 5 percentages and p values cannot be recomputed, because the article prints no counts or standard errors for those comparisons. No individual-level data were available, so the checks rely on printed aggregates only.

The findings are arithmetic: a printed value does not reproduce from the printed counts and denominators at its printed precision. Each sealed failure has a headline impact recorded as not affecting the main associations, which the abstract states as adjusted risk ratios. Nothing in this bundle tests whether the underlying survey data, the weighting, or the model specification are correct, and no conclusion is drawn about the reasons for any printed value.

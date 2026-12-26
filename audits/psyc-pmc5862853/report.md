# Audit Report: Development of the Sexual Minority Adolescent Stress Inventory.

- Work ID: `psyc-pmc5862853`
- Track: `psych-behavior`
- DOI: `10.3389/fpsyg.2018.00319`
- PMCID: `PMC5862853`
- Journal: Frontiers in psychology

## Target Work & Canonical Source Anchors

- `pmc_pmc5862853` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=5862853&retmode=xml` (SHA-256: `31aad6d4d65ad3a0474883bc3d844f5feb60c2da78161f162bce4f4c1aa1970c`)

The paper describes the development of a 54-item lifetime and past-30-day measure of minority stress (plus an optional 10-item work subscale) for sexual minority adolescents aged 14 to 17. The analytic sample is N = 346 after exclusions from 1,495 survey attempts (635 ineligible, 41 incomplete, and 230 duplicate, 127 very fast and 116 inconsistent responses). A 15-person test-retest subsample completed the survey again two weeks later. The source used for this audit is the JATS XML of the article; the supplementary data sheets were not retrieved, so the item-level factor loadings and the per-subscale item counts of the final measure are not available here.

## Audited Claims & Verbatim Quotes

Five printed tables and the text sections that cite them were examined. The demographic counts in Table 2 are stated as "Male 151 (43.6) Female 195 (56.4)" and the other blocks follow the same pattern; the quote for each block is recorded in the proof. The Introduction states that "among 162 articles, nearly all reported suboptimal psychometric properties. For example, only 13 (9.4%) of articles tested scale dimensionality, only five (3.1%) clearly articulated how they assessed content validity, only three (1.9%) assessed criterion-related validity, and only four (2.5%) explicitly tested construct validity." The Results section states that "30 day subscale correlations (Table 5 , diagonal) ranged from 0.51 to 0.89." The scale development section states that "The remaining 12 subscales, comprised of 72 items, were subjected to an additional round of EFAs" and that "The SMASI at this stage consisted of 72 candidate items." Each IRT factor paragraph states its own item count, for example "This factor consisted of eight items" for social marginalization and "The final factor consisted of three items" for the concealment factor.

## Deterministic Forensic Verification

Eleven checks were sealed. Eight passed: contingency checks on the eight Table 2 blocks that reproduce. Three failed and are sealed as findings.

The Table 2 checks each treat one printed block as a one-way table with N = 346 as the denominator, taken from the sentence "A final sample of 346 participants was retained for subsequent analysis." Every printed percentage equals its count divided by 346, rounded to one decimal, and the counts in each block sum to 346. The blocks are gender (2 rows), age (4), race and ethnicity (8), sexual orientation (3), enrolled in school (2), primary language at home (3), primary language with friends (3) and referral source (5). The employment-status block is not sealed (see the Limitations section).

Finding chk-10 concerns the Introduction. The printed count of 13 with the percentage 9.4 and the denominator 162 gives 13/162 = 8.02%, which rounds to 8.0, not 9.4. No whole count out of 162 rounds to 9.4 (15/162 = 9.26 and 16/162 = 9.88). The percentage is consistent with a denominator of 138 (13/138 = 9.42%), but the sentence gives 162 and the paper prints no other base for it. The three other counts in the same sentence (printed as the words five, three and four, with 3.1%, 1.9% and 2.5%) reproduce by hand (5/162 = 3.09, 3/162 = 1.85, 4/162 = 2.47) but are not sealed, because the counts are printed as words and cannot be bound to numeric inputs.

Finding chk-12 concerns the test-retest text. The paper states that the 30-day subscale correlations on the diagonal of Table 5 "ranged from 0.51 to 0.89." The printed diagonal values are 0.667, 0.810, 0.718, 0.664, 0.894, 0.511, 0.572, 0.800, 0.384, 0.474, and a dash for work. The lowest printed values are 0.384 (negative expectancies) and 0.474 (homonegative communication), both below 0.51. The upper bound 0.89 matches 0.894. The lower bound differs from the printed minimum by 0.126, well beyond the combined half-unit rounding tolerance of 0.01.

Finding chk-13 concerns the item bookkeeping for the 12 subscales. The printed factor sizes, in the order the paper describes them, are 8, 11, 7, 4, 4, 3, 8, 5, 4, 6, 11 and 3, which sum to 74. The text states 72 items for the 12 subscales and 72 items entering IRT. The mismatch is 2 items. Excluding the work factor gives 63 non-work items against the 61 stated for the overall IRT analysis, which is also a mismatch of 2. The paper's own accounting after item removals (two in IRT, three for reliability, three for the concealment factor) gives a final main measure of 54 items, and Table 1 has 64 starred items, which equals 54 plus 10. The final count therefore reconciles with the text, and the discrepancy lies in the pre-IRT factor sizes.

Several other printed values were recomputed and agree with the text at printed precision: Cronbach's alpha of 0.983 for the overall scale (text 0.98), composite reliability 0.996 (text above 0.99), alpha 0.753 and composite reliability 0.907 for negative expectancies (text 0.75 and 0.91), alpha 0.963 and composite reliability 0.991 for social marginalization (text 0.96 and 0.99), and lifetime subscale test-retest correlations on the Table 4 diagonal from 0.892 to 0.987 (text 0.89 to 0.99). These are derived comparisons and were not sealed as separate checks.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For finding chk-10, the value that would have reproduced the printed percentage with 162 articles is a count of 15.2 (9.4% of 162), and no integer count satisfies it; the nearest counts print as 9.3% (15) and 9.9% (16). The printed count of 13 reproduces 9.4% only with a base of 138. The rounding interval for 9.4 at one decimal is 9.35 to 9.45, which corresponds to 15.15 to 15.30 articles out of 162. Under the benign alternative that the percentage refers to a subset of articles, the paper does not print that subset's size, so the check is not cleared.

For finding chk-12, the printed lower bound of 0.51 would be reproduced only if the two lowest diagonal entries (0.384 and 0.474) were excluded from the range. The paper does not state such an exclusion. Using the table's own values, the printed range would be 0.38 to 0.89.

For finding chk-13, the stated totals of 72 and 61 would be reproduced by removing two items from the factor sizes, which the paper does not describe. Under the alternative that the concealment factor is excluded before counting, the sum is 71, and the mismatch remains at one item. The discrepancy therefore does not close under any single benign exclusion that the paper states.

Rounding sensitivity in Table 2 is small. The percentage 1.4 for the five "unclear or invalid" referrals corresponds to 5/346 = 1.445, which is 0.005 below the rounding boundary. The percentage 32.9 for age 16 corresponds to 114/346 = 32.948, which is 0.002 below the boundary of 32.95. These values reproduce at the printed precision and are noted only as close to a rounding boundary.

## Falsification Checks & Alternative Explanations

For each passing contingency check, the methods statement that the final analytic sample was 346 participants was taken as the base, and the percentages were recomputed from that base alone. No alternative denominator other than the printed N was needed for the eight blocks that reproduce.

For the employment-status block of Table 2, the four printed counts (8, 48, 45 and 244) sum to 345 rather than 346. The percentages (2.3, 13.9, 13.0 and 70.5) reproduce on a base of 346 and do not reproduce on 345 (70.5% of 345 would be 70.7%). The paper does not print a missing-data count for this block, a total row, or a statement that the data are complete. A sum short of N is sealed only when the paper rules out the gap, and this one is not sealed. The one-person gap is listed as unsealed.

For the 30-day correlations in Table 5, the significance stars do not all match the unadjusted p-values at N = 15. The diagonal entry for social marginalization (0.667) has an unadjusted two-sided p of about 0.0066, which corresponds to two stars (p below 0.01), but the table prints one star. The same holds for identity management (0.664, p about 0.0069). The Methods state that p-values for significance testing were adjusted with the Benjamini-Hochberg procedure, but the size of the family of tests is not stated and the table footnote does not say which p-values the stars use. These two star levels are therefore not sealed.

The 30-day off-diagonal correlations in Table 5 have no printed sample size. The work row is consistent with about 102 respondents: r = 0.19 gives p of about 0.05 at that size, which matches the text's statement that this correlation is not significant. This sample size is derived, not printed, and was not used in any sealed check.

The overall test-retest correlations (r = 0.995 for lifetime and r = 0.750 for past 30 days, N = 15) give two-sided p values below 0.001 and about 0.001 respectively. These agree with the text's p < 0.001 and p < 0.01 statements. They are derived values and were not sealed.

## Limitations & Scope of Verdict

Checks were run on the following printed rows or blocks: nine Table 2 blocks (eight sealed, one not sealed), four Introduction counts (one sealed as a finding, three not sealed because they are printed as words), one Results range statement, and twelve subscale item sizes. Of the 11 sealed checks, 8 reproduced and 3 are sealed as findings; the verdict is FINDING_CONFIRMED. Every sealed finding is classed as tier 2 and does not affect the headline claims, because none of the three discrepancies feeds the reported reliability coefficients, the test-retest estimates in Tables 3 to 5, or the final 54-item plus 10-item structure.

Not sealed, and listed with the reason: the employment block of Table 2 (sums to 345 against N = 346 with no missing-data statement); the significance stars for the 30-day diagonal entries of social marginalization and identity management (adjusted p-values, family size not stated); the sample size behind the 30-day off-diagonal correlations (not printed); and any weighted-mean conservation of the overall lifetime and 30-day means (overall 31.53 and 10.39) against the subscale means, because the final number of items per subscale is not printed in the cached text. Item-level IRT parameters, factor loadings and the invariance tests in the supplementary data sheets were not retrieved, so the claims that depend on them are not tested here. The Mplus, SPSS and IRT outputs cannot be recomputed from the printed text.

The verdict is limited to the printed numbers in the cached article text and the five tables. Data were not available for any rerun, so the reliability coefficients and the invariance statistics are reported as printed. Neutral reading of each finding: the printed values in the paper are internally inconsistent at the points listed, and the paper's conclusions about reliability and dimensionality are not changed by these inconsistencies.

# Audit Report: Prevalence of diagnosed type 1 and type 2 diabetes among US adults in 2016 and 2017: population based study.

- Work ID: `nutr-pmc6122253`
- Track: `nutrition-epi`
- DOI: `10.1136/bmj.k1497`
- PMCID: `PMC6122253`
- Journal: BMJ (Clinical research ed.)

## Target Work & Canonical Source Anchors

- `pmc_pmc6122253` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6122253&retmode=xml` (SHA-256: `01532c703c2cbb59240a3d172f05304a458f61b54215f7baa84b12aa7655f781`)

The target is a cross-sectional analysis of the National Health Interview Survey (NHIS) for 2016 and 2017. The analytic sample is 58,186 adults aged 20 years or older, of whom 6,317 report a diagnosis of diabetes. Subtype analyses (Table 2 and Table 3) use 57,930 adults after 256 participants with diagnosed diabetes were excluded because they did not know their subtype (n=253) or refused to report it (n=3). The source audited here is the JATS XML of the article. The published PDF and the supplementary figure were not retrieved, so no layout check against the typeset page was possible. Table 3 was read cell by cell from the XML, and several of its header rows carry values, which is discussed below.

Scope of the run: three tables were parsed. Table 1 has four prevalence blocks and their count columns. Table 2 has weighted prevalences and weighted percentages of diagnosed diabetes by subtype. Table 3 has 28 printed odds ratios with 95% confidence intervals and p values. Weighted prevalences and percentages could not be recomputed from the printed counts, because the survey weights are not in the source.

## Audited Claims & Verbatim Quotes

The abstract and Results state that 6,317 of 58,186 adults had a diagnosis of diabetes. The Table 2 footnote states the subtype counts: "Number of type 1 and type 2 diabetes cases was 345 and 5798, respectively. Participants who did not know subtypes (n=253) or refused to report subtypes (n=3) were excluded." The body text states that "Among those with an ever diagnosis of diabetes, 96% reported the subtype and only 4% reported unknown subtypes (n=253) or refused to report subtypes (n=3)." The Results also state "Among the 58 186 included adults, 6317 had received a diagnosis of diabetes."

The headline estimates (weighted prevalence of type 1 diabetes 0.5%, type 2 diabetes 8.5%, and the shares of diagnosed diabetes 5.6% and 91.2%) match between the abstract, the Results text and Table 2 in every printed value that was compared. The 96% and 4% subtype shares agree with the printed 6,317 total and the 256 excluded participants (256 divided by 6,317 is 4.05%, derived). That agreement is the basis for treating the 256 as part of the 6,317.

## Deterministic Forensic Verification

Rows run and sealed. One check was sealed, and it fails. Beyond that check, 28 Table 3 rows were run and all passed, 6 Table 1 blocks were summed, and none of the passing rows was sealed. The check type is `supplement_conservation`, mode `denominator_conservation`, with the printed diagnosed total of 6,317 as the main-text denominator, the printed subgroup counts 345, 5,798, 253 and 3 as the parts, and zero declared exclusions. The printed parts sum to 6,399 (derived). The sum exceeds the total by 82 (derived). The parts form a partition of the diagnosed cases, and the unprinted "other" subtype category can only add to the sum, so the excess cannot be removed by it.

Table 1 count columns were added by block. The age, sex and body mass index blocks each sum exactly to 58,186 participants and 6,317 cases (derived). The race/ethnicity block sums to 58,072 participants (shortfall 114) and 6,306 cases (shortfall 11). The education block sums to 57,988 participants (shortfall 198) and 6,289 cases (shortfall 28). The family income block sums to 48,669 participants (shortfall 9,517) and 5,219 cases (shortfall 1,098). The paper prints no missing count for these blocks and does not state that the data are complete. Each block is therefore listed as unsealed, with its sum and total, under the rule for blocks a respondent may leave unanswered.

Table 3 odds ratios were checked on the log scale. For each row, the printed p value was compared with the Wald p computed from the printed odds ratio and the confidence interval (standard error taken as the log-width of the interval divided by 3.92), over every combination of the rounding bounds of the three printed numbers. All 14 printed p values in the type 1 block and all 14 in the type 2 block fall inside their rounding-bounded ranges. The p values printed as "<0.001" are below 0.001 in every row. The rows nearest the edge of their range are type 1 non-Hispanic black (printed 0.07, range 0.055 to 0.074) and type 1 body mass index 30 or more (printed 0.73, range 0.722 to 0.779). Neither fails. The log-scale midpoint of each interval was also compared with its odds ratio. At the printed values the gap is at most 0.014 log units (type 1, family income 2.0 to 3.9, derived), and zero lies inside the rounding-bounded range in all 28 rows.

Weighted prevalences in Table 1 and Table 2, and the weighted percentages in Table 2, were not sealed. The survey weights are not in the source, so no deterministic recomputation was possible. Each printed interval contains its estimate.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the arithmetic. The diagnosed total of 6,317 splits into 256 participants with unknown or refused subtype and 6,061 with a reported subtype (derived). The printed type 1 count (345) and type 2 count (5,798) together already total 6,143, which is 82 more than 6,061. Treating the printed 6,317 as correct, the largest type 2 count compatible with 345 type 1 cases and no other-type cases is 5,716 (6,061 minus 345, derived). Treating the printed type 2 count as correct, the largest type 1 count compatible with it is 263 (6,061 minus 5,798, derived). Neither value differs from the printed value by one digit, so the mismatch does not close under a single transposition or single-digit change.

The sensitivity test was rerun under each alternative denominator the paper does not rule out. With 6,061 as the denominator and zero declared exclusions, the two printed case counts give a gap of 82, and all four printed counts give a gap of 338. With 6,317 as the denominator and the 256 declared as excluded, the kernel's minimum unexplained gap is 82. In every run the minimum gap is 82 or more, so none of these alternatives clears the check.

## Falsification Checks & Alternative Explanations

Benign explanation one: the excluded participants are not diagnosed cases. The body text places the 256 among "those with an ever diagnosis of diabetes", and the printed 96% and 4% shares reproduce only if the 256 belong to the 6,317 (derived). The paper's own text therefore excludes this explanation.

Benign explanation two: an unprinted other-type category explains the gap. Other-type cases can only add to the printed sum, so this explanation makes the gap larger, not smaller.

Benign explanation three: the 6,317 total is wrong and the subtype counts are right. The printed subtype parts require a total of at least 6,399. Table 1, the abstract and the Results all print 6,317, so this would require a change to three printed locations. Neither source identifies a difference of that kind.

Benign explanation four: the subtype counts are weighted. Table 1's footnote defines its case counts as unweighted, and the 345 and 5,798 in the Table 2 footnote are on the scale of that unweighted sample, not of the weighted population. A weighted count would not be printed at this scale.

The Table 3 layout was reviewed for a row alignment explanation. In the XML, three header rows ("Sex", "Race/ethnicity" and "Family income") carry type 2 values (1.47, 1.76 and 0.53). The type 2 reference category for family income appears on the 1.0 to 1.9 row, not on the lowest income row. The type 2 values 0.77 (0.71 to 0.83, p<0.001) and 1.47 (1.28 to 1.69, p<0.001) each appear twice, once for a different variable. The type 2 value for age 65 or older is blank, while the text describes type 2 diabetes as more prevalent in older adults. These layout features cannot be resolved from the XML, so they are listed as unsealed. The check on each printed row above passed, so this observation concerns which label each value belongs to, not whether a value matches its own interval. A check against the typeset PDF would settle it.

## Limitations & Scope of Verdict

The verdict is limited to the count arithmetic in Table 2 and Table 1, which fails on the printed numbers. It does not assess whether the weighted prevalence estimates are correct, because the weights are not in the source. The subtype counts may contain a typographical error in either the total or one of the subtype figures; the audit does not identify which, and the printed values do not determine it.

Listed as unsealed, with reasons: (1) Table 1 race, education and income blocks, whose sums fall short of 58,186 with no printed missing count and no completeness statement; (2) Table 2 and Table 3 weighted percentages and odds ratios whose denominators depend on the survey weights, which are not in the source; (3) the Table 3 header-row and duplicated-value layout, which cannot be resolved from the XML without the typeset page; (4) the direction of several Table 3 type 2 odds ratios relative to the Results text, which depends on the same unresolved layout.

The published PDF, the supplementary flow figure and the NHIS public-use files were not retrieved, so none of these were checked. The verdict is FINDING_CONFIRMED, provisional on the count arithmetic, with headline impact recorded as does not affect the headline prevalences.

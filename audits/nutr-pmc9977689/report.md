# Audit Report: The prevalence, correlation, and co-occurrence of neuropathology in old age: harmonisation of 12 measures across six community-based autopsy studies of dementia.

- Work ID: `nutr-pmc9977689`
- Track: `nutrition-epi`
- DOI: `10.1016/s2666-7568(23)00019-3`
- PMCID: `PMC9977689`
- Journal: The lancet. Healthy longevity

## Target Work & Canonical Source Anchors

- `pmc_pmc9977689` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=9977689&retmode=xml` (SHA-256: `a08f8068b3fde63f0fd4190cc0f5773fcfe35d875a920f48750053cd20c27e39`)

The target is a 2023 harmonisation study of 4,354 decedents aged 80 years or older from six community-based autopsy cohorts: ACT (n=755), CC75C (n=241), CFAS (n=467), FHS (n=190), HAAS (n=713) and ROSMAP (n=1,988). These cohort sizes are printed in the sample characteristics table and sum to 4,354, which matches the Summary. The pooled co-occurrence analysis uses 2,695 donors from five cohorts, with HAAS excluded because it has no CERAD neuritic plaque or LATE-NC data. The verified source is the JATS XML named above. The supplementary appendix was not retrieved, and figure values were not read from the images. No retraction or published correction was flagged for this source.

## Audited Claims & Verbatim Quotes

The audited statements are the sex, APOE4 and dementia counts and percentages in the sample characteristics table; the pooled co-occurrence counts in the results; the 764-decedent block of severe neuritic plaques and high Braak stage; and the dementia counts for the five-or-more and one-or-none groups. Each was quoted from the source with the quote tool and bound to its printed cells.

Sample characteristics, sex and APOE4 rows (verbatim): "Sex Women 442 (59%) 170 (71%) 296 (63%) 112 (59%) 0 1375 (69%) Men 313 (41%) 71 (29%) 171 (37%) 78 (41%) 713 (100%) 613 (31%)"; "APOE4 carriers 205/733 (28%) 81/227 (36%) 71/244 (29%) 45/174 (26%) 142/700 (20%) 470/1892 (25%) Dementia 371/726 (51%) 127/230 (55%) 267/419 (64%) 90/188 (48%) 360/548 (66%) 827/1749 (47%)".

Results, pooled co-occurrence (verbatim): "2443 (91%) of 2695 donors included in co-occurence analyses had at least one of these neuropathologies, 1823 (68%) had at least two, 1106 (41%) had at least three, 492 (18%) had at least four, 122 (5%) had five or six, and 14 (1%) had all six".

Results, block of 764 (verbatim): "only 116 (15%) did not have any other neuropathologies; 648 (85%) had at least one additional neuropathology, 377 (49%) had at least two, and 115 (15%) had three or four additional neuropathologies", with "LATE-NC, with 407 (53%) individuals with severe neuritic plaques", and "Of 764 decedents with severe cortical neuritic plaques and high Braak stages".

Results, dementia (verbatim): "102 (93%) of 110 individuals with at least five neuropathologies had clinical dementia and 211 (26%) of 817 individuals with one or no neuropathologies had clinical dementia".

The Summary's Findings sentence gives "2443 [91%] of 2695 participants had more than one of six key neuropathologies", and the same sentence continues "and 1106 [41%] of 2695 had three or more". Its wording is examined in the falsification section below.

## Deterministic Forensic Verification

Five contingency checks were sealed. Each printed count, denominator and percentage was tested for exact agreement with its printed whole-number percentage, using rounding half-up at zero decimals. Where a row total was printed or implied by a partition, the row sum was tested as well.

- chk-1 (sex by cohort): six partitions of 2 categories. Twelve percentages and six row totals; all reproduce. Row sums: ACT 755, CC75C 241, CFAS 467, FHS 190, HAAS 713, ROSMAP 1,988.
- chk-2 (APOE4 carriers and dementia): twelve count/denominator/percentage triples, one per cohort and variable. All reproduce.
- chk-3 (pooled co-occurrence, 2,695 donors): six cumulative counts with percentages. All reproduce. Exact values: 2,443/2,695 = 90.65%, 1,823/2,695 = 67.64%, 1,106/2,695 = 41.04%, 492/2,695 = 18.26%, 122/2,695 = 4.53%, 14/2,695 = 0.52%.
- chk-4 (block of 764): 116 + 648 = 764, and five percentages with denominator 764 (exact: 15.18, 84.82, 49.35, 15.05, 53.27). All reproduce.
- chk-5 (dementia counts on their printed denominators): 102/110 = 92.73% (printed 93) and 211/817 = 25.83% (printed 26). Both reproduce on their own printed denominators.

Rows run: 44 (37 percentage cells and 7 row-total reconciliations). Rows passed: 44. Rows sealed: 44, in 5 checks. All counts and denominators are printed integers, so no rounding bounds are needed on the inputs. Printed values, derived values and figure values are kept separate: every count and denominator here is printed in the text or table, every percentage shown in the checks is printed, and the exact values above are derived by division from those integers. No value was read from a figure image.

Two rows sit close to a rounding boundary. ACT "Other" race, 34/755 = 4.503%, prints as 5 and passes under half-up rounding because the exact value is above 4.5. Pooled "five or six", 122/2,695 = 4.527%, prints as 5 and passes for the same reason.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Four findings were not sealed, and each is listed with what was computed.

1. ROSMAP race rows. The printed counts are White 1,897 (96%), Black 75 (4%) and Other 4 (<1%). They sum to 1,976, which is 12 below the printed cohort size of 1,988. The paper does not print a missing-race count and does not say the data are complete. On 1,988 the percentages are 95.42% (printed 96), 3.77% (printed 4) and 0.20% (printed under 1). On 1,976 they are 96.00%, 3.80% and 0.20%, which all reproduce. For the printed 96% to hold on 1,988, the White count would have to lie between 1,899 and 1,918; the printed count is 1,897. Because a block that a respondent may leave unanswered is tested against its own sum first, the race shortfall is reported here rather than sealed.

2. Findings wording. The Summary says 2,443 donors had "more than one" of six key neuropathologies. The Results paragraph gives 2,443 as having at least one and 1,823 as having at least two. Both counts are internally consistent with their percentages (2,443 is 90.65%, printed 91; 1,823 is 67.64%, printed 68). The discrepancy is the label on the 2,443 count. No kernel check tests a descriptive label, so the sentence is listed here and was not sealed.

3. Dementia denominators. The printed pooled counts imply 2,695 minus 1,823 = 872 donors with zero or one pathology, and 122 donors with five or six pathologies. The paper's dementia groups use 817 and 110. The differences, 55 and 12, are not stated in the text. Figure 3's note says that some decedents without a recorded dementia diagnosis were assigned missing dementia status, which could account for the difference, but the paper does not give those denominators. The percentages reproduce on the printed denominators, so the gap is in the denominators rather than in the percentages.

4. Exclusion percentages. The text gives ACT n=71 (9%), FHS n=42 (18%), CFAS n=95 (17%), HAAS n=61 (8%) and ROSMAP n=180 (8%). These percentages reproduce if the denominator is the cohort size plus the excluded count (826, 232, 562, 774, 2,168), which are derived and not printed. The exact values are 8.60, 18.10, 16.90, 7.88 and 8.30. Because the denominators are not printed, these rows were checked by hand and not sealed.

## Falsification Checks & Alternative Explanations

The methods quote sealed with each check is: "We examined characteristics of each contributing cohort using means and proportions."

Alternative denominators were tested for the rows that did not reproduce on the printed n. For the ROSMAP race block the only denominator that reproduces all three printed percentages is 1,976, the sum of the block. For the dementia rows the printed denominators reproduce all percentages, and the alternative of using the pooled counts (872 and 122) was tested and rejected because those values do not reproduce the printed 26% and 93%.

Rounding alternatives were considered. All sealed percentages are exact integers at zero decimals under half-up rounding, and no sealed row depends on half-even rounding. The two near-boundary rows listed above pass under either convention.

For the correlation coefficients (for example rho 0.31 with CI 0.20 to 0.42 for LATE-NC and Braak stage), no standard error, t statistic or test statistic is printed, so no regression or NHST check applies and the values were not tested. For the mean ages at death (for example 88.0 (2.8) for ACT) and the means across cohorts for percentages by age group (for example 70% (SD 8) with at least Braak stage III), the cohort-level counts by age group are not printed in the text, so the means cannot be reproduced. The cohort percentages in Figure 1 and the co-occurrence bars in Figure 3 were not read from the images and are not counted.

The inverse-probability sensitivity analysis described in the appendix was not retrieved, so it could not be checked.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN covers the 5 sealed contingency checks and nothing else. It rests on 44 rows that reproduce exactly from printed integers. It does not cover the unsealed items above, the correlation matrix, the age and mean values, the appendix, or any value shown only in a figure.

Two of the unsealed items are conflicts between the paper's own numbers: the ROSMAP race shortfall and the dementia denominators. Two are wording or reconciliation questions that the paper could resolve by stating its denominators: the "more than one" label and the exclusion percentages. None of the unsealed items changes the percentages that were sealed. The verdict is a statement about the arithmetic of the printed tables and text, not about the underlying cohorts or about whether the harmonised measures are valid.

# Audit Report: Marked Disparities in Pre-Pregnancy Obesity and Overweight Prevalence among US Women by Race/Ethnicity, Nativity/Immigrant Status, and Sociodemographic Characteristics, 2012-2014.

- Work ID: `nutr-pmc6387712`
- Track: `nutrition-epi`
- DOI: `10.1155/2019/2419263`
- PMCID: `PMC6387712`
- Journal: Journal of obesity

## Target Work & Canonical Source Anchors

- `pmc_pmc6387712` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6387712&retmode=xml` (SHA-256: `7b8b529999b28748cbd741eacfcbafee366baf17f69a623499e150719bc46687`)

The target work is a population-based analysis of US birth-certificate records for 2012 to 2014. The Methods report 11,873,098 births in the period, of which about 12.1 percent lacked pre-pregnancy BMI data, leaving an analysis sample of 10,431,092 live births. The paper reports the prevalence of pre-pregnancy obesity (BMI of 30 or higher) and of overweight or obesity (BMI of 25 or higher) for 17 racial/ethnic groups, by nativity, maternal age, parity, marital status, education, place and region of residence, and for 31 ethnic-immigrant groups. Tables 1 and 2 cover the racial/ethnic and sociodemographic partitions, and Table 1 prints birth counts for each row. Table 2 prints prevalences without counts. No supplementary file was used. The cached JATS XML is the only source for every value in this report.

## Audited Claims & Verbatim Quotes

The Results state the overall prevalence that this audit tests. The sentence reads, in part, "the overall prevalence of pre-pregnancy obesity and overweight/obesity among US mothers was 24.3% and 49.8%, respectively." The Methods give the denominator as "The sample for the analysis included 10,431,092 live births," and they print three counts: 2,529,920 births with pre-pregnancy obesity, 5,191,191 with overweight or obesity, and 459,283 with severe obesity. The Results also state a severe obesity prevalence of 4.4%.

Table 1 prints, for each row, the number of births, the observed obesity prevalence, and the prevalence ratio. Its marital status block reads "Unmarried 42,05,179 27.16," with the married row above it at 6,225,913 births and 22.29 percent. Table 2 prints the observed overweight or obesity prevalence for the same rows. The audited claims are therefore the printed overall values (24.3, 49.8), the printed denominator (10,431,092), and the group-level prevalences in Tables 1 and 2.

## Deterministic Forensic Verification

Three checks of type `table_ratio_and_subgroup`, mode `subgroup_weighted_mean_conservation`, returned REPRODUCED_CLEAN. Each check sums the group birth counts, compares that sum with the printed denominator, and computes the birth-weighted mean of the group prevalences. The weighted mean is then compared with a printed overall value at one decimal, using `mean_decimals = 1`. That setting gives a half-unit of 0.05, which is looser than the two-decimal group values and therefore a conservative test.

| Check | Partition and source | Groups | Summed births | Derived weighted mean | Printed overall | Result |
|---|---|---|---|---|---|---|
| 1 | Race/ethnicity, obesity (Table 1 counts and prevalences) | 17 | 10,431,092 | 24.2564 | 24.3 | REPRODUCED_CLEAN |
| 2 | Race/ethnicity, overweight or obesity (Table 2 prevalences, Table 1 births) | 17 | 10,431,092 | 49.7687 | 49.8 | REPRODUCED_CLEAN |
| 3 | Marital status, obesity (Table 1 counts and prevalences) | 2 | 10,431,092 | 24.2533 | 24.3 | REPRODUCED_CLEAN |

Printed values are the denominator, the overall percentages in the Results, the group birth counts, and the group prevalences. Derived values are the summed counts, the weighted means, the implied count and percentage figures below, and the rounding intervals. No value was read from a figure image.

Three further derived figures were computed from the printed counts. Dividing 2,529,920 by 10,431,092 gives 24.2536 percent, which rounds to the printed 24.3. Dividing 5,191,191 by 10,431,092 gives 49.7665 percent, which rounds to 49.8. Dividing 459,283 by 10,431,092 gives 4.4030 percent, which rounds to 4.4.

Rounding bounds were computed from the two-decimal group values, each of which carries a half-unit of 0.005. For check 1 the weighted mean can lie between 24.2514 and 24.2614, which overlaps the interval of 24.25 to 24.35 implied by the printed 24.3. For check 2 the range is 49.7637 to 49.7737, inside the interval of 49.75 to 49.85 implied by 49.8. For check 3 the range is 24.2483 to 24.2583, which overlaps the printed interval only between 24.25 and 24.2583. Check 3 is therefore consistent but sits close to its lower edge.

Table 2 prints no counts, so check 2 uses Table 1 birth counts as weights. This assumes the two tables describe the same births, which the shared denominator of 10,431,092 supports. Both the race and marital partitions sum to the printed denominator with no difference.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The counterfactual for a reconciliation check is the printed overall value that would have been flagged. Under the kernel tolerance of two half-units (2 x 0.05 = 0.10 at `mean_decimals = 1`), a printed total would be flagged only if it lay more than 0.10 from the derived weighted mean. For check 1 that means a printed value below 24.1564 or above 24.3564, and the printed 24.3 lies 0.0436 from the derived mean. For check 2 the flag thresholds are below 49.6687 or above 49.8687, and the printed 49.8 lies 0.0313 from the derived mean. For check 3 the thresholds are below 24.1533 or above 24.3533, and the printed 24.3 lies 0.0467 from the derived mean.

Nativity-split rows in Table 4 were used as a nested sensitivity test. For non-Hispanic white women, the US-born and immigrant rows sum to 5,716,459 births, which is 12,263 fewer than the Table 1 count, and their weighted mean is 22.313 against the printed 22.31. For non-Hispanic black women, the nativity rows sum to 1,512,826 births, 10,457 fewer than Table 1, with a weighted mean of 33.965 against the printed 33.94. Those missing births would need a prevalence of about 30.33 percent to reproduce 33.94, so the gap is consistent with unknown-nativity births being excluded. This nested test was not counted.

## Falsification Checks & Alternative Explanations

The required falsification field for REPRODUCED_CLEAN is `methods_quote`. Each check carries the Methods sentence "The sample for the analysis included 10,431,092 live births," which fixes the denominator.

Several printed values in Table 3 (the All-races row) do not reproduce from the Table 1 counts. These are recorded as discrepancies and are not counted as findings. For parity of 4 or more, the printed 11.9 does not match the Table 1 count of 507,957, which is 4.87 percent of the denominator or 4.89 percent of the 10,390,113 births with known parity. The printed 11.9 does match the births in the 3 and 4-or-more categories combined (1,244,833, or 11.93 percent). That pattern is consistent with a different parity definition, such as birth order rather than prior births, but the paper does not state one, so no finding is made.

For maternal education of 16 years or more, the printed 30.5 differs from the Table 1 count of 3,079,059. That count is 29.82 percent of the 10,326,186 births with known education and 29.52 percent of the full denominator, a gap of 0.68 points from the printed value. No alternative denominator tested reproduces 30.5. The paper does not state the Table 3 denominator, so this gap is recorded as unresolved and is not counted.

Two Table 3 entries fall within the rounding allowance and are not counted. Maternal education under 12 years is printed as 15.9 against a derived 15.82 percent, and maternal age under 20 is printed as 7.1 against a derived 7.05 percent.

In Table 1, the printed unadjusted odds-ratio interval for non-Hispanic black women is 1.79 to 1.79. A Wald interval from the printed unadjusted prevalences and birth counts gives an odds ratio of 1.789 with a 95 percent interval of 1.782 to 1.796, derived from a log standard error of 0.00198. The printed lower bound differs by one unit in the second decimal. The model and any weighting are not described, and interval-only comparisons are excluded from substantive checks, so this is recorded and not counted. The covariate blocks in Table 1 that lack printed counts for every row (parity, nativity, and education) sum to 10,390,113, 10,400,579, and 10,326,186 births, which are 40,979, 30,513, and 104,906 below the denominator. The paper does not give a per-covariate missing count in the text reviewed, so these shortfalls are noted only.

## Limitations & Scope of Verdict

The verdict covers three weighted-mean conservation checks computed from printed Table 1 and Table 2 values and the printed overall percentages. It does not test the regression models, the adjusted prevalences, the ethnic-immigrant or education-joint tables, or the severe obesity estimates beyond the printed total. Individual-level birth certificate data were not available, so no check reproduces any covariate-level prevalence from microdata. Table 2 has no counts, and its check relies on Table 1 weights. The Table 3 discrepancies and the Table 1 interval mismatch are listed as unresolved. They are not counted, and they do not change the REPRODUCED_CLEAN verdict on the three checks run.

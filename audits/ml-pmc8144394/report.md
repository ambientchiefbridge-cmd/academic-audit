# Audit Report: Identification of microbial markers across populations in early detection of colorectal cancer.

- Work ID: `ml-pmc8144394`
- Track: `ml-compbio`
- DOI: `10.1038/s41467-021-23265-y`
- PMCID: `PMC8144394`
- Journal: Nature communications

## Target Work & Canonical Source Anchors

- `pmc_pmc8144394` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8144394&retmode=xml` (SHA-256: `7fc9f3ca4880c4ebbc5324b45f20a45502ac677951e0bdec6576bbc9e4e506e5`)

The article reports 16S rRNA sequencing of stool samples from four cohorts, grouped as healthy controls, colorectal adenoma patients and colorectal cancer patients, and builds random-forest classifiers for those groups. The only table in the cached JATS XML is Table 1, which lists, for each study, the group sizes (footnote a: number of samples), mean age, mean BMI with standard deviations, the female and male percentages, and mean sequencing reads per study. The Results text gives the overall sample counts: 306 adenoma, 217 cancer and 252 control samples. Supplementary Data 4 and 5, the supplementary tables and the figure images were not retrieved for this audit, so only the printed Table 1 values and the Results text were tested.

## Audited Claims & Verbatim Quotes

Claims tested against Table 1 and the Results text:

1. Group totals: the Results text states 306 adenoma, 217 cancer and 252 control samples. The Table 1 total rows and the study rows agree on these counts.
2. Sequencing reads: the Results text states "The average count of sequencing reads in each sample is 85,637." Table 1 prints 85,637 for the total block.
3. Excluded sample: the Results text states that one sample in US1 was excluded for sequencing depth. The printed US1 group sizes (40 adenoma, 26 cancer) are taken as the post-exclusion counts.
4. Subgroup means and percentages: each Table 1 row was tested against its own n and against the total row of its block.

The Table 1 rows used as quotations are the study windows for CA, FR, US1 and US2 and the three total rows. Each check in proof.json carries the verbatim table window and the Results sentence it relies on.

## Deterministic Forensic Verification

Rows and checks run: Table 1 has 14 data rows: CA (3 rows), FR (3), US1 (2), US2 (3) and the three total rows (control, adenoma, cancer). Each row prints female percentage, mean age and mean BMI, and each study prints mean reads. The weighted-mean conservation kernel was run on the age, BMI and female-proportion columns for the control, adenoma and cancer blocks, and on mean reads across the four studies, which gives 10 conservation runs. The GRIM kernel was run on all 14 printed female percentages with n taken from the group N column, which gives 14 GRIM runs. Count sums were also checked by hand: 30 + 50 + 172 = 252, 30 + 38 + 40 + 198 = 306, 30 + 41 + 26 + 120 = 217, and 252 + 306 + 217 = 775 samples across the four studies.

Results of the 24 kernel runs:

- Conservation, passing (5): control age (56.00 printed, 56.00 implied), adenoma age (62.89 printed, 62.884 implied), cancer age (63.25 printed, 63.246 implied), control female proportion (61.90 printed; subgroup values at one-decimal precision give 61.9 percent), and mean reads across 775 samples (85,637 printed, 85,636.9 implied).
- Conservation, failing (5): control BMI (26.48 printed, 26.292 implied, gap 0.188); adenoma BMI (26.21 printed, 26.515 implied, gap 0.305, and pooled SD 4.80 printed against 4.603 to 4.614 feasible); cancer BMI (28.30 printed, 29.415 implied, gap 1.115); adenoma female percentage (38.89 printed, 40.51 implied); cancer female percentage (41.01 printed, 46.53 implied).
- GRIM, inconsistent at the printed two decimals (6): the female percentages 63.30 (n = 30), 28.90 (n = 38), 41.50 (n = 41), 42.30 (n = 26), 64.50 (n = 172) and 43.30 (n = 120). These are sealed as separate checks.
- GRIM, consistent at the printed two decimals (8): 60.00 (n = 30), 70.00 (n = 30), 52.00 (n = 50), 37.50 (n = 40), 40.40 (n = 198), 61.90 (n = 252), 38.89 (n = 306) and 41.01 (n = 217). These were run and are not sealed as checks.

Sealed in total: 16 checks, of which 11 are FINDING_CONFIRMED (5 conservation, 6 GRIM) and 5 are REPRODUCED_CLEAN (the passing conservation runs). The proof and the five conservation failures are at tier 2, table arithmetic. The six GRIM checks are at tier 3, minor rounding.

Subgroup values used as printed: age and BMI means and standard deviations to two decimals; female percentages as printed (two decimals), converted to proportions and entered at three decimals for the conservation runs, which is the one-decimal tolerance described below; reads as integers.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism diagram shows the three Table 1 blocks and the total each block should reproduce. The arrows mark the failing comparisons: the subgroup values and their n, the weighted total computed from them, and the printed total.

Adenoma and cancer female percentages. The subgroup female counts implied by the printed percentages are, at one-decimal precision, 18, 11, 15 and 80 for adenoma (sum 124 of 306, 40.52 percent) and 21, 17, 11 and 52 for cancer (sum 101 of 217, 46.54 percent). The printed totals, 38.89 and 41.01 percent, correspond to 119 of 306 and 89 of 217. No rounding bound on the subgroup percentages changes the count sums by the 5 and 12 females needed. These two checks are the most material arithmetic results in the table.

Adenoma BMI. The subgroup means 27.40, 27.40, 26.22 and 26.27 give 26.515 over n = 306. The printed total is 26.21. The first subgroup mean would need to be 24.29 for the other three values to reproduce 26.21. No single printed value was identified as the source of the gap. The pooled SD check also fails: the printed total SD of 4.80 lies outside the feasible range 4.603 to 4.614 for sample SD and 4.624 to 4.635 for population SD.

Control BMI and cancer BMI. The control total of 26.48 differs from the weighted value 26.292 by 0.188. The cancer total of 28.30 differs from the weighted value 29.415 by 1.115. The cancer total of 28.30 is below all four study means (the lowest is 28.63), so no weighting of those rows can give it. The adenoma total of 26.21 is likewise below the lowest adenoma study mean, 26.22. The control total of 26.48 lies inside the range of its study means, so different weights could give it. Neither gap is explained by an unweighted mean (26.03 and 29.68 respectively) or by a population-SD rerun.

GRIM on the female percentages. Each of the six values is consistent with its own group n when read at one decimal place: 19 of 30 (63.3), 11 of 38 (28.9), 17 of 41 (41.5), 11 of 26 (42.3), 111 of 172 (64.5) and 52 of 120 (43.3). At two decimals no integer count gives the printed value. Smaller n values that do fit at two decimals are 169 for the 64.50 cell (109 of 169 gives 64.50 percent) and 97 for the 43.30 cell (42 of 97 gives 43.30 percent). For the other four cells no n up to the printed group size fits at two decimals. All 11 study-level female percentages end in zero, which fits values rounded to one decimal and printed with an added zero; the total rows (38.89 and 41.01) carry a real second decimal. The GRIM results are therefore rounding-precision findings: the printed decimals are two, but the values reproduce at one. Their severity is tier 3.

Reads. The four study means (109,885 over 90 samples, 215,465 over 129, 48,337 over 66 and 52,028 over 490) give 85,636.9 over 775 samples, which matches the printed 85,637. This suggests that the printed study read means apply to every sample in the study, including controls, and that the 775 denominator is the one used.

## Falsification Checks & Alternative Explanations

Alternative denominators. The subgroup n values sum exactly to the printed totals for age, BMI and female percentage (252, 306 and 217). The Results text reports a single excluded US1 sample for sequencing depth; the printed US1 counts are taken as post-exclusion, and the sums close on those counts. Missing BMI or sex values in some studies would change the weights, and could explain the control BMI total. The paper states no missing values for these columns. Missing values within the printed study means could not explain the cancer BMI total, which is below every study mean.

Alternative averaging. Unweighted means of the subgroup values do not reproduce any failing total (control BMI 26.03, adenoma BMI 26.82, cancer BMI 29.68). Population SD in place of sample SD does not change any mean result, and the adenoma BMI SD result stays outside the feasible range under both conventions.

Alternative precision. The female percentages reproduce at one decimal place with the printed n values, which is the basis for the GRIM and sex-conservation results being recorded as rounding-level in the GRIM case and as table arithmetic in the conservation case. The conservation failures are robust to this choice: the adenoma and cancer female gaps are 1.6 and 5.5 percentage points, far beyond the one-decimal bound of 0.05 on each subgroup.

Identical values across studies. Two pairs of Table 1 rows print identical means and standard deviations for different studies: the CA and FR adenoma BMI rows (27.40 plus or minus 4.45) and the CA and FR cancer BMI rows (30.59 plus or minus 7.18). Identical values for two independent groups are unusual but are not, by themselves, a kernel failure, and they are not sealed as findings. They are recorded here because the CA and FR BMI values enter the failing adenoma and cancer BMI totals.

Items not recomputed. Classifier AUCs, accuracies, feature rankings and the correlation or clustering results depend on raw ASV tables that are not in the cached source; they were not tested. Figures were not read.

Passing checks. Age means and standard deviations for each block reproduce, as do the control female proportions and the mean reads across 775 samples. These passing checks are sealed as REPRODUCED_CLEAN with the methods quote from the Results text.

## Limitations & Scope of Verdict

The verdict covers only the printed numbers of Table 1 in the cached JATS XML and the sample counts in the Results text. No raw sequence data, metadata files or supplementary tables were retrieved, so the sampling frame of each study and any sample-level missingness could not be inspected. The female-percentage and BMI failures are arithmetic statements about the printed values and do not establish how the table was produced.

Table 1 is a descriptive table; the headline classifier results are not recomputed here, so the headline impact is recorded as unclear. The six GRIM results are recorded at the printed two-decimal precision and are rounding-level; they reproduce at one decimal with the printed n values. The five conservation failures are not rounding-level under any tested assumption.

Counts reported here: 24 kernel runs in total (10 conservation, 14 GRIM); 16 checks sealed (5 REPRODUCED_CLEAN, 11 FINDING_CONFIRMED). Duplicated values and the classifier results are listed as unsealed observations, not findings.

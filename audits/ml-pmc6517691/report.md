# Audit Report: Age- and Sex-Dependent Patterns of Gut Microbial Diversity in Human Adults.

- Work ID: `ml-pmc6517691`
- Track: `ml-compbio`
- DOI: `10.1128/msystems.00261-19`
- PMCID: `PMC6517691`
- Journal: mSystems

## Target Work & Canonical Source Anchors

- `pmc_pmc6517691` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6517691&retmode=xml` (SHA-256: `2bc09962bf081774fe295bd68c822c3e6593c85ab8a1a6aebf854171491b0f55`)

The target is a cross-sectional analysis of gut bacterial alpha diversity (sequence-variant richness and the Shannon index) in adults aged 20 to 69 years from four populations: American Gut Project participants in the United States and the United Kingdom, a Chinese cohort, and a Colombian cohort. Table 1 gives subgroup counts, mean (SD) age, SV richness, Shannon index, and the cardiometabolic scale for the Colombian cohort, split into young adults (20 to 45 years) and middle-aged adults (46 to 69 years) by sex. The Methods state that 457 U.S. antibiotic consumers (283 women and 174 men) were analysed separately. The source metadata gives receipt on 2019-04-24, acceptance on 2019-04-30, and publication on 2019-05-14, with a linked bioRxiv preprint (10.1101/544270). The desk cached the publisher-deposited PMC JATS XML. The data-deposit link (GitHub repository `jacodela/microbio_aDiv`) and the six supplementary files were not opened, and the random-forest models were not re-executed.

## Audited Claims & Verbatim Quotes

The audited values are the Table 1 counts, age means, and SV richness means, together with the sex totals stated in the Methods. Verbatim source strings were extracted with `desk.py quote`. The Table 1 header reads "Young adults (ages 20-45 yr)" and "Middle-aged adults (ages 46-69 yr)". The Methods define the bins with the sentence "We defined adults as individuals between 20 and 69 years of age and divided the age groups by the middle point of this range (i.e., 45 years)". The antibiotic subgroup row reads "No. of subjects 136 83 147 91 Age (yr) 33.0 (7.75) 58.07 (6.56) 34.71 (6.87) 58.35 (6.52)". The Methods state the subgroup size as "a set of 457 individuals (283 women and 174 men)". The Methods also state "SV richness and the Shannon index were calculated using QIIME 2", and that "Sequence counts were rarefied to 1,250 reads per sample".

## Deterministic Forensic Verification

Ten checks were sealed in `proof.json`. Five are GRIM checks on SV richness means that reproduce, and five are contingency checks that reproduce the sex totals stated in the Methods from the Table 1 subgroup counts. Two age-bin tests on the antibiotic subgroup were also run. They are described below but were not sealed or counted, for the reason given in the falsification section.

For the age-bin tests, the young-men antibiotic-subgroup mean of 58.07 years (n = 83) was tested against the young-adult bin of 20 to 45 years. No set of ages within that bin can average 58.07. The middle-aged women antibiotic-subgroup mean of 34.71 years (n = 147) was tested against the bin of 46 to 69 years, with the same result. The test does not rely on integer ages, because the bound alone excludes the printed mean.

The five clean GRIM checks test SV richness means for U.S. young women (113.80, n = 627), U.S. middle-aged women (120.40, n = 734), U.K. young men (122.60, n = 173), Chinese middle-aged women (99.41, n = 1,826), and Colombian middle-aged women (123.33, n = 83). SV richness is a count of sequence variants per sample, and the Methods describe its calculation, so integer sums are the appropriate test. Each mean has at least one integer sum that rounds to the printed value. In a preliminary pass, the same GRIM routine was run on all 20 SV-richness cells in Table 1, and every cell was feasible. Only the five listed cells are sealed. At two decimals, a GRIM test can fail only when n is below 100, so the checks at n = 627, 734, 173 and 1,826 have no power to detect an infeasible mean, and only the n = 83 check is informative. The contingency checks carry most of the weight of the verdict.

The five contingency checks test the stated totals in the Methods. The United Kingdom counts (195, 344, 173, 224) sum to 539 women and 397 men, which match the Methods. The U.S. counts give 1,361 women and 1,227 men, the Chinese counts give 2,772 women and 2,191 men, the Colombian counts give 226 women and 211 men, and the antibiotic counts give 283 women and 174 men. All five reproduce exactly. These are derived sums of printed counts, compared with printed totals.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the young-men subgroup, the printed 58.07 years is 13.07 years above the largest possible mean for ages 20 to 45, which is 45.00. Printed-rounding bounds (58.065 to 58.075) do not change this conclusion. For the middle-aged women subgroup, the printed 34.71 is 11.29 years below the smallest possible mean for ages 46 to 69, which is 46.00, and its bounds (34.705 to 34.715) do not change this conclusion. These are derived values.

The two printed values lie inside the bin of the other column of the same subgroup. A sensitivity test was run by exchanging them. The mean 34.71 with n = 83 passes the GRIM test within 20 to 45 at two decimals, and the mean 58.07 with n = 147 passes within 46 to 69. Both are feasible. The other two entries in the same subgroup, 33.0 for young women and 58.35 for middle-aged men, already lie inside their bins. The exchange result is therefore consistent with the two printed values having been transposed. It does not establish that they were, and it does not identify a cause. These values are recorded in this report only and are not sealed as checks. No figure images were used for any value in this report.

## Falsification Checks & Alternative Explanations

The two age-bin results were examined against the falsification fields that an arithmetic-impossibility verdict would require: items per score, the items quote, and an unweighted sample. The items quote is the Methods sentence "healthy participants with a self-reported age of between 20 and 69 years", together with the Table 1 bin headers. Each participant contributes one age value, so the items-per-score value is 1. The unweighted check relies on Table 1 footnote a, which states "Values are given as the mean (SD)", and on the absence of any weighting in the Methods.

Benign explanations were tested. A different age definition for the antibiotic subgroup would contradict the Methods, which state that the same analyses were applied. An age range wider than the header bin would contradict the header. A rounding explanation fails, because the bounds stay on the wrong side of the bin edge. A subgroup-specific exclusion is not described for the antibiotic subset. The remaining explanation is a transcription error in the published table, which is consistent with the exchange pattern above. Because the exchange pattern makes a transposition of two cells a plausible benign explanation, the two age-bin results were not counted as findings on review. They are reported for readers and the authors.

The clean checks are consistent with the Methods. The SV-richness means reproduce as feasible at two decimals, and the stated sex totals reproduce exactly.

Several discrepancies were seen and not counted. The U.S. middle-aged SV-richness standard deviations, 0.89 for women and 0.78 for men, are identical to the Shannon-index standard deviations printed in the same columns (0.89 and 0.78). They are far smaller than the other SV-richness standard deviations in Table 1, which range from 26.5 to 36.3. A GRIMMER test with mean 120.40, SD 0.89, and n = 734 is feasible for integer data, so this is a plausibility concern and not an arithmetic impossibility. It was not counted. The reported adjusted differences between sexes (for example Δmen − women = −9.84 for U.K. young adults) cannot be recomputed from Table 1 means, because they are adjusted for age and no individual-level data were available. The microbiota-age random-forest results and the reported P-adjust values were not recomputed.

## Limitations & Scope of Verdict

The verdict covers only the printed Table 1 values and the Methods sentences quoted above. The data-deposit repository and the six supplementary files were not opened, and no re-execution of the regression or random-forest analyses was performed. The adjusted coefficients, P-adjust values, Akaike information criterion comparisons, and the cross-model microbiota-age results are outside the scope of the deterministic checks. The two uncounted age-bin discrepancies concern a single subgroup of one table. They do not establish how the printed values arose, and the report describes printed values only. The clean verdict covers the ten sealed checks only and does not imply that Table 1 is free of errors; the age-bin and standard-deviation discrepancies above remain unresolved.

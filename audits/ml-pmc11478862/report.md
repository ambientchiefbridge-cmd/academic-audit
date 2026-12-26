# Audit Report: Unsupervised clustering of longitudinal clinical measurements in electronic health records.

- Work ID: `ml-pmc11478862`
- Track: `ml-compbio`
- DOI: `10.1371/journal.pdig.0000628`
- PMCID: `PMC11478862`
- Journal: PLOS digital health

## Target Work & Canonical Source Anchors

- `pmc_pmc11478862` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=11478862&retmode=xml` (SHA-256: `c83207f5ab0678d5ecd1b00b4ea079d5a4ef29519e9f235ed5e508d62f54990e`)

The article is a simulation study with a real-world application. Thirty unsupervised clustering algorithms were compared on 6,912 simulated clinical datasets built from routine BMI, systolic blood pressure and random glucose trajectories. The top-ranked algorithm, dynamic time warping with partitioning-around-medoids centroids, was then applied to a pediatric cohort of 43,426 children aged 2 to 18 seen at one health system between 2000 and 2020. Only the JATS XML text and Table 1 were checked. The supplementary tables (S1 to S5), the supplementary text and the figure image files were not retrieved, so the figures were not read and no value was taken from them.

## Audited Claims & Verbatim Quotes

Three claims in the article were tested against Table 1 and the Results text.

1. Table 1 race block. The six race counts (38, 533, 6,564, 32,081, 2,172 and 2,038) and their printed percentages are checked against the printed N of 43,426. Printed in Table 1: "N 43,426" and "Caucasian 73.9%" (32,081 (73.9)).
2. Table 1 gender and metabolic syndrome rows. Printed in Table 1: "Male (%) 24,195 (55.7)" and "Metabolic Syndrome (%) 1,474 (3.4)". The Results text repeats "predominantly male (55.7%) and Caucasian (73.9%)" and "Approximately 3.4% (N = 1,474)", and these repeats agree with Table 1.
3. Follow-up standard deviation. The Results text states: "Mean follow-up duration for the cohort was 8.47 years (SD = 3.60)". Table 1 prints "Follow-up time, years (mean (SD)) 8.47 (3.54)". Both sentences describe the same cohort and both give the mean 8.47.

## Deterministic Forensic Verification

Rows run: 3 sealed checks (2 contingency checks on Table 1, 1 claim_consistency matched check on the follow-up SD), plus 4 odds-ratio rows run through the log-ratio midpoint check. Rows sealed: 3 of 3 checks were sealed and each verified in the final pass.

- chk-1 (contingency, race block): REPRODUCED_CLEAN. Printed counts sum to 43,426 (derived: 38 + 533 + 6,564 + 32,081 + 2,172 + 2,038 = 43,426). Each printed percentage equals its count divided by 43,426 at one decimal (derived). Exact values: 0.0875 (printed 0.1), 1.2274 (1.2), 15.1154 (15.1), 73.8751 (73.9), 5.0016 (5.0), 4.6930 (4.7). The rounding interval implied by count plus or minus 0.5 contains each printed value.
- chk-2 (contingency, male and metabolic syndrome rows): REPRODUCED_CLEAN. 24,195 / 43,426 = 55.7155 (printed 55.7). 1,474 / 43,426 = 3.3943 (printed 3.4). Both rounding intervals contain the printed value, and both sit well inside the half-unit tolerance.
- chk-3 (claim_consistency, matched): CLAIM_CONSISTENCY_MISMATCH. The printed SD values are 3.60 (Results) and 3.54 (Table 1), a gap of 0.06 against a combined rounding tolerance of 0.01 at two decimals. Means agree (8.47 and 8.47).

Odds-ratio rows run through the log-ratio midpoint check (not sealed, all passed): C5 reference versus C3 with OR 4.87 (3.93 to 6.12); C1 with OR 2.44 (1.92 to 3.13); C2 with OR 2.60 (2.05 to 3.33); C4 with OR 1.35 (1.05 to 1.75). The largest deviation of an estimate from its log-scale CI midpoint is for C3, where the midpoint is 4.904 against 4.87 (0.7 percent, derived). This is below the kernel threshold of 3 percent, so the check passed. The result depends on the CI method, which the paper does not name, so it is not counted.

Sum check: the race block sums to the printed N. The gender row alone cannot be checked against a female count because the female count is not printed.

Rows not sealed (each with the reason): the supplementary descriptive tables (S3 to S5) were not retrieved; the cluster-level count of 5,479 female children (50 percent) in cluster C3 has no printed denominator in the main text; encounter percentages of 47.7 and 41.5 and the 2019 and 2020 percentages of 4.2 and 3.6 have no printed counts; the ARI and rank values in Figures 2 to 5 were not read from images.

![Mechanism diagram](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

The only failing row is the follow-up SD. If the Results sentence printed 3.54, the two values would agree with the printed precision. At two decimals each printed value carries a half-unit of 0.005, so the combined tolerance is 0.01 (derived). The observed gap of 0.06 is six times that tolerance. The mean does not change between the two sentences, so the mismatch affects only the spread value. The paper's headline results do not depend on this value.

The percentage checks have no sensitivity issue: under every denominator tested (the race-block sum and the printed N), each printed percentage reproduces at one decimal.

## Falsification Checks & Alternative Explanations

The follow-up SD check was rerun at the printed precision. The paper does not state a different subset, time window or SD formula for the Results value. Changing from a sample SD to a population SD changes an SD of 3.5 by about 0.00001 at n = 43,426, which cannot close a gap of 0.06. The value 3.60 is also printed in Table 1 as the SD of first age, but the paper does not state which value is intended, and no cause is asserted.

The race and sex checks were tested against an alternative: if the race categories were not exhaustive, the sum would fall below N. The printed counts sum exactly to N, so this alternative is excluded by the table itself.

The odds-ratio midpoint rows were tested for symmetry on the log scale. The paper says "logistic regression" without naming the CI method or the covariates. A profile-likelihood interval would be asymmetric on the log scale, so a midpoint mismatch would not establish an error. All four rows passed, so this alternative was not needed to explain any result.

Discrepancies seen but not sealed: the text states 30 clustering algorithms in the abstract, Results and Discussion, but the Methods state "29 clustering methods were applied to each simulated dataset." The kernel's integer tolerance is 1, so the pair passes; no rounding explains a difference of one algorithm, and the paper does not reconcile the two counts. In the Results, the magnitude cohorts are described as having a top five with mean ranks of 4.78 to 5.10, but the fourth and fifth algorithms are then given mean ranks of 6.13 and 6.32. Ranks cannot be recomputed from printed values, so this is recorded only.

## Limitations & Scope of Verdict

The verdict covers the article text, Table 1 and the statistics printed in the Results text. Simulation code is linked in the Methods but was not executed. The ARI and rank results depend on the simulated datasets and the Nemenyi tests, which were not re-run. The supplementary files were not downloaded, so cluster counts and the S3 to S5 comparisons are unverified. The Figure images were not read. The seal covers three checks; one of them is a mismatch between two printed values in the cohort description. The overall verdict is FINDING_CONFIRMED on that basis, with the headline impact recorded as does_not_affect_headline.

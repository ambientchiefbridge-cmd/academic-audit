# Audit Report: COVID-19 vaccine hesitancy: Race/ethnicity, trust, and fear.

- Work ID: `psyc-pmc8444681`
- Track: `psych-behavior`
- DOI: `10.1111/cts.13077`
- PMCID: `PMC8444681`
- Journal: Clinical and translational science (published 2021-07-02)

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS XML record for PMC8444681 (`pmc_pmc8444681`, `jats_xml`), retrieved from `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8444681&retmode=xml` with SHA-256 `46069be1e7df95f235cb772ebc172a5102ea6845a97d6f4700164a79af9a11cd`. The snapshot was taken on 2026-12-27.

The study is an online survey of Arkansas adults in July and August 2020, drawn from a research registry. Of 1,288 responses, 1,205 answered at least part of the survey. The analysis reports bivariate tests in Table 2 and a full information maximum likelihood logistic regression in Table 3 (Mplus 7.8). Table 1 gives the descriptive statistics. The COVID-19 vaccine hesitancy outcome has 1,066 valid responses, of which 233 are hesitant and 833 are not hesitant. The cached record lists no supplementary file.

## Audited Claims & Verbatim Quotes

The Discussion states "the majority of respondents (79%) are not hesitant to take a COVID-19 vaccine". Table 1 prints the hesitancy block as "Hesitant 233 21.86 Not hesitant 833 78.14". The Results paragraph also gives 78.14% for this share.

Table 3 prints the low-trust row as "Low trust 2.47 11.32 0.19 p < 0.001". The coefficient 2.47 with odds ratio 11.32 is the pair audited for consistency. The abstract states "One in five people (21,21.86%) reported hesitancy", in which the value 21.86% matches Table 1 and the stray "21," is typographic.

## Deterministic Forensic Verification

Twenty-one checks were sealed. Eight are contingency checks on the Table 1 blocks: sex, race/ethnicity, income, education, health literacy, fear of infection, general vaccine trust and vaccine hesitancy. Each block's counts sum to its printed n, and all 23 printed percentages reproduce at two decimals. Ten are regression p-value checks on Table 3 rows, one is the claim check on the Discussion figure, and two are bounded-distribution checks on Table 1 standard deviations.

The regression checks compare each printed p value with the two-sided normal-reference p implied by the printed coefficient and standard error, over the rounding bounds of all three values. The normal reference is justified by the large sample of 1,066 valid responses and the Wald-type FIML estimates. Ten of the twelve rows with a numeric p were sealed. The Other racial groups row passed the kernel, but its coefficient is printed with a hyphen character (U+2010) that the binding rules do not read as a minus sign, so it is not bound and not sealed. The Very little row also passed and was not sealed because of the per-table cap of ten passing rows. Three rows print only "p < 0.001" and cannot be tested.

The Discussion's 79% was tested against Table 1's 78.14% with the matched-claim kernel. The gap of 0.86 points exceeds the combined half-unit tolerance of 0.505, so the check fails.

Table 1 also prints a mean, SD and range for each coded variable. For a variable coded 0 or 1, the mean and n fix the SD. Health literacy is printed with n = 1082, mean 0.345, SD 0.47 and range 0 to 1; the counts give an SD of 0.476 (derived), which rounds to 0.48. General vaccine trust is printed with n = 1144, mean 0.720, SD 0.44 and range 0 to 1; the counts give 0.449 (derived), which rounds to 0.45. The bounded-distribution kernel finds no set of 0/1 answers that gives either printed SD, so both are sealed. The SDs for sex (0.43) and hesitancy (0.41) reproduce.

Three more Table 1 values differ by one unit in the last place when recomputed by hand from the category counts: the race/ethnicity SD (0.66 against printed 0.65), the fear SD (0.81 against 0.80) and the hesitancy mean (0.219 against 0.218). No kernel recomputes these from category counts, so they are not sealed. The printed health literacy mean of 0.345 equals the share answering "maybe/not sure" (34.47%), while the Methods code "completely sure" as 1, which would give 0.655. This is a coding-direction point and is not sealed. It does not affect the SD, which is the same in either direction.

Table 3 odds ratios were compared with exp(coefficient) over the rounding bounds. Twelve of the fifteen rows are consistent within rounding. Three are not: Low trust, where exp(2.47) = 11.82 against printed 11.32; Hispanic/Latinx, where exp(-0.34) = 0.71 against printed 0.70; and Age, where exp(-0.01) = 0.990 against printed 0.98. For Age the smallest value compatible with its rounding bounds is 0.9851, which lies just above the 0.985 boundary for printing 0.98. No kernel relates a coefficient to an odds ratio, so these three rows are unsealed.

Table 2 percentages cannot be recomputed because the group denominators are not printed. Each of the 21 printed percentages has exactly one integer denominator that is no larger than its Table 1 subgroup count and reproduces the printed value. The implied valid denominators sum to 1,065 for sex, 1,064 for race and education, 893 for income, 985 for health literacy, 972 for fear of infection, and 1,052 for trust. These are consistent with the printed 1,066 valid hesitancy responses, since subgroup denominators need not total the outcome n. The age t-test is recomputed as 3.17 from the group means quoted in the Results (49.02 and 45.36), the group counts 833 and 233, and the overall SD of 15.56, which matches the printed value. The test type and df are not stated, so it is not sealed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism diagram traces the path from the canonical source through the contingency, regression and claim kernels to the Discussion finding. For the Discussion figure, the tables imply 78.14% not hesitant, and 100 minus 21.86 is also 78.14, which rounds to 78. To give 79% with 833 not-hesitant respondents, the denominator would have to lie between 1,048 and 1,061. The paper states no such subset, and its Table 1 hesitancy block totals 1,066. The mechanism diagram is a summary of printed values and carries no reading from a figure.

## Falsification Checks & Alternative Explanations

The benign alternative tested is a different denominator, which would make 79% correct. A denominator between 1,048 and 1,061 is arithmetically possible, but the paper does not state one, and the Results paragraph gives 78.14% for the same quantity. Rounding of 78.14 cannot yield 79. The claim check was therefore kept as a finding, and the headline statement that most respondents are not hesitant is unchanged under either figure.

For the two standard deviations, the benign alternatives tested were the population form of the SD, which is the same at two decimals for samples this large, and the rounding range of the printed mean. Neither reaches the printed value. Truncating instead of rounding would give both printed values, which points to a rounding slip of 0.01. No result in the paper uses these SDs.

The Table 3 odds-ratio discrepancies were checked against rounding bounds. The Low trust and Hispanic/Latinx mismatches exceed the half-unit tolerance on the odds-ratio scale. The Age mismatch is 0.0001 beyond the boundary. Each is listed as unsealed.

Two further wording points were noted without being counted. The Results state that low-trust respondents had 11.32 greater odds compared with those reporting low trust, while Table 3 uses high trust as the reference group. The Results also cite a college-degree share of 61.75% for respondents aged 25 or older. Table 1 gives 60.40% for four-year degrees in the full sample, and no table covers the 25-or-older group, so the two figures are not compared.

## Limitations & Scope of Verdict

The verdict is limited to the printed numbers in Tables 1 to 3, the abstract and the Results and Discussion text. Individual-level data, the Mplus output and the sample size for Table 3 were not available, so the regression models were not refitted. The Table 2 denominators are not printed, so percentages were tested only for feasibility. The chi-square statistics in the bivariate text were not recomputed. The three sealed findings rest on one claim check and two standard-deviation checks. Three odds-ratio mismatches remain unsealed because no kernel tests them. The result concerns printed numbers only and makes no statement about the causes of any printed value.

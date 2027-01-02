# Audit Report: Social predictors of doctoral student mental health and well-being.

- Work ID: `psyc-pmc9462740`
- Track: `psych-behavior`
- DOI: `10.1371/journal.pone.0274273`
- PMCID: `PMC9462740`
- Journal: PloS one

## Target Work & Canonical Source Anchors

The source is the PMC JATS XML for PMC9462740 (SHA-256 `00e4fa6baeb946693a29f270c619c4aa1203e8ba35101760e37694802206dfbe`). The paper reports a latent profile analysis of 206 doctoral students in biological sciences, with two profiles (160 students in the higher well-being profile and 46 in the lower). Logistic regression models then predict profile membership from demographic, socialization, productivity and skill predictors. The analysis uses Mplus 8.4 with full information maximum likelihood and robust standard errors.

The source prints three tables. Table 1 gives fit indices for one to four classes. Table 2 gives odds ratios with 95% confidence intervals for Models 1 to 8. Table 3 gives odds ratios with 95% confidence intervals for Models 9 to 11. The profile-means figure was not used for any numeric comparison. The supplement and the data deposit linked in the paper were not retrieved.

## Audited Claims & Verbatim Quotes

The audit compared each odds ratio and interval in the Results text with the matching row of Table 2 or Table 3, and compared the entropy value in the text with Table 1. Four of these comparisons gave a mismatch that the kernel confirms, and two sets of subgroup counts do not fit the stated sample size. The Results text says entropy "was the highest for the two-class model at .95", while Table 1 prints 0.956 for the same row. The text says year 3 certainty of choice gives "OR = 2.56, 95% CI [1.18, 5.59]", while Table 2 prints 5.56 as the upper limit for the same odds ratio. The text says year 4 academic development gives "OR = 3.13, 95% CI [1.20, 8.20]", while Table 2 prints 8.33 as the upper limit. The text gives gender, "in reference of men vs other genders", as "OR = 1.05, 95% CI [0.53, 2.07]", while the Table 2 row for men prints 1.00 (0.51, 1.96).

The Participants paragraph states "a total of N = 206 doctoral students were included in the present study". It then says "the sample included 31 women and 19 men from Black, Latino/a, and Native groups, and 139 women and 84 men from white and Asian groups", which sums to 273. The counts by generation status (44, 30, 126 and 73) also sum to 273.

Other text-cited estimates agree with the tables within the kernel tolerance. These are the year 4 sense of belonging odds ratio (1.32, 1.01 to 1.69), the year 2 satisfaction with advisor odds ratio (4.35, 1.18 to 16.67), the number-of-publications odds ratio (0.61, 0.40 to 0.91), and the research self-efficacy odds ratio (0.23, 0.14 to 0.39). The international-student odds ratio is 1.01 in the text and 1.00 in Table 2, with the same interval; the gap equals the sum of the two half-units and passes.

Two other Model 1 comparisons are explained and are not sealed. The text gives first-generation status as 0.87 (0.45, 1.65) and racially minoritized status as 1.58 (0.68, 3.68). Table 2 gives 1.15 (0.60, 2.21) and 0.63 (0.27, 1.46). These are reciprocals within rounding (1/0.87 = 1.15; 1/1.58 = 0.63), and the paper states that "results were all divided by 1 and interpreted accordingly", so the two places print opposite directions of one contrast.

## Deterministic Forensic Verification

Six checks are sealed, each as a CLAIM_CONSISTENCY_MISMATCH. Four are text-versus-table pairs: entropy, the gender odds ratio with its interval, the year 3 certainty of choice upper limit, and the year 4 academic development upper limit. Each of these uses the kernel's matched mode, with both sides quoted as full sentences or full table rows. The kernel tolerance for each pair is the sum of the two half-units, 0.0055 for the entropy pair and 0.01 for the odds-ratio and CI pairs. The observed gaps are 0.006 for entropy, 0.05, 0.02 and 0.11 for the gender odds ratio and its two limits, and 0.03 and 0.13 for the other two upper limits.

All 28 odds-ratio rows in Tables 2 and 3 were run through the log-ratio CI midpoint kernel, with 25 rows in Table 2 and 3 in Table 3. None was flagged. Each printed odds ratio lies inside its printed interval. Every printed asterisk agrees with whether the interval excludes 1.0. Rows were not sealed as passing checks, because the bundle seals only the mismatches.

Table 1 BIC values were recomputed from the printed loglikelihood, parameter count and N = 206. Recomputed values were 4894.884, 4320.051, 4149.269 and 4062.686, against printed values of 4894.885, 4320.051, 4149.268 and 4062.686. Every difference is within 0.001, which is inside the rounding tolerance. No kernel mode covers BIC, so this check is reported but not sealed.

The other two checks use the kernel's flow mode, which compares a sum of disjoint, exhaustive counts with a stated total. The race by gender counts are 31 + 19 + 139 + 84 = 273, and the generation by gender counts are 44 + 30 + 126 + 73 = 273, both against N = 206. Methods code race/ethnicity and generation status as two-level variables, and the paragraph prints complementary percentages for them (83% and 17%; 73% and 27%), so the cells do not overlap. The printed generation percentages reproduce on 273 (74/273 = 27.1%, 199/273 = 72.9%). The men in either set number 103, which is 37.7% of 273, against the printed 40%.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the entropy pair, the text value .95 is the two-decimal print that would follow from truncating 0.956. Under half-up rounding, 0.956 prints as .96. A table value of 0.955 or lower would reproduce the text under half-up rounding. For the year 3 certainty pair, the text upper limit 5.59 is inside the rounding range implied by the printed OR and lower limit, and so is the table value 5.56, so the kernel does not identify which value is correct. For the year 4 academic development pair, the text upper limit 8.20 is consistent with the printed OR 3.13 and lower limit 1.20 under log-scale symmetry. The table's 8.33 gives a log midpoint of about 3.16, about 1% above the printed OR; the kernel's asymmetry test has a 3% tolerance and did not flag it.

For the gender pair, both intervals contain 1.0, so the paper's conclusion of no gender difference holds with either set of values. For the subgroup counts, the excess over N = 206 is 67 students. The two profile sizes (160 + 46 = 206) and the Table 1 BIC values both agree with N = 206, so the modelled sample is internally consistent and the subgroup counts are what does not fit.

In the two CI pairs the printed odds ratio is the same on both sides, and both the text and the table interval exclude 1.0, so the direction and significance of the reported predictors are the same on either value. The entropy pair has no interval.

## Falsification Checks & Alternative Explanations

The entropy mismatch could be a truncation convention rather than a typo. The kernel does not accept truncation as a rounding tolerance, so it is sealed, and the alternative is recorded in the check. The year 3 and year 4 CI mismatches could arise if the text and the table report intervals from different runs or a different CI method. The paper names Mplus and robust standard errors and does not name a profile or bootstrap interval, so the log-scale symmetric method is the one the kernel applies. No other table, footnote or caption in the source gives the text's upper limits.

The gender mismatch could be a reversed contrast, as in the two explained rows. The reciprocal of the text values is 0.95 (0.48, 1.89), which also differs from the table's 1.00 (0.51, 1.96), so the pair fails in both directions.

The subgroup counts could describe a larger sample from before non-responders were excluded (336 students were recruited). The paper does not say this, and it introduces the counts with "the sample included" directly after stating N = 206. Participants outside the two gender groups (less than 1%) would only add to the sum.

Nine rows have a hand-computed log midpoint more than 1% from the printed odds ratio: year 4 academic development (+1.01%, the 8.33 upper limit), year 4 sense of belonging (-1.02%), year 2 advisor selection (-1.63%), year 3 advisor selection (-2.33%), year 4 advisor selection (-1.14%), year 2 satisfaction with advisor (+1.96%), year 3 advisor function (+3.31%), year 2 time to degree (-1.20%) and year 4 time to degree (-1.13%). The year 3 advisor-function row is the largest gap, but its asymmetry z is 0.04, below the kernel's 0.35 threshold, and the kernel did not flag any of these rows. Because the gaps sit below the kernel's threshold, none is treated as a finding and none is sealed.

The leads script raised eleven open leads, and each is addressed here. Ten are Table 2 rows in which the script read the printed upper limit as the lower limit, so it reported the odds ratio as outside its interval. Each odds ratio lies between its printed limits, and the kernel passed each row in the log-ratio midpoint run: year 3 sense of belonging 1.15 (0.91, 1.47); year 2 advisor selection 1.69 (0.47, 5.88); year 3 advisor selection 1.33 (0.27, 6.25); year 4 advisor selection 1.72 (0.52, 5.56); year 3 satisfaction with advisor 1.15 (0.29, 4.55); year 4 satisfaction with advisor 2.08 (0.65, 6.67); year 2 advisor function 1.37 (0.49, 3.85); year 3 advisor function 3.33 (0.71, 16.67); year 3 time to degree 0.99 (0.32, 3.03); year 4 time to degree 2.38 (0.72, 7.69). The eleventh lead is the typographical sentence "OR = 0. 61, 95% CI 0.40, 0.91" in the Results on number of publications. The space inside "0. 61" and the missing bracket are typesetting faults only; the printed values match the Table 3 row (0.61, 0.40 to 0.91), which the kernel passed. These leads are not findings and are not sealed.

The text also says the authors ran nine logistic regression models, while Tables 2 and 3 print eleven. The paper prints only model labels and no numeral for the total, so there is no printed total for a kernel check to bind, and the statement is reported here only.

## Limitations & Scope of Verdict

The verdict covers the numbers printed in the PMC JATS XML and the three tables. The figure was not used for numeric checks. The supplement and the data deposit were not retrieved. The verdict does not evaluate the paper's causal language, its choice of predictors, or the latent profile solution, which the paper reports with a classification-quality index and a likelihood-ratio test whose adjusted p value cannot be recomputed from the printed values. The verdict also does not cover any other version of the article.

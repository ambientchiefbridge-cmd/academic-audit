# Audit Report: The Relationship Between Personality Traits and Entrepreneurial Intention Among College Students: The Mediating Role of Creativity

- Work ID: `educ-pmc8892497`
- Track: `education-policy`
- DOI: `10.3389/fpsyg.2022.822206`
- PMCID: `PMC8892497`
- Journal: Frontiers in psychology

## Target Work & Canonical Source Anchors

- `pmc_pmc8892497` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8892497&retmode=xml` (SHA-256: `a3acf71de93b81305a32e97feaf0e76f9e89ff4baf6f36584b6fad31ed641e6e`)

The study is a cross-sectional questionnaire survey of 674 valid responses from college students at two universities in Yunnan Province, China, collected in October 2020 from 700 distributed questionnaires (response rate 96.3 percent, derived from 674/700). The paper tests whether creativity mediates the effects of the Big Five traits on entrepreneurial intention, using hierarchical regression (Table 2) and Pearson correlations (Table 1). Every number used below is either printed in the paper, derived by arithmetic from printed numbers (marked as derived), or read from the paper's own table layout. No figure image was used for any value. Figure 1 is a conceptual framework and carries no numbers.

## Audited Claims & Verbatim Quotes

Verified quotes used by the checks are stored in `proof.json`. The principal claims were:

1. The sample of 674 valid questionnaires, with its gender, major and grade splits (Methods, sample paragraph).
2. The 21 lower-triangle correlations in Table 1, each printed with three stars and N = 674.
3. The Openness row of Table 1, mean 5.001 and SD 4.985, on a scale described as "Likert's six-point scale was used for scoring" (Methods).
4. The Results statement that extraversion has a positive effect on creativity, "beta = 0.141, p < 0.001", against Table 2 Model 2, where the same coefficient carries two stars. The Table 2 footnote defines two stars as p < 0.01.

## Deterministic Forensic Verification

Run counts: 26 checks were run and sealed. Of these, 2 are findings (`sprite_milp` on the Openness SD; `claim_consistency` matched on the extraversion coefficient's significance level), 3 are contingency checks on the printed sample partitions (all reproduced), and 21 are `nhst` checks on the 21 printed correlations (all reproduced). Each Table 1 correlation was tested with df = N - 2 = 672 and a two-tailed p, with the printed N and constant 2 bound from quoted passages. Every correlation passes because each printed star level agrees with the recomputed p; all 21 have |r| >= 0.595, so each has a t value of at least 19.

Sprite feasibility, Openness row (`BOUNDED_DISTRIBUTION_INFEASIBLE`): the Bhatia-Davis ceiling on the SD for any distribution on [1, 6] with mean 5.001 and n = 674 is 2.001 (sample SD, derived). The printed SD of 4.985 is 2.49 times that ceiling. The result does not depend on items per score, because the continuous ceiling is the binding constraint. The ceiling is 2.83 on a 1 to 7 scale and 2.24 on 0 to 6, so the printed SD is infeasible on every range tried. Using the population SD instead of the sample SD gives a ceiling of 1.9996.

Matched claim (`CLAIM_CONSISTENCY_MISMATCH`): Results and Table 2 Model 2 share endpoint (creativity), arm (extraversion, standardized beta), population (N = 674), adjustment (gender, major, grade), scale and unit. The value 0.141 agrees. The printed significance levels do not: the text says p < 0.001 (three stars under the footnote) and the table prints two stars (p < 0.01). The standard error is not printed, so the p value cannot be recomputed from the coefficient.

Partitions (`CONTINGENCY_MARGIN` checks, all reproduced): gender 357 (52.97 percent, printed 53) and 317 (47.03, printed 47); major 324 (48.07, printed 48.1) and 350 (51.93, printed 51.9); grade 95 (14.09, printed 14.1), 145 (21.51, printed 21.5), 168 (24.93, printed 24.9) and 266 (39.47, printed 39.5). Each set sums to 674.

Other rows read but not sealed. Table 1 means and SDs of Neuroticism, Conscientiousness, Agreeableness, Extraversion, Creativity and Entrepreneurial intention were run through the sprite kernel with items per score set to 1. The rows for Neuroticism (mean 2.081, SD 1.089), Creativity (mean 4.287, SD 0.643) and Extraversion (mean 4.985, SD 0.988) fail only at items per score = 1, which implies integer item sums. The paper does not state how many items form each dimension mean, so these results depend on an unstated quantity and are reported here without a seal. Conscientiousness (5.089, 0.869), Agreeableness (5.046, 0.865) and Entrepreneurial intention (4.945, 0.996) are feasible at items per score = 1.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the Openness row, any value that passes the Bhatia-Davis check must be at or below 2.00 (derived). The printed 4.985 is 2.49 times that ceiling. The paper does not state which SD was intended, so no corrected value is proposed. The same number, 4.985, is printed in the next row as the Extraversion mean.

For the extraversion coefficient, the only printed datum that differs is the star level. Under the Table 2 footnote, p < 0.001 maps to three stars and p < 0.01 maps to two. The text and the table therefore disagree on whether the coefficient is significant at the 0.001 level. Both sources agree that it is significant at the 0.05 level, so the direction of the reported effect is unchanged.

Table 2 model fit was reconstructed from R-squared and N (derived). With N = 674 and k predictors, F = (R2/k)/((1 - R2)/(N - k - 1)). Model 1 (k = 10) gives F between 214.04 and 215.23 over the R-squared rounding interval, which contains the printed 214.137. Model 2 (k = 10) gives F between 178.80 and 179.71, containing 178.853. Model 3 (k = 11) gives F between 212.75 and 214.00 over its interval, which contains the printed 213.425. Adjusted R-squared is consistent in all three models. These checks have no printed t or confidence interval, so no check was sealed for them.

The sample-size paragraph states z = 1.65, p = 0.5, e^2 = 0.0025 and N = 62,000, and reports "approximately 382". Those inputs give n of 271.1 (derived). The printed 382 is reproduced by z = 1.96 (381.8, derived). The stated z does not match the reported result. No kernel tests a sample-size formula, so this is listed as unsealed.

## Falsification Checks & Alternative Explanations

For the Openness SD, the alternatives were run: population versus sample SD (ceiling 1.9996 and 2.0011), scale 0 to 6 (ceiling 2.237), scale 1 to 7 (ceiling 2.830), and the variance read in place of the SD (square root of 4.985 is 2.233, still above the 1 to 6 ceiling). All return `BOUNDED_DISTRIBUTION_INFEASIBLE`. A copying error from the adjacent Extraversion mean (4.985) is one possible explanation, but the paper does not state an intended value, so the finding is reported as printed.

For the extraversion coefficient, the benign alternatives were a different model, a different population and a different coefficient label. The Results paragraph names Model 2 explicitly, and Table 2 has one extraversion coefficient per model with the same value (0.141). No alternative explains two different star levels for the same printed value. The footnote's definition of the stars was used as printed.

The independent sample-size check and the Sobel Z are not sealed. The Sobel test requires unstandardized coefficients and standard errors for both paths, which the paper does not print. The Sobel Z of 23.317 with p < 0.001 is therefore reported as printed and not tested.

Table 2 p values for individual coefficients were not tested. Only a coefficient, not a standard error, is printed, so `regression_consistency` cannot test a p value.

## Limitations & Scope of Verdict

This audit covers the printed content of the JATS full text for PMC8892497 and the tables in it. Supplementary material was not retrieved, so no raw data, codebook or scale items were checked. The Table 1 Openness SD finding is a feasibility result on the printed scale range; it does not establish the true SD. The extraversion finding is a disagreement between two printed statements, not a claim about which statement is correct.

Checks that depend on the number of items per dimension (the GRIM-type rows in Table 1) were not sealed because the paper does not state that number. Table 1 mean and SD pairs for the remaining rows were not sealed for the same reason. The sample size formula, the Sobel statistic and the Table 2 p values are unsealed for the reasons given above.

The overall verdict is FINDING_CONFIRMED on two checks. Both are rated tier 2 table arithmetic and do not affect the headline claim. The number of checks in this report (26) is taken from the verifier's list.

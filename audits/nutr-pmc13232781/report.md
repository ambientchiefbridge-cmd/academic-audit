# Audit Report: Social Determinants of Health Among Chinese Americans at Risk for Diabetes in a Mobile Diabetes Prevention Trial: Cross-Sectional Baseline Analysis.

- Work ID: `nutr-pmc13232781`
- Track: `nutrition-epi`
- DOI: `10.2196/95295`
- PMCID: `PMC13232781`
- Journal: JMIR diabetes

## Target Work & Canonical Source Anchors

- `pmc_pmc13232781` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13232781&retmode=xml` (SHA-256: `dffa475a513b70b14f183cb94317baeb2d534a6c55ef95f63c60f4d1c26bda36`)
- `ctgov_nct05492916` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT05492916` (SHA-256: `96113bedd90e87fb0a86f6fc80f573d423cd7069f11e0535a9ae07af170f60f1`)

The paper is a cross-sectional analysis of baseline survey data from the INCLUDE trial, a randomized trial of a culturally tailored mobile diabetes prevention program for Chinese Americans at risk for diabetes. The JATS metadata gives a received date of 2026-03-13, an accepted date of 2026-05-10, and a published date of 2026-06-03. The text states that 150 participants were enrolled in New York City between April 2023 and June 2024, and that 149 respondents completed the 14-item social determinants of health (SDOH) measure. The article has four tables and no figures. Tables 1 to 3 report descriptive counts, and Table 4 reports proportional-odds regression estimates. The paper refers to a supplement (Multimedia Appendix 1, Tables S1 to S5). The precheck counted one supplement file. Its contents were not examined, and no value in this report was read off a figure.

## Audited Claims & Verbatim Quotes

The Methods state the inference rule: "Wald tests were used to assess statistical significance" and the confidence intervals were "calculated as exp(β̂±1.96×SE)" (quoted by the extraction tool, which inserts spaces around inline tags).

The Results report the univariable association for sex: "female sex (vs male; OR 3.77, 95% CI 1.77-8.20; P =.001)".

The Table 4 rows used in the checks, as extracted, include "Female (reference: male) 3.77 b (1.77-8.20) .001 3.83 b (1.65-9.16) .002" and "Unemployed 2.62 c (1.08-6.58) .04".

The Table 1 English proficiency block reads "Very well 18 (12.0) Well 50 (33.3) Not well 68 (45.3) Not at all 14 (9.3)", and the education block reads "Less than high school 41 (27.3) High school graduate 40 (26.7) More than high school 69 (46.0)".

The Table 2 row reads "Participants reporting any SDOH-related barriers, n (%) 122 (81.9)" under the caption "(N=149)".

The Table 3 header reads "Score 0 (n=27) Score 1 (n=39) Score 2 (n=23) Score 3 (n=27) Score 4-14 (n=33)".

All printed values in this section are printed. The denominators 150 and 149 are printed in the captions and the text.

## Deterministic Forensic Verification

Seven checks were run and all reproduced. Four are denominator-conservation checks on counts. Three recompute a two-sided Wald p value from the printed odds ratio and 95% CI (computed as ln(OR) divided by a standard error of (ln U minus ln L) divided by 2 times 1.96, consistent with the Methods).

Denominator checks (computed sums):
- Table 3 score groups (27, 39, 23, 27, 33) sum to 149, the completer denominator in Table 2.
- Table 2 score 0 group (27) plus participants with any barrier (122) sum to 149. A score of 0 is the absence of any barrier, so the two counts partition the sample.
- Table 1 education (41, 40, 69) sums to 150.
- Table 1 English proficiency (18, 50, 68, 14) sums to 150.

Wald p checks (computed from printed values):
- Female, univariable: OR 3.77, CI 1.77 to 8.20 gives z = 3.3931 and p = 0.000691 (printed .001).
- Female, multivariable: OR 3.83, CI 1.65 to 9.16 gives z = 3.0711 and p = 0.002133 (printed .002).
- Unemployed, univariable: OR 2.62, CI 1.08 to 6.58 gives z = 2.0894 and p = 0.036675 (printed .04).

Every printed count-percent cell in Tables 1 to 3 (129 cells) reproduces at one decimal using the printed denominators (150 for Table 1, 149 for Table 2, and the group size for Table 3). Each categorical block in Table 3 sums to the group sizes 27, 39, 23, 27, and 33 for all six variables (computed).

Reconciliation between Table 1 (N=150) and Table 3 (N=149), computed as Table 1 minus Table 3 totals: female 124 minus 123, not well 68 minus 67, more than high school 69 minus 68, married or cohabitating 116 minus 115, employed 102 minus 101, and income 25,000 to 55,000 47 minus 46 are each exactly 1. Every other category matches exactly. The differences are consistent with one non-completer who is female, speaks English "not well", has more than a high school education, is married or cohabitating, is employed, and has household income of 25,000 to 55,000 US dollars.

Table 2 mean. The 14 printed item counts sum to 363. Dividing by 149 gives 2.436, which rounds to the printed mean of 2.4. The score groups imply that the 33 participants in the 4 to 14 group sum to 197 (mean 5.97), which is feasible given the 4 to 14 range. Under the group structure, the feasible sample SD ranges from 2.12 to 2.80, which contains the printed SD of 2.3. These checks assume the score equals the number of endorsed items, which the 0 to 14 range and the 14 items support.

Table 1 age. The printed mean age of 49.9 for N=150 and the Table 3 group means imply that the excluded participant was about 28 years old, with bounds from rounding of roughly 13 to 43 years. This is consistent with the eligibility range of 18 to 70 years and is not a finding.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The Wald p values depend on the critical value 1.96 stated in the Methods. If the same odds ratio and interval were treated as a 90% interval (critical value 1.645), the female univariable p would be 0.0044 instead of 0.00069, which does not round to the printed .001. The 95% critical value is therefore the one that reproduces the printed p values.

Rounding of the printed odds ratio and CI bounds (each by 0.005) gives a p range of 0.00066 to 0.00072 for the female univariable row and 0.00207 to 0.00220 for the female multivariable row. Both printed values lie inside these ranges. For the unemployed row the range is 0.03575 to 0.03762, which lies inside the printed rounding interval of 0.035 to 0.045.

For the SDOH score, the printed mean of 2.4 is also reproduced if the denominator were 150 (363 divided by 150 is 2.42), so the mean does not distinguish between the two denominators. The exclusion of one participant is supported by the Table 1 and Table 3 reconciliation above, not by the mean.

## Falsification Checks & Alternative Explanations

The methods field is the Wald sentence quoted above. The 90% critical value was tested as an alternative and rejected (see above). A likelihood-ratio or profile-likelihood p value cannot be reproduced from the printed values; the Wald reproduction is the only recomputation available.

Discrepancies seen but not counted:

1. The text and abstract print 27 (18.2%) for score 0 and for score 3. Computed, 27 divided by 149 is 18.12%, which rounds to 18.1. The printed value sits 0.03 points below the rounding bound of 18.15. Under the 0.2 point rule this is not counted.
2. Table 4 prints identical multivariable odds ratio and CI for age (0.97, 0.94 to 1.01, P=.08) and for period of residence (0.97, 0.94 to 1.01, P=.14). Rounding bounds on the odds ratio and interval permit both p values (each rounding envelope spans about 0.02 to 0.23), so this is not a duplicated row and is not counted.
3. Several univariable rows have a p value computed from the printed interval that differs from the printed p by more than 0.005 (for example period of residence, computed 0.0020 against printed .007). Each printed p lies inside its rounding envelope, so these rows were not used as checks.
4. The footnote markers match the printed p values (for example P less than .01 for .001 and .007, and P less than .05 for .01 and .04).

## Limitations & Scope of Verdict

The verdict covers Tables 1 to 4 and the text statements that repeat them. The supplement (Tables S1 to S5), item-level data, and the model estimates were not available, so the regression coefficients, the proportional-odds threshold estimates, and the Brant test could not be recomputed. Odds ratio p values were recomputed only from printed two-decimal odds ratios and intervals, which limits precision. The checks establish internal consistency of the printed counts and Wald p values under the stated methods. They do not assess model specification, causal interpretation, or the validity of the SDOH instrument.

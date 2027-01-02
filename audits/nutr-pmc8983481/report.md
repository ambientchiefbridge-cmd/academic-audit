# Audit Report: Rapid emergence of SARS-CoV-2 Omicron variant is associated with an infection advantage over Delta in vaccinated persons

- Work ID: `nutr-pmc8983481`
- Track: `nutr`
- DOI: `10.1016/j.medj.2022.03.010`
- PMCID: `PMC8983481`
- Journal: Med (New York, N.Y.)

## Target Work & Canonical Source Anchors

The paper is a cross-sectional analysis of 37,877 nasal swab PCR tests (33,416 unique persons) from outpatient sites in Connecticut, 12 to 26 December 2021. Variants were classified by spike gene target failure (SGTF). The canonical source is the JATS XML from PubMed Central (`pmc_pmc8983481`). The supplementary material (Figures S1 and S2, Tables S1 to S4, Data S1) was not retrieved. All values below are printed in the paper, derived from printed values by the arithmetic stated, or read from the figure image where noted; the figures were not read.

## Audited Claims & Verbatim Quotes

The audited claims are the column counts and percentages of Table 1 (age by number of vaccine doses), the positivity rates and intervals in Table 2, and the percentages and odds ratios printed in the Results and Abstract. Table 1 is quoted as "Age group, y 0 (n = 18,072) 1 (n = 1,594) 2 (n = 11,537) 3 (n = 2,212)" with the rows it prints. The population sentence reads "53.6% were unvaccinated, 46.4% received at least one vaccine dose, 42.2% received at least two vaccine doses, and 7.5% received three vaccine doses". The Results sentence on two doses reads "two doses more than 5 months ago (Omicron: 4.2% [95% CI: 3.8%-4.6%] versus Delta: 2.7%". The one-dose odds ratio reads "1 dose odds ratio [OR] = 1.3 [95% CI: 1.8-2.0]".

## Deterministic Forensic Verification

Fifteen checks were sealed, thirteen of them failing. Two are failing Table 1 percentages (one vaccine dose, age 16 to 30: printed 12.1, exact 12.05, which rounds to 12.0; three vaccine doses, age 6 to 15: printed 0.1, exact 0.045, which rounds to 0.0). Two are passing Table 1 blocks covering the other printed percentages in those columns. Three are text-against-table checks that fail: the Omicron positivity for two doses more than five months before testing (text 4.2%; Table 2 prints 58 of 1,186, which is 4.9%), the three-dose share (text 7.5%; Table 2 prints 2,589 of 33,416, which is 7.7%), and the one-dose odds ratio (point estimate 1.3 printed outside its own 95% interval 1.8 to 2.0). One tests a p value: the text gives p = 0.04 for Omicron against Delta after three doses, and the Table 2 counts give about 0.004. Two compare the Abstract with the body: the Omicron reduction after three doses (62.3% against about 55% in the Discussion) and the end of the collection period (December 16 against December 26). Five compare the dose counts of Table 1 with Table 2 and the stated population (below).

The paper does not name the test behind the positivity p values, so each was recomputed in every common form. Unvaccinated (954 and 793 of 17,914) gives 0.00008 to 0.00009, and two doses under five months (306 and 433 of 10,322) gives 0.000002; both fit the printed p < 0.0001. Two doses of five or more months (32 and 58 of 1,186) gives 0.0072 with the Yates correction and 0.0069 with the Fisher test, against the printed 0.007. Three doses (25 and 51 of 2,589) gives 0.0027 (chi-square), 0.0039 (Yates), 0.0036 (Fisher) and 0.0024 (likelihood ratio), against the printed 0.04. The sealed check uses the printed counts of 51, 25 and 2,513 negative tests, because the gate cannot derive the full complement from a number printed with a comma; that form gives 0.0031 to 0.0044. Both the printed and the recomputed values are below 0.05.

Table 1 prints 18,072, 1,594, 11,537 and 2,212 persons with 0, 1, 2 and 3 doses, a sum of 33,415. Table 2 prints 17,914, 1,405, 11,508 (1,186 plus 10,322) and 2,589, a sum of 33,416, the number of unique persons in the text. The text introduces Table 1 as the characteristics of that population and gives one dose rule for the study, doses taken at least 14 days before the test, so the counts should agree. They differ by 158, 189, 29 and 377 persons.

Values checked, all listed here for the record. Table 1: the column counts for age and sex sum to the printed column n in all four dose columns (18,072; 1,594; 11,537; 2,212). Of the 36 printed percentages in the age and sex rows, 34 reproduce to the printed decimal and 2 fail (above). Table 2: 24 proportions (6 columns by 4 rows) reproduce to three decimals from the printed counts and denominators; the rows sum to each column n and the Combined row equals Delta plus Omicron in every column. All 24 printed 95% intervals reproduce to three decimals under the Wald formula applied to the printed counts. The kernel's log-midpoint test was run on the one-dose odds ratio, which fails and is sealed. The other odds ratios in the same sentence (2.3 with 1.5 to 3.7, 1.9 with 1.5 to 2.2, and 3.0 with 1.8 to 4.9) were checked by hand: each estimate lies inside its interval and its log midpoint agrees within rounding. They were not sealed. The other text percentages were checked against Table 2: 53.6, 46.4, 42.2, 49.8, 50.2, 57.2, 96.3, the Delta two-dose reductions of 43.4 and 49.1, the Delta three-dose reduction of 81.1, and the Omicron positivity rates 4.2 (fewer than five months), 2.7, 2.0, 1.0, 5.3 and 4.4 all agree, except the two failing values above. The doubling times (13.4 and 3.1 days; 4.3 times shorter) and the emergence periods (102 and 34 days) reproduce.

Discrepancies not sealed, with the reason for each:

1. Omicron reduction after three doses in the Results. The Results give 49.7%, and 45.6% to 49.6% and 83.2% for Delta, citing Table S2, which was not retrieved. These may come from a different calculation, so they are not compared with the Abstract. The Abstract value of 62.3% is sealed: the printed rates (2.0% against 4.4%) give 54.5% and the counts give 55.5%. Dividing by the Delta unvaccinated rate (5.3%) gives 62.3%.
2. Share of females. The Methods say 55% of 34,980 persons were female, and Table 1 gives 18,966 of 33,415 (56.8%). The two populations differ (Table 1 covers persons with known vaccination status), so this is not sealed.
3. Ct value p values. The paper compares Ct values by variant with the Kruskal-Wallis test and prints no statistic, so those p values cannot be recomputed. Not sealed.
4. Ct intervals. The "95% CI" for mean Ct values (for example, 12.70 to 29.21 around 20.96) is about 8 Ct units on each side. That width looks like a range of individual values rather than an interval for a mean, but the paper does not say which it is. Not sealed.
5. Population vaccination share in the Introduction. The Introduction gives 48.5% of the southern Connecticut population with at least one dose. That is a different population from the tested persons (46.4%), so the two are not compared.
6. Supplementary values. The Results cite 45.6% to 49.6% (Delta two-dose reductions) and 83.2% (Delta three-dose reduction) from Table S2, and the odds ratios in Tables S1 to S4 and Figure S2. These were not retrieved, so they are not checked.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the one-dose 16 to 30 cell, the printed 12.1% is consistent only with a denominator between 1,581 and 1,593, while the column total is 1,594 and the other five percentages in that column reproduce on it. For the three-dose 6 to 15 cell, a printed 0.1% needs a denominator between 667 and 2,000; the column total is 2,212. For the Omicron two-dose column of five or more months, the printed 4.2% implies 50 positives out of 1,186 (50 / 1,186 = 4.22%), whereas Table 2 prints 58 (4.9%); the text interval of 3.8 to 4.6 is the interval printed for the two-doses-under-five-months column. For the three-dose share, the printed 7.5% implies 2,506 of 33,416 (7.50%), whereas Table 2 prints 2,589 (7.7%), a difference of 83. For the one-dose odds ratio, a value inside the printed interval would need to be between 1.8 and 2.0; a printed interval that contains 1.3 would need a lower limit at or below 1.3, and Table S1, which prints the source values, was not retrieved.

## Falsification Checks & Alternative Explanations

For each failing Table 1 cell, the alternative explanations considered were a different denominator, unanswered sex or age items, and rounding of the count. The column counts sum exactly to the printed column n, so unanswered items do not explain the cell, and the column's other percentages reproduce on the same n. Each failing cell differs from its printed value by a single rounding step at one decimal (0.055 percentage points above the half-unit tolerance), so the discrepancy is small, and it does not change any comparison in the paper.

For the Omicron two-dose text value, the alternatives considered were a different column (the two-doses-under-five-months column gives 433 of 10,322, which rounds to 4.2%), a different population or test definition, and the Table 2 confidence interval. The text interval matches the under-five-months column, so the text values appear to repeat that column's values under the five-months-or-more label. The direction of the comparison with Delta (2.7%) is unchanged at 4.9%.

For the three-dose share, the alternatives considered were a different denominator (persons with known vaccination status, 33,416) and the 14-day dose rule. No printed denominator gives 7.5% from the Table 2 count of 2,589, and the Table 1 three-dose count of 2,212 gives 6.6%, so neither printed table reproduces the text value.

For the one-dose odds ratio, no benign alternative reproduces the printed values: the point estimate is outside its own interval, which a logistic model cannot produce. The kernel was run with a half-unit tolerance at one decimal, and the check fails under that tolerance.

## Limitations & Scope of Verdict

The verdict depends on the printed text, Table 1 and Table 2. The supplementary odds-ratio tables and the reduction values in Table S2 were not retrieved, so the one-dose odds ratio cannot be corrected from its source. Patient-level data are not available, so no count can be recomputed from individual records. The SGTF classification is a proxy for Omicron and Delta; the paper reports sequencing results for a subset, which were not recomputed. The findings concern printed arithmetic and internal consistency. They do not evaluate the causal interpretation, the vaccine effectiveness estimates, or the Discussion's conclusions about escape from immunity.

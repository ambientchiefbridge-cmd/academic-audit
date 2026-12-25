# Audit Report: Comorbidity, Pain, Utilization, and Psychosocial Outcomes in Older versus Younger Sickle Cell Adults: The PiSCES Project

- Work ID: `psyc-pmc5387810`
- Track: `psych-behavior`
- DOI: `10.1155/2017/4070547`
- PMCID: `PMC5387810`
- Journal: BioMed Research International (2017)

## Target Work & Canonical Source Anchors

The target is a cross-sectional comparison of 232 adults with sickle cell disease from the Pain in Sickle Cell Epidemiology Study (PiSCES) in Virginia. The three age groups are transition (ages 16 to 25, N = 57), younger adults (ages 26 to 36, N = 71) and older adults (ages 37 to 64, N = 104). The paper reports demographics, comorbidities, laboratory values, pain and utilization from daily diaries, and psychosocial measures. Group sizes sum to 232, as the abstract states.

The canonical source is the cached JATS XML, `pmc_pmc5387810` (`jats_xml`), at the efetch URL recorded in `source_snapshot.json`, SHA-256 as recorded there. The abstract, the Methods, Results, Discussion and four printed tables were examined in that XML. The supplementary tables (Supplemental Tables 1 and 2) were not retrieved. The PDF was not retrieved. No figure is in the source, so no value comes from a figure.

## Audited Claims & Verbatim Quotes

The audited claims are the printed counts and percentages of Table 1, the categorical demographic and clinical rows, with the header group sizes of 57, 71 and 104 as the denominators. Each categorical cell was recomputed as count divided by its header N, and, where the header did not reproduce, by the sum of its own block. The printed chi-square p values were recomputed from the printed counts. The Results and Discussion text was checked against Tables 1 to 4 for the values it restates.

Representative printed cells from Table 1, with the verbatim source phrase: "Female 34 (59.7) 44 (62.0) 65 (61.0)" (gender row) and "Seen at SCD specialty center 0.788 Y 27 (49.1) 35 (51.5) 48 (46.1) N 39 (50.9) 36 (48.5) 56 (53.9)" (specialty row). The Methods state that "Categorical measures were compared using a Chi-square test; Bonferroni correction was used when pairwise comparisons were made."

## Deterministic Forensic Verification

The categorical cells of Table 1 were recomputed as count divided by header N, or by the sum of the block where the header did not reproduce. Twelve cells fail the rounding rule on every denominator the table allows. Eleven are sealed as separate contingency checks, one per cell. The twelfth, the transition income cell, is unsealed because its denominator is a sum of four printed counts. Two chi-square p values and one column-total check are also sealed. In total 14 checks are sealed.

The table uses fewer respondents than the header N in some rows without a footnote: the income counts sum to 53 (transition) and 103 (older), and the younger genotype counts sum to 70, and the percentages in those blocks follow the smaller sums. A cell is therefore sealed only if no such smaller denominator explains it.

Sealed cell checks (printed percentage against printed count and header N, derived value in brackets):

- Gender, transition: male 40.3 (40.35), female 59.7 (59.65). Both miss by about 0.05 points. Checks 1 and 2.
- Gender, older adults: female 61.0 against 65 of 104, which is 62.5 (derived). The printed pair sums to 98.5. Check 3.
- Marital status, transition: married 1.7 against 1 of 57 (1.75), unmarried 98.3 against 56 of 57 (98.25). Checks 4 and 5.
- Genotype, transition: both S-beta-0 and S-beta-plus thalassemia printed 1.7 against 1 of 57 (1.75). Checks 6 and 7.
- Seen at SCD specialty center, transition: N printed 50.9 against 39. At most 57 people are in the group, so 39 is at least 68.4 percent (derived). Check 8.
- Seen at SCD specialty center, younger adults: N printed 48.5 against 36. At most 71 people are in the group, so 36 is at least 50.7 percent (derived). Check 9.
- Seen at SCD specialty center, older adults (header 104): Y 46.1 against 48 (46.15) and N 53.9 against 56 (53.85). Checks 10 and 11.

Sealed column-total check: the transition column's two specialty counts, 27 and 39, sum to 66 against the printed N of 57 (check 12). Changing one digit of 39 to 30 would close the sum, but 30 of 57 is 52.6 percent (derived), which does not give the printed 50.9. Printed 49.1 and 50.9 reproduce with a denominator of 55 (derived), a third value.

Sealed chi-square checks:

- Seen at SCD specialty center: printed p = 0.788. On the printed 2 by 3 counts the uncorrected chi-square p is 0.6099 (kernel). Counts implied by the printed percentages (27 and 28 of 55; 35 and 33 of 68; 48 and 56 of 104, all derived) give p = 0.7878, which reproduces 0.788. The printed counts 39 and 36 are the values that do not fit (check 13).
- Income: printed p = 0.972. On the printed 4 by 3 counts the uncorrected p is 0.97079 (kernel), which rounds to 0.971 (check 14).

Reproduced chi-square p values, run through the contingency kernel on the printed counts: gender 0.936, education 0.008, genotype 0.793, depression/anxiety 0.014 and alcohol use 0.419. Marital status is printed as below 0.001. The recomputed value is about 7 times 10 to the minus 8 (derived), consistent with the inequality.

Unsealed, with reasons:

- Seen at SCD specialty center, Y counts: 27 (49.1) in the transition group and 35 (51.5) in the younger group do not fit the header N (47.4 and 49.3, derived) but reproduce on 55 and 68 respondents. The row's printed p value also reproduces on those respondent numbers, so these two cells are consistent with missing responses and are not sealed.
- Income, transition group, 10,000 to 20,000 row: printed 11 (20.7). The derived denominator of 53 is the sum of four printed counts, and a binding takes two operands. 11 of 53 is 20.755, which rounds to 20.8 (derived).
- Table 1 lab fractions: the younger group's fractions sum to 98.6 and the older group's to 96.0. The lab sample sizes differ, and no kernel mode tests sums of means.
- Table 1 WBC for younger adults is printed "11/0 (0.6)", which is typographic.
- Footnote 2 of Table 1 lists six sample sizes for seven lab labels.
- Table 2 and Table 3 means have no printed n per row.
- ANOVA p values have no printed F statistic.
- The Discussion gives the female share as 60 percent. The printed table gives 143 of 232, which is 61.6 percent (derived). No printed value binds to the 60 percent figure.
- Adjusted estimates in the Results text are not printed in any table.

Rows run: every categorical Table 1 cell, eight chi-square p values (six reproduce, two do not) and the column total. Fourteen checks are sealed, and three failing cells are unsealed for the reasons above.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For each sealed cell, the exact ratio was rounded to one decimal and compared with the printed value. For example, 65 of 104 gives 62.5, not 61.0. The eight sealed cells that miss by about 0.05 points share one pattern: rounded to two decimals first, each lands exactly halfway (40.35, 59.65, 1.75, 98.25, 46.15, 53.85), and the printed values round one member of each pair down and the other up. Rounding twice would therefore account for them. The paper states no such rule, and the printed values are not the exact ratios rounded to one decimal, so the cells stay sealed as minor rounding misses. Each check's counterfactual summary records the alternative denominators tested.

For the specialty chi-square, the printed p reproduces with N counts of 28, 33 and 56 in the transition, younger and older columns (derived), and not with the printed 39 and 36. The sensitivity of the p to the counts is large: 0.61 on the printed counts against 0.788 on the implied counts.

For the transition column total, the printed N of 57 would reproduce with a single printed count of 30 instead of 39. That value does not give the printed percentage either.

## Falsification Checks & Alternative Explanations

For each sealed cell, the alternatives tested were: a different integer denominator (none up to the group size reproduces the printed value with the printed count), truncation instead of rounding (see above), and a footnote explaining the denominator. The table has one footnote, "Frequency (%) or mean (SD).", and a laboratory footnote that applies to the lab rows only. No footnote states missing categorical responses, but some block sums fall below the header N, so smaller denominators were allowed when each cell was tested. None of them clears a sealed cell.

For the specialty row, the alternative explanations are that the percentages use a different set of respondents (the implied counts 28, 33 and 56 reproduce the p value, which suggests this for the p value but not for the printed counts), and that the printed counts are correct and the percentages wrong. The paper's p value and the group sizes both favour the first: 39 plus 27 exceeds the 57 people in the transition group.

For the chi-square p values, the alternative tested was the uncorrected test, which is the one the kernel reports. The Methods name the chi-square test and a Bonferroni correction for pairwise comparisons only; the paper does not say which p values are adjusted, so the check does not assume an adjustment.

## Limitations & Scope of Verdict

The verdict covers the printed values in the cached JATS XML. The raw data, the supplementary tables and the PDF were not retrieved. The adjusted analyses in the Results text cannot be recomputed from the printed tables. The verdict does not depend on any adjusted estimate.

The headline impact is recorded as not affecting the headline. The paper's main comparisons use Tables 2 to 4 and the adjusted analyses, and the sealed misses are in demographic and categorical rows. The impact call is an interpretation of the printed conclusions and has not been reviewed.

The unsealed items above are listed with their reasons and are not findings under the kernel. They are not scored in the verdict.

# Audit Report: Prothrombotic autoantibodies in serum from patients hospitalized with COVID-19.

- Work ID: `clin-pmc7724273`
- Track: `clinical-trials`
- DOI: `10.1126/scitranslmed.abd3876`
- PMCID: `PMC7724273`
- Journal: Science translational medicine

## Target Work & Canonical Source Anchors

The target is a cross-sectional cohort report published in 2020 on antiphospholipid antibodies in serum from 172 patients hospitalized with COVID-19. The paper adds in vitro neutrophil NET-release assays with purified IgG and two mouse inferior vena cava thrombosis models. The canonical source is the PMC JATS XML record, `pmc_pmc7724273` (`jats_xml`), at `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7724273&retmode=xml` (SHA-256: `6bd4aa139b08c99308e0c12d7cb858bbf805fd783550f4d76a6dd1f30cad76f9`).

The scaffold also lists the ClinicalTrials.gov record `ctgov_nct04391179`. The paper cites NCT04391179 only as a reference to a future randomized trial of dipyridamole and reports no registry claim, so no registry comparison was run on it. The sample size is 172 patients, as printed in the Table 1 caption and in the Methods section ("Serum samples from 172 patients hospitalized with COVID-19 were used in this study (table S1)"). Supplementary Tables S1 and S2, Figures S1 to S11 and the supplementary data files S1 to S4 were not downloaded. Figure images were not retrieved, so no value was read off a figure.

## Audited Claims & Verbatim Quotes

The audited claims are the nine antibody rows of Table 1 in two column pairs (positivity by the manufacturer cutoff, and titer 40 units or higher), the text percentages that restate Table 1, and the 49 star levels of Table 2.

Table 1 caption, verbatim: "Table 1 Prevalence of antiphospholipid antibodies in serum from patients with COVID-19 ( n = 172)."

Table 1 summary row, verbatim: "Any positive aPL 89 52 52 30".

Results text, verbatim: "Eighty-nine patients tested positive for at least one type of aPL antibody based on the manufacturer's cutoff, representing 52% of the entire cohort".

Results text, verbatim: "Forty-one patients (24%) were positive for more than one type of aPL antibody, and 13 (8%) were positive for more than two types of aPL antibody."

## Deterministic Forensic Verification

Rows run: 18 Table 1 cells (nine cutoff cells and nine titer cells) and one text percentage (13 of 172, 8 percent). Checks sealed: 3 (`chk-1-cutoff-block`, `chk-2-titer-block`, `chk-3-text-13-of-172`), all `contingency` with `reported_percentages`. Each percentage was recomputed as count divided by 172 and compared at its printed decimals. Every cell reproduces. All counts and the denominator are printed values; the percentages are printed values; the recomputed values below are derived.

| Antibody | Cutoff count | Derived % | Printed % | Titer count | Derived % | Printed % |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| aCL IgG | 8 | 4.65 | 4.7 | 2 | 1.16 | 1.2 |
| aCL IgM | 39 | 22.67 | 23 | 13 | 7.56 | 7.6 |
| aCL IgA | 6 | 3.49 | 3.5 | 1 | 0.58 | 0.58 |
| aβ2GPI IgG | 5 | 2.91 | 2.9 | 3 | 1.74 | 1.7 |
| aβ2GPI IgM | 9 | 5.23 | 5.2 | 7 | 4.07 | 4.1 |
| aβ2GPI IgA | 7 | 4.07 | 4.1 | 3 | 1.74 | 1.7 |
| aPS/PT IgG | 42 | 24.42 | 24 | 21 | 12.21 | 12 |
| aPS/PT IgM | 31 | 18.02 | 18 | 21 | 12.21 | 12 |
| Any positive aPL | 89 | 51.74 | 52 | 52 | 30.23 | 30 |

The text percentage "13 (8%)" gives 13 of 172 = 7.56 percent, which rounds to the printed 8 percent (`chk-3-text-13-of-172`). The rounding bound for 8 percent is 7.5 to 8.5, which contains 7.56.

Text values checked by hand against Table 1 and the denominator 172, not sealed as separate checks: 89 positive by cutoff gives 52 percent; 52 positive at titer 40 or higher gives 30 percent; the 24, 23 and 18 percent prevalence values in the text match Table 1. "Eleven patients ... 55% of them were positive" gives 6 of 11 = 54.5 percent, which rounds to the printed 55 percent. The text values "19% died" and "8% remained in the hospital" are consistent with the integer counts 33 and 14 of 172, but no count is printed, so they were not sealed.

Table 2 (7 variables by 7 antibody columns, 49 star levels) was checked by hand and not sealed. The test is named as Spearman's correlation, while the kernel `nhst` r-test covers Pearson r, and no n is printed for any correlation. Using a two-sided t approximation at the rounding bounds of each printed r, all 49 star levels are reproduced only for n between 169 and 180; within the 172-patient cohort that is n = 169 to 172. The three text P values for the aPL score were also checked at n = 172: platelet count P = 0.03 (derived 0.026, bounds 0.022 to 0.031), calprotectin P = 0.0007 (derived 0.00057, bounds 0.00044 to 0.00074, which contains 0.0007), and NETs P = 0.02 (derived 0.018, bounds 0.015 to 0.022). The statement that aCL IgM titers correlated with all seven clinical and laboratory variables matches the seven starred aCL IgM cells.

Discrepancies seen and not sealed, with reasons:

1. "about two-thirds of those being detected at moderate-to-high titers": 52 of 89 cutoff-positive patients is 58.4 percent. The wording is approximate and has no printed value, so this is listed as unsealed.
2. "Forty-one patients (24%)": the count is printed as a word, which cannot be bound to a numeric input. 41 of 172 = 23.8 percent, which rounds to the printed 24 percent, so the percentage reproduces by hand.
3. Table 2: the test is Spearman and n is not printed for the correlations, so the star levels are unsealed. They are consistent with n = 169 to 172 under the t approximation.
4. Thrombosis and in vivo P values (for example P = 0.01, 0.003, 0.0004, 0.001 and 0.008 in the mouse section) and the Figure 1 and Figure 3 group comparisons: the text gives P values without test statistics, degrees of freedom or group sizes, and the figure images were not retrieved. These cannot be tested from the retrieved text.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The Table 1 values depend on the denominator. The diagram shows the checked chain from printed counts, through the denominator of 172, to the printed percentages. For each candidate denominator n, I counted how many of the nine cutoff cells and nine titer cells reproduce at their printed decimals. Only n = 172 reproduces all 18 cells. The cutoff column reproduces 7 of 9 cells at n = 170 or 171 and 6 of 9 at n = 173; the titer column reproduces 5 of 9 cells at n = 170 and 7 of 9 at n = 171 or 173. A denominator of 170 or 171 would therefore change several printed values, and these figures are derived from the printed counts.

The two aggregate rows fix the denominator more tightly. The printed 52 percent for 89 cutoff-positive patients requires n between 169.5 and 172.8, so n = 170, 171 or 172. The printed 30 percent for 52 titer-positive patients requires n between 170.5 and 176.3, so n = 171 to 176. The intersection is n = 171 or 172, and the printed counts together with the printed n = 172 identify the denominator. Derived bounds are computed from the printed percentages at their printed precision; the 172 value is printed.

## Falsification Checks & Alternative Explanations

The methods statement is "Serum samples from 172 patients hospitalized with COVID-19 were used in this study (table S1)." The Results text also states that, for the 36 patients with several samples, the highest available titer was used to classify positivity. That rule keeps the unit of analysis at one patient per row, so 172 remains the patient denominator. The paper does not state a separate denominator for any Table 1 row, so none was assumed.

Benign alternatives considered: a denominator of 170 or 171 (for example, patients with missing samples). Both fail at least two cells in each column, as shown above, so these alternatives do not explain the printed values. A count-based alternative in which the text counts were taken from a different set of samples cannot be tested without the supplementary Table S2, which was not downloaded. The 1-decimal and 0-decimal percentages were tested with half-unit rounding; the half-even alternative gives the same result for every cell, because no printed value sits exactly on a half unit.

The statistical methods named in the paper (two-sided t tests, Mann-Whitney tests, ANOVA with Dunnett's correction and Spearman correlation) do not apply to the Table 1 proportions, so no test-choice alternative was needed for the sealed checks. The Table 1 checks do not involve any p value.

## Limitations & Scope of Verdict

The REPRODUCED_CLEAN verdict is limited to the printed counts and percentages of Table 1 and one text percentage. It means that these printed values reproduce from the printed counts over n = 172. It does not assess the assay, the classification cutoffs, the clinical associations, or the mouse experiments, and it does not validate the paper's conclusions.

Three checks are sealed. Table 2 star levels, the text P values and the mouse and figure P values are not sealed, for the reasons given above. The Spearman tests in Table 2 cannot be run through the Pearson kernel, and the figure images and supplementary files were not retrieved. The paper's laboratory methods, including the NET assay and the thrombosis models, were not checked for correctness of design.

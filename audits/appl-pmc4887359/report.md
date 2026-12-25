# Audit Report: The Alpha-defensin Test for Periprosthetic Joint Infections Is Not Affected by Prior Antibiotic Administration.

- Work ID: `appl-pmc4887359`
- Track: `applied-econ`
- DOI: `10.1007/s11999-016-4726-2`
- PMCID: `PMC4887359`
- Journal: Clinical orthopaedics and related research (2016)

## Target Work & Canonical Source Anchors

- `pmc_pmc4887359` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=4887359&retmode=xml` (SHA-256: `e94508bee98b5cd545a85309045c7d67a8f5a924babdb6b90256afa37847b520`)

The target is a retrospective diagnostic study from four centres on synovial fluid alpha-defensin testing in periprosthetic joint infection after hip and knee arthroplasty. Of 498 synovial fluid samples with an alpha-defensin test, 113 met the Musculoskeletal Infection Society criteria for infection. Seven of those 113 were excluded for incomplete records, leaving 106 patients. Thirty received antibiotics within two weeks before the diagnostic workup (the antibiotics group), and 76 did not (the no-antibiotics group). The paper reports median alpha-defensin, ESR, CRP, fluid white cell count and fluid PMN percentage for each group (Table 3), group characteristics (Table 2), and the sensitivity of each test among antibiotic-treated patients. The figure images were not retrieved.

## Audited Claims & Verbatim Quotes

The audited claims are the group sizes in the Methods, the counts and rounded percentages of Table 2, the culture-negative figure in the Results, the sensitivity percentages and their intervals, the sensitivity p-values, and the median differences in Table 3. The Methods sentence reads that "30 (28%) patients comprised the ABX group and 76 (72%) patients comprised the NO-ABX group" out of 106. The Results sentence reads "Overall 32% (34 of 106) of the patients in our cohort had culture-negative PJI". Table 2 prints each row as a count with its denominator or with a rounded percentage, for example "71% (15/21)" for Gram-positive organisms in the antibiotics group and "30% (9/30)" for culture-negative infection in the same group. The sensitivity claims read that alpha-defensin had 100% sensitivity (95% CI 88.4 to 100.0) among antibiotic-treated patients, against 69.0% for ESR, 79.3% for CRP and fluid PMN, 70.0% for fluid culture and 93.1% for fluid WBC.

Each claim was checked against its printed quote. Quotations use the form in the source. The verbatim sentences were located by phrase search, and the bound values were confirmed as present in those windows before sealing.

## Deterministic Forensic Verification

Six checks were sealed. Five reproduce and one is a discrepancy.

- chk-1 (group sizes): 30 and 76 of 106 reproduce as 28 and 72 percent at zero decimals.
- chk-2 (Table 2 percentage rows): 15/21 (71), 39/51 (76), 9/30 (30) and 25/76 (33) reproduce at zero decimals.
- chk-3 (gender): 10 + 20 = 30 and 31 + 45 = 76 reproduce the group totals.
- chk-4 (joint): 21 + 9 = 30 and 56 + 20 = 76 reproduce the group totals.
- chk-5 (culture-negative overall): 34 of 106 reproduces as 32 percent.
- chk-6 (alpha-defensin against culture, discrepancy): 30 of 30 against 21 of 30 gives 0.0019 by the stated two-tailed Fisher exact test, which prints as 0.002; the paper prints 0.001.

For chk-6 the test is named in the Statistical Analysis section. The culture counts come from the printed 9 of 30 culture-negative patients in the antibiotics group, which leaves 21 of 30, the printed 70.0%.

The Table 2 p-values were recomputed from the printed counts but not sealed, because the paper does not name the test for that table:

- Joint: 0.8095 by Fisher's exact test, consistent with the printed 0.809.
- Gender: 0.5149 (Fisher), 0.478 (chi-square) or 0.625 (Yates), against a printed 0.514.
- Gram-positive organism: 0.766 (Fisher), 0.653 (chi-square) or 0.881 (Yates), against a printed 0.156.
- Culture-negative infection: 0.821 (Fisher), 0.774 (chi-square) or 0.955 (Yates), against a printed 0.172.

The Gram-positive and culture-negative values are far from every standard test for a two-by-two table. Readers should treat them as unexplained.

The other sensitivity p-values were not sealed. The printed confidence intervals fit 20/29 (ESR), 23/29 (CRP and fluid PMN) and 27/29 (fluid WBC), so those comparators appear to use 29 patients. The paper does not state that denominator.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The main question is whether antibiotic exposure lowers the alpha-defensin level or its sensitivity. The mechanism diagram shows the three stages used: the printed counts and percentages, the recomputation of each from its own denominator, and the verdict. For the culture comparison the counterfactual is direct: an uncorrected chi-square gives 0.0011 and a one-tailed Fisher test gives 0.0010, and either would print as 0.001. For the other comparators, on an inferred 29 patients, two-tailed Fisher tests give ESR 0.0008, CRP and PMN 0.0105, and WBC 0.237, against printed values of 0.001, 0.009 and 0.147. An uncorrected chi-square on the same counts gives 0.0009, 0.0086 and 0.143. The chi-square values are closer to the printed ones for ESR, CRP and PMN, but this rests on a denominator the paper does not print.

For the culture-negative and Gram-positive rows, the group percentages differ by about 3 and 5 points. With groups of this size, no standard test turns such differences into p-values near 0.17 or 0.16.

For the median differences the sensitivity of the conclusion to rounding is small. The alpha-defensin medians of 4.2 and 4.9 are printed to one decimal, so their difference lies between 0.6 and 0.8, and the printed 0.68 is within that interval. The ESR, CRP, WBC and PMN differences equal the differences of the printed medians exactly. The conclusion that antibiotic exposure does not lower the alpha-defensin median rests on a difference of 0.68 with a 95 percent interval from -0.98 to 1.26, which spans zero. The paper's direction of effect is therefore not reversed by any value the sealed checks would support, but the Mann-Whitney p-value of 0.451 cannot be recomputed without the individual data.

## Falsification Checks & Alternative Explanations

The paper states that some patients were missing individual laboratory tests. That could change the denominators for ESR, CRP, PMN and WBC, and those p-values are unsealed for this reason. It does not explain the culture comparison, because the printed interval for culture (50.6 to 85.3) and for alpha-defensin (88.4 to 100.0) both correspond to 30 patients, and Table 2 prints 9 of 30 for culture-negative infection.

For Table 2, the possible benign explanation is a test other than the three that were run. One-sided Fisher tests give 0.432 and 0.775 for the Gram-positive row and 0.482 and 0.695 for the culture-negative row, so they do not help. For the gender row, dropping the later decimals of 0.5149 would give the printed 0.514. The paper does not describe such a rule. The counts themselves are internally consistent, so the difference lies in the p-values or in an undescribed test.

The Methods sentence that the mean age was 65 years is consistent with the Table 2 values, which weight to 65.4. The count sums in the Methods (113 minus 7 equals 106, and 77 plus 29 equals 106) hold by hand. Neither changes the conclusions.

## Limitations & Scope of Verdict

The verdict covers the article text and tables as retrieved from the PubMed Central record. The figure images were not retrieved, so Figures 1 and 2 were not read. The individual-level observations were not available, so the Mann-Whitney p-values and the confidence interval for the median difference cannot be recomputed. The post hoc power calculation inputs are not printed, so it was not checked.

The verdict is that one printed p-value does not follow from its counts and stated test. It is a third-decimal difference, and the comparison remains significant. The sensitivity p-values for ESR, CRP, PMN and WBC and the Table 2 p-values are unsealed, and they are listed in the examination inventory with the reasons. The paper's headline conclusion, that antibiotic exposure does not lower the alpha-defensin median, is not contradicted by any sealed check. Typographic bracket errors in the abstract and Results have no numerical effect.

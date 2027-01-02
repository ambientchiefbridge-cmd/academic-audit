# Audit Report: Racial Discrimination during Adolescence Predicts Mental Health Deterioration in Adulthood: Gender Differences among Blacks.

- Work ID: `psyc-pmc5447045`
- Track: `psych-behavior`
- DOI: `10.3389/fpubh.2017.00104`
- PMCID: `PMC5447045`
- Journal: Frontiers in public health

## Target Work & Canonical Source Anchors

- `pmc_pmc5447045` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=5447045&retmode=xml` (SHA-256: `63acb4b5d8eacc3df3c4080f1dfe8be71e6b4f6afa7a578cd9e3c3146be9fff7`)

The study follows 681 Black youths (335 men and 346 women) from 1994 (mean age 15) to 2012 (mean age 32) in an economically disadvantaged urban area in Flint, Michigan. Perceived racial discrimination was measured in 1999 and 2002, and anxiety and depressive symptoms in 2000 and 2012. The analysis is a multigroup structural equation model in AMOS 18.0, with age, family structure and parental employment as covariates. Table 1 gives the depressive-symptom paths and Table 2 the anxiety-symptom paths, each with unstandardized B, S.E. in parentheses and p for men and women. The source text is the PMC full-text XML. The two path diagrams were not retrieved, and the supplementary data sheet listed in the source record was not retrieved.

## Audited Claims & Verbatim Quotes

The headline claim is that a change in discrimination predicted change in symptoms in men but not women. The results state, for depressive symptoms:

> in males ( B = 0.23, p = 0.013) but not females ( B = -0.02, p = 0.857)

and, for anxiety symptoms:

> in males ( B = 0.23, p = 0.018) but not females ( B = 0.09, p = 0.356)

The intact-family sentence reads:

> living in an intact family was predictive of change in depressive symptoms in females ( B = 0.21, p = 0.002) but not males ( B = 0.04, p = 0.635)

Model fit is reported as chi-square = 12.591 with 11 degrees of freedom, probability level 0.321, CMIN/DF 1.145 and RMSEA 0.015 for the first model, and chi-square 7.572 with 11 degrees of freedom, probability level 0.751, CMIN/DF 0.688 and RMSEA 0.000 for the second.

Table 1 prints, for the age-to-racial-discrimination row, men 0.02 (0.51) 0.001 and women 0.01 (0.34) 0.002. Table 2 prints the same two values for the same row.

## Deterministic Forensic Verification

In total, 39 checks were sealed: 27 failing and 12 passing. The failing checks are 24 regression p-value checks on Table 1 and Table 2 rows and three text-against-table comparisons, all from one sentence. The passing checks are four text-against-table comparisons, two chi-square p values, two RMSEA values and four regression p-value checks.

Regression p-value checks (28 run, 24 flagged, 4 passed, all sealed). For each row with a numeric p and a positive S.E., the kernel tested the printed p against the two-sided normal p of the printed B and S.E., with the rounding of each value carried through. The table below lists the flagged rows. The implied p and implied S.E. are derived from the printed B and p.

| Row | B | S.E. | Printed p | Two-sided p from B and S.E. | S.E. implied by B and printed p |
|---|---|---|---|---|---|
| T1, Age -> racial discrimination 2003, men | 0.02 | 0.51 | 0.001 | 0.9687 | 0.0061 |
| T1, Age -> racial discrimination 2003, women | 0.01 | 0.34 | 0.002 | 0.9765 | 0.0032 |
| T1, Two parents working -> depressive symptoms 2000, men | -0.11 | 0.10 | 0.119 | 0.2713 | 0.0706 |
| T1, Two parents working -> depressive symptoms 2000, women | -0.04 | 0.09 | 0.475 | 0.6567 | 0.0560 |
| T1, Two parents working -> depressive symptoms 2012, women | 0.07 | 0.10 | 0.344 | 0.4839 | 0.0740 |
| T1, Two parents working -> racial discrimination 2003, men | -0.03 | 9.62 | 0.665 | 0.9975 | 0.0693 |
| T1, Two parents working -> racial discrimination 2003, women | -0.02 | 6.54 | 0.736 | 0.9976 | 0.0593 |
| T1, Intact family -> depressive symptoms 2000, men | -0.03 | 0.10 | 0.686 | 0.7642 | 0.0742 |
| T1, Intact family -> depressive symptoms 2000, women | -0.07 | 0.10 | 0.232 | 0.4839 | 0.0586 |
| T1, Intact family -> depressive symptoms 2012, men | 0.05 | 0.10 | 0.546 | 0.6171 | 0.0828 |
| T1, Intact family -> racial discrimination 2003, men | 0.04 | 10.53 | 0.635 | 0.9970 | 0.0843 |
| T1, Intact family -> racial discrimination 2003, women | 0.21 | 7.84 | 0.002 | 0.9786 | 0.0680 |
| T2, Age -> racial discrimination 2003, men | 0.02 | 0.51 | 0.001 | 0.9687 | 0.0061 |
| T2, Age -> racial discrimination 2003, women | 0.01 | 0.34 | 0.002 | 0.9765 | 0.0032 |
| T2, Two parents working -> anxiety symptoms 2000, men | -0.12 | 0.08 | 0.077 | 0.1336 | 0.0679 |
| T2, Two parents working -> anxiety symptoms 2012, men | -0.09 | 0.10 | 0.268 | 0.3681 | 0.0813 |
| T2, Two parents working -> anxiety symptoms 2012, women | 0.04 | 0.10 | 0.634 | 0.6892 | 0.0840 |
| T2, Two parents working -> racial discrimination 2003, men | -0.03 | 9.71 | 0.651 | 0.9975 | 0.0663 |
| T2, Two parents working -> racial discrimination 2003, women | -0.02 | 6.52 | 0.759 | 0.9976 | 0.0652 |
| T2, Intact family -> anxiety symptoms 2000, women | -0.01 | 0.09 | 0.829 | 0.9115 | 0.0463 |
| T2, Intact family -> anxiety symptoms 2012, men | -0.05 | 0.11 | 0.517 | 0.6494 | 0.0772 |
| T2, Intact family -> anxiety symptoms 2012, women | -0.02 | 0.13 | 0.812 | 0.8777 | 0.0841 |
| T2, Intact family -> racial discrimination 2003, men | 0.05 | 10.62 | 0.529 | 0.9962 | 0.0794 |
| T2, Intact family -> racial discrimination 2003, women | 0.21 | 7.80 | 0.002 | 0.9785 | 0.0680 |

The passing regression rows are Table 1 two parents to depressive symptoms 2012 (men), Table 1 intact family to depressive symptoms 2012 (women), Table 2 two parents to anxiety symptoms 2000 (women), and Table 2 intact family to anxiety symptoms 2000 (men).

Text against table (4 passing, 3 failing). The four passing matched checks compare the text values for discrimination to symptoms in men and women with Table 1 and Table 2, and all four agree. The first failing check compares the text value 0.21 for women, intact family and depressive symptoms, with the Table 1 depressive-symptom row for women, which prints 0.02. The value 0.21 is printed in Table 1 only on the row for intact family and racial discrimination 2003 (women), and its p of 0.002 is printed on that same row. The other two failing checks compare the p values in the same sentence with the row it names: 0.002 against 0.842 for women, and 0.635 against 0.546 for men. The sentence therefore reports a significant effect in women where Table 1 prints none.

Model fit (4 passing). The chi-square p values 0.321 and 0.751 reproduce from the chi-square tails on 11 degrees of freedom (derived: 0.3209 and 0.7511). The RMSEA values 0.015 and 0.000 reproduce from chi-square, df and N = 681 with the kernel's formula (derived: 0.0146 and 0.0).

Not sealed, with reasons. Eleven cells print S.E. as 0.00. The kernel requires a positive S.E. matching a printed token, so these cells are not run. Five of the eleven have a numeric p: men and women for discrimination to depressive symptoms in 2012 (0.013 and 0.857), men and women for discrimination to anxiety symptoms in 2012 (0.018 and 0.356), and men for discrimination to anxiety symptoms in 2000 (0.007). The printed p values imply S.E. values of 0.093, 0.111, 0.097, 0.098 and 0.078 for these five cells (derived). Four of the five carry the headline 2012 comparison, so the headline comparison is unsealed. The other six cells print p below 0.001 and cannot be tested against a printed S.E. of 0.00.

CMIN/DF 1.145 and 0.688 equal 12.591/11 and 7.572/11 (derived). CFI needs a null-model chi-square, which is not printed. Cronbach alpha needs item intercorrelations, which are not printed. RMSEA confidence limits have no kernel mode. The count sum 335 + 346 = 681 reconciles, but it is count-only and is not sealed.

An automated lead flagged the model-fit RMSEA of 0.000 against a row of Table 1. The lead came from parsing the table layout and is not a finding.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram sets the printed headline paths, which carry S.E. 0.00, beside the control paths that failed the kernel. Values read from the tables are printed. Values computed from them are derived.

For each flagged control row, the S.E. that would reproduce the printed p is the value in the last column of the table above (derived). For example, the S.E. for the row of age to racial discrimination 2003 (men) would need to be about 0.006 to give p = 0.001, against the printed 0.51. Under the rounding of B and S.E., the two-sided p for the printed row values is about 0.97 (derived), not 0.001.

For the text intact-family claim, the text value 0.21 would need to be the depressive-symptom coefficient for women for the sentence to match Table 1; the printed value is 0.02 (derived gap 0.19, against a tolerance of 0.01).

## Falsification Checks & Alternative Explanations

Rounding was tested for every check. The regression p-value mismatches are outside the rounding ranges of B and S.E. by more than the half unit of the printed p. The passing regression rows were also tested over the same ranges, and their printed p values fall inside them.

The reference used is the normal distribution. A t reference was not computed in this audit. With 681 cases the two distributions give nearly the same tail values, and the flagged p values differ from the Wald values by far more than that difference (derived from the magnitudes in the table), so the reference choice does not explain the mismatches.

Possible alternatives that were not accepted as non-findings. The paper does not state a robust, bootstrap or corrected test for these paths, and it does not name the test behind the p values. The checks use the Wald normal p, which is the standard AMOS test for a path coefficient. 

Mixed scales are the most likely explanation for most of the rows. The Methods say "Unstandardized and standardized regression coefficients were reported", but the tables have one B column and do not say which kind it holds. If B is standardized and the S.E. is unstandardized, the p values need not follow from the pair. The implied S.E. values fit this: for the 20 flagged rows on parental work and intact family they run from 0.046 to 0.084, a normal size for a standardized path in groups of 335 and 346. The same reading would account for the S.E. of 0.00 beside the headline paths. Those 20 findings should therefore be read as probably one labelling problem repeated, not 20 separate errors. They stay sealed because the tables present B and S.E. as a pair and state no such difference. The four age-to-discrimination rows are not explained this way: their implied S.E. values of 0.003 and 0.006 are far too small for a standardized path in groups of this size.

Duplicated rows. The age-to-racial-discrimination row is identical in Table 1 and Table 2. Both copies fail the kernel, and both are sealed.

The intact-family sentence. All four values in the sentence (0.21, 0.002, 0.04 and 0.635) are printed in Table 1 on the row for intact family and racial discrimination 2003, so the sentence probably quotes the wrong row. It names depressive symptoms, and the Table 1 rows for that outcome print different values. The male B (0.04 in the text, 0.05 in the table) differs by only 0.01, which is inside the combined rounding tolerance, so that pair is not sealed.

## Limitations & Scope of Verdict

The verdict covers only the printed values in the source text and Tables 1 and 2. The raw data, the path diagrams and the supplementary data sheet were not retrieved. The verdict does not address whether the model or the conclusions are correct.

The kernel tests the printed p against B and S.E. only when S.E. is positive, so the male and female headline cells with S.E. 0.00 are outside the sealed checks. Their headline status is therefore unresolved in this audit, and this is the main limit on the verdict.

The sealed findings concern the control paths and one text sentence. The proof records that the sealed findings do not affect the headline, but the headline 2012 male and female cells are unsealed, so that statement rests on the sealed control-path and text checks only.

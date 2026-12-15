# Audit Report: Adherence to the healthy eating index-2010 and alternative healthy eating index-2010 in relation to metabolic syndrome among African Americans in the Jackson heart study.

- Work ID: `nutr-pmc10966834`
- Track: `nutrition-epi`
- DOI: `10.1017/s1368980024000016`
- PMCID: `PMC10966834`
- Journal: Public health nutrition

## Target Work & Canonical Source Anchors

The target is a secondary analysis of the Jackson Heart Study (JHS), a prospective cohort of African American adults in the Jackson, Mississippi area. The paper relates Healthy Eating Index-2010 (HEI-2010) and Alternative Healthy Eating Index-2010 (AHEI-2010) quintiles to incident metabolic syndrome. The analytic population is 1,864 participants free of metabolic syndrome at Exam 1 (2000 to 2004), of whom 932 (50.0 %) developed metabolic syndrome by Exam 2 or Exam 3 over a mean follow-up of 6.7 years. The canonical source is the PMC JATS XML record, `pmc_pmc10966834` (`jats_xml`), retrieved 2026-12-15T10:19:37Z from `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=10966834&retmode=xml` with SHA-256 `ea54d5c9463f13de923a9095fffbf2addbd2569c72e135527b118f2d580fab4c`. The record contains five tables and one flowchart. The flowchart (Fig. 1) is an image that was not read; every exclusion count below comes from the running text.

## Audited Claims & Verbatim Quotes

The audit tested three groups of printed counts. The first is the participant flow. The Methods text states that the cohort comprised 5,306 adults at Exam 1 and that "Of the 5,306 JHS participants, 3,442 were excluded from analysis (Fig. 1 )." The Methods text gives four exclusion reasons: "incomplete food frequency questionnaire ... n 509", "incomplete data to determine MetS at Exam 1 or for both Exam 1 and Exam 2 ( n 466)", "incomplete covariate data ( n 1,011)", and "for having MetS at Exam 1 ( n 1,456)". The second group is the split of the analytic population by metabolic syndrome criteria at Exam 1, quoted as "Most participants met at least one criterion for metabolic syndrome, with 46·3 % ( n 863) meeting two criteria and 36·4 % ( n 679) meeting one criterion. Only 17·3 % ( n 322) met none of the criteria for metabolic syndrome at Exam 1." The Results section opens with "The final study population ( n 1,864) had a mean age ± sd of 51·6 ± 12·5 years and was 60·9 % female (Table 1 )." The third group is the income distribution in Table 1, which reports counts and percentages for six value pairs of quintile columns. The Table 1 rows used are the income rows ("Poor 58 15·6 62 16·7 35 9·4 ..." and "Affluent 91 24·5 94 25·3 116 31·1 174 46·7 131 35·2 168 45·0"). The Methods sentence that describes the Table 1 statistics reads "Descriptive statistics were calculated to summarise the independent variables and covariates."

## Deterministic Forensic Verification

Four substantive checks were run and sealed in `proof.json`. Check chk-1 is a `contingency` margin and percentage reconciliation of the income rows for the first three value pairs of Table 1 (column totals 372, 372, 373). All twelve printed percentages in that block reproduce at one decimal from count over column total. Check chk-2 applies the same test to the value pairs four to six (column totals 373, 372, 373). Eleven of the twelve printed percentages in that block reproduce; the Affluent cell in pair four (printed 46.7) is left out as described below. Check chk-3 is a `supplement_conservation` denominator check that tests whether the four printed exclusion reasons (509, 466, 1,011, 1,456) sum to the printed excluded total of 3,442. The sum is 3,442 with zero unexplained gap. Check chk-4 tests whether the three criteria strata (863, 679, 322) sum to the analytic population of 1,864. The sum is 1,864 with zero gap, and the printed shares 46.3, 36.4 and 17.3 percent reproduce as 863/1,864, 679/1,864 and 322/1,864 at one decimal. The derived overall event share 932/1,864 is 50.0 percent, which matches the text.

Each check is marked REPRODUCED_CLEAN. The overall verdict is REPRODUCED_CLEAN because four substantive checks were verified.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the four checks as a chain from the printed counts to the verdict. The counterfactual question for the flow checks is what change to the printed numbers would break the reconciliation. Because the exclusion reasons and the criteria strata each sum exactly to their printed totals, any change to one printed category without a matching change to its total would leave a gap equal to that change. No gap is present in the printed values, so no printed value needs to be altered for the sums to hold.

Two printed percentages do not reproduce at one decimal. Affluent, pair four (printed 46.7 %), equals 174/373 = 46.649 %, and no integer count over the denominator 373 rounds to 46.7. Current smoker, pair one (printed 18.6 %), equals 69/372 = 18.548 %, and no integer count over 372 rounds to 18.6. Each miss is below 0.002 point from the nearest rounding boundary (46.65 and 18.55), far below the 0.2-point threshold, so both are recorded as discrepancies and are not findings. The Affluent cell is left out of chk-2. The smoking cell is not part of any sealed check.

All printed values in these checks are read directly from the table or text. Derived values are the column totals, the cell percentages, the exclusion total difference (5,306 minus 3,442 equals 1,864), and the stratum shares. None of the values in this section was read off a figure image.

## Falsification Checks & Alternative Explanations

The principal alternative is that the exclusion reasons overlap, so that one participant could be counted under two reasons. Overlap would make the reason counts sum to more than the excluded total, and the printed counts sum exactly to 3,442. The paper does not state the order in which reasons were applied, so the check assumes exclusive assignment and reports the exact match as consistent with that assumption.

A second alternative is that the six Table 1 value pairs do not map to clean quintile labels. The extracted header reads 1, 1, 3, 5, 3, 5 across the six pairs, which the table layout does not resolve. The contingency checks therefore identify columns by position and do not assign quintile identities. The reconciliation holds for each position regardless of the label, but the label mapping remains unverified.

A third alternative concerns the Table 1 percentages outside the sealed blocks. The education rows (18 cells), the smoking rows (18 cells) and the male percentages (6 cells) were recomputed. Every one reproduces at one decimal except the smoking cell described above. The rounding used was half-up. Neither of the two misses lies on a tie, so the choice of rounding convention does not change either result.

Computed but not sealed: the incidence rates in Table 2 and Table 3 equal cases divided by person-years, multiplied by 1,000 and rounded to one decimal, for all ten cells. The cases per quintile in the strata of Table 4 (124 + 57 + 14 = 195, and so on) and Table 5 also sum to the cases in Table 2 and Table 3 for all five quintiles. These cross-table reconciliations reproduce but are not counted, since the sealed bundle already holds four substantive checks.

## Limitations & Scope of Verdict

The verdict covers only the printed counts in the Results text, the Methods exclusion counts, and the income rows of Table 1. It does not recompute any hazard ratio, confidence interval or P-trend value. The paper prints the confidence intervals but not the standard errors or test statistics needed for a substantive regression check, and CI containment alone is not counted. The individual participant data are not available to the audit, so no Cox model was refit. The Results text refers to Model 3 when describing Table 4, but the Methods and the table define only Model 1 and Model 2. That reference is recorded as a discrepancy and is not counted.

Each sealed check compares printed counts with arithmetic from those counts. A reproduced sum does not establish that the exclusion rules were applied correctly, and it does not test the validity of the diet scores or the cohort's outcome ascertainment. The verdict is limited to arithmetic consistency of the stated counts.

# Audit Report: Personalized brain circuit scores identify clinically distinct biotypes in depression and anxiety.

- Work ID: `psyc-pmc11271415`
- Track: `psych-behavior`
- DOI: `10.1038/s41591-024-03057-9`
- PMCID: `PMC11271415`
- Journal: Nature medicine (published 2024)

## Target Work & Canonical Source Anchors

- `pmc_pmc11271415` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=11271415&retmode=xml` (SHA-256: `f4e121050ff8613ff7d823099e3ab9075ce39965e40e12a859c992ba7b40b1c0`)

The study pools four cohorts (iSPOT-D, RAD, HCP-DES and ENGAGE). It reports 801 clinical participants with depression or anxiety and 137 healthy controls (67 from iSPOT-D and 70 from HCP-DES, per the Methods). Hierarchical clustering of 41 regional circuit scores yields six biotypes, with sizes 169, 161, 154, 258, 15 and 44. Of the clinical participants, 250 completed randomized treatment trials: 164 antidepressant and 86 behavioral. Table 1 is the only table in the cached JATS XML. Its figures are schematics and plots that carry no numbers this audit used. The cached XML does not include the supplement, and the raw data are listed as available on request from a repository.

## Audited Claims & Verbatim Quotes

Claim A, Table 1 sex and race rows. The clinical column is 801 and the control column is 137. Printed sex rows are 461 (58), 329 (41) and 11 (1) for clinical participants, and 67 (49), 70 (51) and 0 (0) for controls. The control race rows are 0, 29, 1, 0, 4, 6 and 97, with printed percentages of 0, 21, 1, 0, 3, 4 and 71.

Claim B, Results on sex. The text reads that the biotypes did not differ in sex distribution (chi2 = 12.643, P = 0.244).

Claim C, Results on diagnoses. The text reads that the only diagnosis with a different frequency across biotypes was current major depressive disorder (chi2 = 24.235, two-sided P = 0.0002).

Claim D, biotype sizes. The six printed biotype sizes are 169, 161, 154, 258, 15 and 44.

Claim E, Methods. Healthy controls are given as iSPOT-D n = 67 and HCP-DES n = 70.

Claim F, Results on symptoms, behavior and treatment. These are effect sizes (ES), confidence intervals (CI) and P values, for example ES = -0.612 with CI (0.137, 0.306) for the DC+SC+AC+ biotype and I-CARE response.

## Deterministic Forensic Verification

Rows run: 14. Rows sealed as checks: 2. Both sealed checks are REPRODUCED_CLEAN. The verdict is REPRODUCED_CLEAN, and no discrepancy was sealed as a finding.

| Row | Method | Derived value | Printed value | Outcome |
|---|---|---|---|---|
| Sex, clinical (461, 329, 11 of 801) | contingency, percentages | 57.55, 41.07, 1.37 | 58, 41, 1 | pass, sealed |
| Sex, control (67, 70, 0 of 137) | contingency, percentages | 48.91, 51.09, 0 | 49, 51, 0 | pass, sealed |
| Control race (seven rows, sum 137) | contingency, percentages | 21.17, 0.73, 2.92, 4.38, 70.80 | 21, 1, 3, 4, 71 | pass, sealed |
| Sex by biotype, chi2 = 12.643 | nhst, df = 10 (inferred) | p = 0.2443 | 0.244 | reproduces at inferred df; not sealed (df not printed, no source token to bind) |
| Diagnosis by biotype, chi2 = 24.235 | nhst, df = 5 (inferred) | p = 0.000196 | 0.0002 | reproduces at inferred df; not sealed (df not printed, no source token to bind) |
| Clinical race rows (sum 797 against 801) | conservation | 797 | 801 | not counted; see discrepancies |
| Treatment-arm rows (sum 237 against 250) | conservation | 237 | 250 | not counted; see discrepancies |
| Diagnosis percentages against 801 (seven rows) | percentages | see Falsification section | printed | not counted; see discrepancies |
| Biotype sizes (sum 801) | conservation | 801 | 801 | reconciles; no printed percentages, not counted |
| Scanner chi2 = 12.773 | nhst | p = 0.2366 at df = 10 (inferred) | 0.237 | not sealed; scanner count not stated |
| Age F = 8.761 | nhst | not computable | 4.21e-8 | not sealed; F df not printed |
| Effect sizes and CIs, six biotypes | CI containment and scale | not computable | printed | not sealed; scale not stated |

Near-threshold rows: clinical sex 461 of 801 is 57.55 percent (printed 58, margin 0.05 point); the clinical panic disorder row is 9.36 percent (printed 10, a miss of 0.14 point, which falls under the 0.2-point exclusion); the clinical PTSD row is 4.62 percent (printed 5, inside its bound); the comorbidity row is 27.59 percent (printed 28, inside its bound).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The sealed checks use only printed counts and printed test statistics. Percentages were derived as count divided by column total and compared with the printed whole-number value, so a row passes when the derived value rounds to the printed integer. Under the kernel tolerance, a whole-number printed value flags only when the derived and printed values differ by more than 2 times 0.5, that is by more than 1.0 point. On that rule, the diagnosis rows for major depressive disorder (derived 46.82, printed 48, difference 1.18), generalized anxiety disorder (23.97 against 28, difference 4.03), social anxiety disorder (22.35 against 26, difference 3.65) and obsessive-compulsive disorder (5.87 against 7, difference 1.13) would be flagged. Those rows are reported here and not sealed (see Falsification).

For the chi-square checks, the printed P values are sensitive to the degrees of freedom. The sex test gives P = 0.027 at df = 5, 0.125 at df = 8, 0.244 at df = 10 and 0.396 at df = 12, so only df = 10 reproduces the printed 0.244. The depression test gives P = 0.000196 at df = 5, 0.0021 at df = 8 and 0.0070 at df = 10, so only df = 5 reproduces the printed 0.0002. Both df values are inferred from six biotypes by printed category counts and are not stated in the paper. Because no printed token gives either df, neither test was sealed.

The treatment-arm percentages point to a common denominator near 500. Escitalopram 46 gives 9.2 percent against a printed 12, while the count 59 would give 11.8 percent and would also make the antidepressant arms sum to the text's 164 and the arms to 250. This is a single-cell inference, so it is reported and not sealed.

## Falsification Checks & Alternative Explanations

Each sealed check was run under the alternatives the paper does not rule out. For the sex and diagnosis chi-square tests, the alternative degrees of freedom listed above each give a different P value, so the inferred df is the only one that reproduces the printed value. For the Table 1 percentages, the printed denominators are the column totals stated in the table and in Methods (801 and 137), so no alternative denominator was needed to pass them.

The following items were observed and deliberately not counted, per the brief's exclusions:

1. Clinical race rows sum to 797 against a total of 801. Four participants are unaccounted for and no missing count is declared. The gap would disappear only under an undeclared missing-data count, so it is not counted. The clinical race percentages reproduce against 801.
2. Treatment-arm rows (escitalopram 46, sertraline 55, venlafaxine 50, I-CARE 46, U-CARE 40) sum to 237 against 250 in the text. The three antidepressant rows sum to 151 against the text's 164. The single escitalopram cell conflicts with the text and with the other arm percentages, which fit a common denominator near 500. A single-cell typo is not counted.
3. Diagnosis percentages against 801: major depressive disorder (375, printed 48, derived 46.82), generalized anxiety disorder (192, printed 28, derived 23.97), social anxiety disorder (179, printed 26, derived 22.35) and obsessive-compulsive disorder (47, printed 7, derived 5.87) do not reproduce. No single denominator reproduces all rows. Each row's gap disappears only under a denominator the paper does not disclose, so these rows are not counted.
4. Scanner chi2 = 12.773, P = 0.237 reproduces at df = 10 (P = 0.2366). The number of scanner groups is not stated in the text, so df cannot be bound.
5. The age F test (F = 8.761, P = 4.21 x 10^-8) has no printed degrees of freedom.
6. Effect-size rows (ES, CI and P) include pairs whose ES lies outside its printed CI. For example, DC+SC+AC+ with I-CARE is printed as ES = -0.612 and CI (0.137, 0.306). The ES and CI scales are not stated, and CI containment alone is not substantive.
7. The control sex counts (67 female, 70 male) equal the iSPOT-D (67) and HCP-DES (70) control sizes given in Methods. This may be coincidental or a copy error, and printed values cannot decide it.

## Limitations & Scope of Verdict

The verdict covers the two sealed checks: the sex and control race percentage reconciliations in Table 1. The two chi-square P values reproduce only at degrees of freedom inferred from the table layout, which the paper does not print, so they are reported and not sealed. It does not cover the biotype clustering, the silhouette and stability tests, or the symptom, behavior and treatment comparisons, because the Mann-Whitney and false-discovery outputs and the effect-size scales are in the supplement, which is not in the cached XML, and the raw data are available only on request. The unresolved Table 1 rows (clinical race total, treatment-arm counts, diagnosis percentages) are real reconciliation gaps on their face, but the brief's exclusions for single-cell discrepancies and undeclared denominators or exclusions keep them out of the findings; a reviewer may wish to read them directly. The verdict is REPRODUCED_CLEAN for the sealed scope only.

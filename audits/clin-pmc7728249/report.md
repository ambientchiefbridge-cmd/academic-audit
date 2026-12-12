# Audit Report: A network medicine approach to investigation and population-based validation of disease manifestations and drug repurposing for COVID-19

- Work ID: `clin-pmc7728249`
- Track: `clinical-trials`
- DOI: `10.1371/journal.pbio.3000970`
- PMCID: `PMC7728249`
- Journal: PLOS Biology

## Target Work & Canonical Source Anchors

- `pmc_pmc7728249` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7728249&retmode=xml` (SHA-256: `af51c19bee37133c5e7bb5e6b63db645d4ac5133e3a1302a2aaedbe4c79fe37b`)

This audit covers the COVID-19 registry comparison of melatonin and carvedilol use reported in Table 1 of the article (table id `pbio.3000970.t001`), and the Table 1 footnote sentence that names the test used for the categorical rows. The article states, in its Results, that "Among a total of 26,779 patients tested for COVID-19 in the Cleveland Clinic Health System in Ohio and Florida, 8,274 patients were diagnosed as SARS-CoV-2 positive". The Table 1 rows used here are the melatonin group (drug not used 25,724 and drug used 1,055 in all individuals; 8,052 and 222 among SARS-CoV-2-positive patients) and the carvedilol group (25,994 and 785 in all individuals; 8,070 and 204 among SARS-CoV-2-positive patients). The printed group sums reconcile with the printed total: 25,724 + 1,055 = 26,779, 25,994 + 785 = 26,779, 8,052 + 222 = 8,274, and 8,070 + 204 = 8,274. These four sums are derived by arithmetic on printed counts, and they match the printed totals exactly.

The audit scope is limited to the categorical rows whose p-values were printed as three-decimal numbers or as an inequality. The age rows, which the Table 1 footnote says were compared with a two-sided t test, were not recomputed because the table gives means and standard deviations without the underlying observations.

## Audited Claims & Verbatim Quotes

The test named for the categorical rows is quoted from the Table 1 footnote: "P values were calculated by 2-sided t test for age and Fisher’s exact test for other variables."

The melatonin row for all individuals is quoted from the table: "Sex (female) 15,274 (59.4) 549 (52.0)", followed in the same table by the printed p-value "<0.001".

The melatonin row for SARS-CoV-2-positive patients is quoted from the same table: "Sex (female) 15,274 (59.4) 549 (52.0)", which in the source also contains "4,528 (56.2) 114 (51.4) 0.168" for the positive subgroup.

The race row for SARS-CoV-2-positive patients is "Race white 16,182 (62.9)", followed in the source by "4,290 (53.3) 142 (64.0) 0.002".

The carvedilol row for SARS-CoV-2-positive patients is "Sex (female) 15,485 (59.6) 338 (43.1)", followed in the source by "4,550 (56.4) 92 (45.1) 0.002".

The four audited claims are therefore: (1) the all-individuals melatonin sex row has p below 0.001; (2) the positive-subgroup melatonin sex row has p = 0.168; (3) the positive-subgroup melatonin race row has p = 0.002; and (4) the positive-subgroup carvedilol sex row has p = 0.002.

## Deterministic Forensic Verification

Each check was run with the `contingency` kernel. Rows are drug groups (drug not used, drug used) and columns are the counted category and its complement. Printed values are the counts, percentages and p-values as they appear in Table 1. Derived values are the complements, the chi-square and Fisher p-values, and the percentage recomputations, all computed from the printed counts.

Check 1 (melatonin, all individuals, female sex). Printed counts are 15,274 of 25,724 and 549 of 1,055. The derived uncorrected chi-square is 22.58, with p about 2 x 10^-6. The Yates-corrected p is below 0.00001 (0.00000 to five decimals), and the Fisher exact p is about 2.6 x 10^-6. All three are consistent with the printed "<0.001". The printed percentages 59.4 and 52.0 were recomputed as 59.38 and 52.04. The exact values fall within the rounding bounds implied by one decimal place, which are [59.35, 59.45) and [51.95, 52.05).

Check 2 (melatonin, SARS-CoV-2-positive, female sex). Printed counts are 4,528 of 8,052 and 114 of 222. The derived p-values are: Fisher exact two-sided 0.1506, uncorrected chi-square 0.1481, and Yates-corrected chi-square 0.1683. The printed value 0.168 agrees with the Yates-corrected chi-square at three decimal places. It does not agree with the Fisher exact test that the Table 1 footnote names for categorical rows. The printed percentages 56.2 and 51.4 were recomputed as 56.23 and 51.35. The kernel accepted the printed value within its stated tolerance, which is the larger of half of one unit in the third decimal and 0.002. The Yates variant differs from the printed value by about 0.0003.

Check 3 (melatonin, SARS-CoV-2-positive, white race). Printed counts are 4,290 of 8,052 and 142 of 222. The derived p-values are: Fisher exact 0.00166, uncorrected chi-square 0.00164, and Yates-corrected 0.00206. The Fisher and Yates values both round to the printed 0.002. The percentages 53.3 and 64.0 were recomputed as 53.28 and 63.96, within the one-decimal rounding bounds.

Check 4 (carvedilol, SARS-CoV-2-positive, female sex). Printed counts are 4,550 of 8,070 and 92 of 204. The derived p-values are: Fisher exact 0.00162, Yates-corrected 0.00171, and uncorrected chi-square 0.00134. The Fisher and Yates values both round to the printed 0.002. The uncorrected value rounds to 0.001 and would not match. The percentages 56.4 and 45.1 were recomputed as 56.38 and 45.10.

All values in this audit were printed as text in Table 1 or the Results paragraph, so no value was read from a figure image. The diagram below summarizes the recomputation flow.

![Recomputation flow](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

The printed p-values depend on which 2 x 2 test is applied to the same counts. For the positive-subgroup sex row of melatonin, the three variants give 0.1506 (Fisher), 0.1481 (uncorrected chi-square) and 0.1683 (Yates). The printed 0.168 therefore corresponds to the Yates variant under these counts, and a reader who applies the Fisher test named in the Table 1 footnote would obtain about 0.151, a difference of about 0.017. This difference is larger than the rounding unit of the printed value, which is 0.001.

Rounding bounds for the printed percentages were computed from the one-decimal (or whole-number) precision. For every percentage in the four checks, the exact recomputed value lies inside the rounding interval of the printed value. The bounds for the p-values are one unit in the third decimal place. The Fisher and Yates values for checks 3 and 4 both fall inside the printed 0.002 bound, so those two checks are not sensitive to the choice of test. For check 1 the choice of test does not change the printed inequality.

I did not search for alternative cell counts that would reproduce 0.168 under the Fisher test. The counterfactual statement is limited to the three test variants computed above.

## Falsification Checks & Alternative Explanations

The falsification field for each check is the Table 1 footnote quoted above, which states that Fisher's exact test was used for categorical variables. The check for check 2 therefore tests a stated method against a printed value. Two alternative explanations were considered. First, the Yates-corrected chi-square is a common default in some statistical packages for 2 x 2 tables, and it reproduces the printed 0.168 and the printed 0.054 for the all-individuals white race row (Yates 0.05405, Fisher 0.05093). This suggests the printed values for categorical rows may have been computed with a continuity correction rather than with Fisher's exact test, but the article does not state this. Second, the Table 1 footnote states that percentages were calculated using "the total number of patients with known information for each variable." The sex counts in Table 1 sum to the printed totals, so missing data do not explain the discrepancy for the sex rows.

I did not count the all-individuals white race row (printed 0.054) as a separate defect because its p-value lies on the same side of 0.05 under all three variants and the kernel does not test that row. It is reported here as an observation consistent with the continuity-correction explanation.

## Limitations & Scope of Verdict

The verdict covers four contingency checks on Table 1 counts and printed p-values. It does not reproduce the propensity score matching, the odds ratios in Figure 8, the network proximity analysis, or the transcriptomic analyses. The cached article text also contains a peer-review-style passage describing "18118 patients" and a "64% reduced likelihood" in the melatonin result; those figures do not match the article's own printed totals (26,779 tested and 8,274 positive) or its reported odds ratio of 0.72. Because that passage appears in the cached body text as review material rather than article text, it was not counted as an article claim.

The article text does not state whether a continuity correction was applied, so the test used to generate the printed p-values for categorical rows cannot be determined from the article alone. The verdict is therefore REPRODUCED_CLEAN in the sense that the printed p-values are reproduced within the kernel tolerance by at least one stated or standard variant, and the Fisher-versus-Yates difference is reported as an observation rather than as a finding of defect. No supplementary data were used.

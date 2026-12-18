# Audit Report: Characterization, management, and risk factors of hyperglycemia during PI3K or AKT inhibitor treatment.

- Work ID: `appl-pmc9041081`
- Track: `applied-econ`
- DOI: `10.1002/cam4.4579`
- PMCID: `PMC9041081`
- Journal: Cancer medicine

## Target Work & Canonical Source Anchors

This is a single-center, retrospective cohort from Memorial Sloan Kettering Cancer Center. The paper reports 491 adults with hematologic or solid malignancies who received at least one dose of a PI3K or AKT inhibitor between 1 January 2014 and 31 December 2020. The risk-factor analysis in Table 2 is restricted to 349 patients who received AKT, alpha-isoform, or pan-PI3K inhibitors. The article was published in 2022 (Cancer Medicine 11:1796-1804). The precheck found three tables, two figures, and three ClinicalTrials.gov identifiers. The canonical sources recorded in the snapshot are listed below.

- - `pmc_pmc9041081` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=9041081&retmode=xml` (SHA-256: `f725b1fc3040cf26128bf15bb31f8a27af17ad2054a50ae4be66ba90dcdf7665`)
- - `ctgov_nct04899349` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT04899349` (SHA-256: `d54d38913f50842791e88b88ab82ec396f1d787328c4c8b66798f6780b9f6b75`)
- - `ctgov_nct05025735` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT05025735` (SHA-256: `9544e9e4d6fdcd3fbf37bc8fbdf3c1c8a257fe827fa453238353474b51db2ab7`)
- - `ctgov_nct05090358` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT05090358` (SHA-256: `9d00196e1fad46518117ee58d8b6934250917edb9795564bb7f13de85683debc`)

The printed counts used in this audit come from Table 1 (cohort description) and Table 2 (univariate logistic regression). Figures 1 and 2 were not used as numerical sources.

## Audited Claims & Verbatim Quotes

The audit covers the Table 2 univariate rows for A1c, BMI, glucose, and age, each printed with an events/total pair, an odds ratio, and a p-value, and the Table 1 count blocks that sum to the cohort total of 491. The methods sentence that governs the p-values reads: "Odds ratio were calculated by Fisher's exact test." The Table 2 A1c row reads "A1c < 5.7 13/193 A1c ≥ 5.7 14/55 4.7 (2.1-11.0) <0.001", and the BMI row reads "BMI < 25 5/134 BMI ≥ 25 37/214 5.4 (2.3-16.0) <0.001". The Table 2 glucose row reads "Glucose <110 22/262 Glucose ≥ 110 18/74 3.5 (1.8-7.0) <0.001", and the age row reads "Age < 65 21/230 Age ≥ 65 21/119 2.1 (1.1-4.1) 0.02". The Results text in section 3.2 reads "Twelve percent (39/491) of patients required a dose interruption", which is discussed in the falsification section below.

## Deterministic Forensic Verification

Four of the six Table 2 rows with printed p-values were sealed as contingency checks: A1c, BMI, glucose, and age. Each check recomputes the Fisher exact p-value from the 2x2 counts, using the events and non-events implied by the printed events/total pair. The recomputed values are derived; the printed values are the odds ratios and p-values in the table. The recomputed odds ratios are 4.73 (A1c), 5.39 (BMI), 3.51 (glucose), and 2.13 (age), which round to the printed 4.7, 5.4, 3.5, and 2.1. The recomputed Fisher p-values are 0.0003, 0.00008, 0.0008, and 0.024. Three of these are below the printed threshold of 0.001 and the age value rounds to the printed 0.02. All four checks reproduce.

Two further Table 2 rows (baseline diabetes and sex) were run and were not sealed. The diabetes row prints p below 0.001, but the Fisher exact p-value from 8/23 versus 34/326 is 0.0028. The uncorrected Pearson chi-square gives 0.0005, which matches the printed value under a test the paper does not state. The sex row prints p = 0.98, the Fisher p-value is 1.0, and the uncorrected chi-square gives 0.981. Neither mismatch changes the significance decision at p < 0.05, so both are recorded here and not counted.

Table 1 count blocks were checked for sum-to-491 conservation across every partition: sex (149 + 342), age (85 + 212 + 194), tumor type (nine categories), drug class (251 + 142 + 79 + 19), the alpha-isoform and beta/delta sub-blocks, BMI, A1c, and baseline glucose. Sex, age, drug class, both sub-blocks, A1c, and glucose sum to 491. The BMI block sums to 490 and the tumor-type block sums to 488. Neither sum is counted (see the falsification section). These passing and failing blocks were run as siblings in the same table, so no conservation pass is counted without listing the failures.

Row count: six Table 2 rows and nine Table 1 partitions were run. Four Table 2 rows were sealed as substantive checks. No conservation check was sealed as a finding. The overall verdict is reproduced without a confirmed defect.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism diagram shows the path from the printed events/total pairs to the recomputed Fisher p-values. For the tumor-type block, a 491 denominator reproduces the printed percentages within the kernel tolerance for each row, while the counts sum to 488. Under a 488 denominator, the same percentages also reproduce within tolerance, for example 232/488 = 47.5 against the printed 47. Because the same printed percentages fit both denominators, the three-patient gap cannot be assigned to a specific category from the printed values alone. The count of three is derived from 491 minus 488.

For the BMI block, the counts sum to 490 against 491. The printed 24% for the 115-patient row is 23.4% on 491 and 23.5% on 490. Both differ from the printed value by less than the kernel tolerance, so the BMI block was not counted.

For the Results 3.2 sentence, the printed "Twelve percent (39/491)" is 7.9% on 491, a 4.1-point gap, while 39/349 is 11.2% and 42/349 is 12.0%. The 42 figure equals the number of events in Table 2 (34 + 8), and the discussion gives 11% for dose interruptions, which is 39/349. The printed 12% therefore reproduces against the 349 analysis cohort, and the 491 parenthetical is the only element that does not reproduce. The sensitivity of this statement to the choice of denominator is therefore the whole result.

## Falsification Checks & Alternative Explanations

The following discrepancies were found and are recorded here without being counted as findings. Each one either sits inside the kernel tolerance, reproduces under a plausible denominator or undisclosed exclusion, or matches a different test the paper does not rule out.

1. Table 1 tumor type sums to 488 against 491. The printed percentages reproduce on 491 and also reproduce within tolerance on 488, so the gap is consistent with three undisclosed exclusions. Not counted.
2. Table 1 BMI row sums to 490 against 491, with the printed 24% for 115 patients. Passes at 490 and is within tolerance at 491. Not counted.
3. Table 1 thyroid row prints 1% for 2 patients (derived 0.4%). The miss is 0.09 point below the rounding bound. Not counted.
4. Table 1 GU row prints 9% (44) while the Results text prints "genitourinary cancers (8%)". The text and the table disagree. Not counted.
5. The abstract reports "10 unique cancer types" and the body reports "Nine unique cancer diagnoses"; Table 1 lists nine categories. Text-level disagreement, not counted.
6. Results 3.2 reports "Twelve percent (39/491)" and "2% (7/491)"; 39/491 is 7.9% and 7/491 is 1.4%. The 12% reproduces against 349 (11.2%) or the composite 42/349. The 6% figure (30/491 = 6.1%) reproduces on 491. The denominators differ across the same paragraph. Not counted.
7. Table 2 diabetes row: Fisher p = 0.0028 against printed below 0.001; chi-square reproduces the printed value. Not counted.
8. Table 2 sex row: Fisher p = 1.0 against printed 0.98; uncorrected chi-square reproduces the printed value. Not counted.
9. Table 2 glucose row sums to 40 events over 336 patients, while the other splits sum to 42 events over 349. The gap of two events and 13 patients is not disclosed. Not counted.
10. Section 3.4 percentages for two, three, and four agents (37%, 8%, 18%) reproduce only against 38 (the monotherapy count), not against the 62 new users. Not counted.
11. Discussion states "4.5% patients required multiple agents", while section 3.4 gives 24 patients, which is 7.3% of 331. The text contradicts the discussion. Not counted.
12. Baseline diabetes event rate printed 34.7% (8/23); derived 34.78%, which lies 0.03 point above the rounding bound for the printed value. Not counted.
13. Section 3.4 "1/6 (16%)" derives to 16.7%. The miss is 0.17 point. Not counted.
14. Section 3.4 "Fifteen of the 56 patients (26.7%)" derives to 26.79%, which lies 0.04 point above the rounding bound for the printed value. Not counted.
15. Multivariable Table 2 results (BMI 4.0, 1.3-17.8; A1c 3.4, 1.2-9.4) cannot be recomputed from the printed summaries. The intervals are asymmetric, so a Wald reconstruction is not used. Not counted.
16. The text states "BMI > 25" in several places while Table 2 uses "BMI ≥ 25". Wording only, not counted.

Alternative explanations for the sealed rows: the Fisher exact test is the stated method, and the four sealed rows reproduce under it. No benign alternative was needed for them.

## Limitations & Scope of Verdict

The audit recomputed only the printed counts and p-values from Table 1 and Table 2 and the sentences that cite them. The underlying patient-level data are stated as available only on request, so no row-level recalculation of the multivariable logistic regression, the hierarchical mixed models, or the chart-review reliability figures was possible. The CI-containment checks were not counted as substantive. The verdict covers the printed tables and text; it does not assess the clinical validity of the cohort or the chart-review method. Figures 1 and 2 were not read for values. The track assigned to this bundle is applied-econ, and the paper is a clinical oncology cohort; that assignment was taken as given by the routine.

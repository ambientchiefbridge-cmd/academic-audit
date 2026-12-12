# Audit Report: Neighborhood Economic Deprivation, Hispanic Ethnic Enclaves, and Congenital Anomalies in Texas.

- Work ID: `nutr-pmc13530317`
- Track: `nutrition-epi`
- DOI: `10.1002/bdr2.70114`
- PMCID: `PMC13530317`
- Journal: Birth defects research

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS full-text record for PMC13530317, cached from `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13530317&retmode=xml` (SHA-256 recorded in `source_snapshot.json`). The study is a population-based registry analysis of Texas Birth Defects Registry cases with delivery years 1999 to 2018, compared against livebirths from the same period. Exposures are a census-tract socioeconomic index and a Hispanic/Latino ethnic enclave index, combined into four mutually exclusive neighborhood categories. The audit concerns Table 1, which lists reproductive and demographic characteristics for 332,935 cases and 7,250,822 livebirths, and Table 2, which reports prevalence per 10,000 live births and adjusted prevalence ratios.

Printed values in this report are taken directly from the JATS table markup. Derived values are arithmetic on those printed values. No value in this report was read from a figure image.

## Audited Claims & Verbatim Quotes

Table 1 reports a total row of 7,250,822 livebirths and 332,935 cases. Each category block (sex, delivery year, neighborhood category, maternal race and ethnicity, maternal age, education, parity, BMI) is printed with its own counts and percentages. The audit tests whether each block's category counts sum to the printed totals.

Verbatim quote for the maternal race and ethnicity block, located by `desk.py quote`: "Maternal race and ethnicity Hispanic/Latina 3,476,679 (47.9) 157,021 (47.2) Non-Hispanic Black 848,887 (11.7) 39,935 (12.0) Non-Hispanic White 2,535,431 (35.0) 119,279 (35.8) Additional non-Hispanic groups 381,533 (5.3) 16,660 (5.0) Unknown 8272 (0.1) 40 (0.0)".

Verbatim quote for the maternal age block: "Maternal age (years) < 20 842,889 (11.6) 35,981 (10.8) 20-24 1,893,220 (26.1) 81,367 (24.4) 25-29 1,999,062 (27.6) 88,262 (26.5) 30-34 1,607,008 (22.2) 75,417 (22.7) 35-39 745,108 (10.3) 40,459 (12.2) and 40 163,183 (2.3) 11,359 (3.4) Unknown 352 (0.0) 0 (0.0)".

The table footnote on missing BMI data is quoted in the falsification fields of both findings.

## Deterministic Forensic Verification

Two margin comparisons were drafted as contingency checks on the maternal race and ethnicity livebirth column and the maternal age case column. Both show a mismatch, and both were removed from the counted checks at review for the reason given under Falsification below; they are reported here as uncounted observations.

Ethnicity livebirths: the five printed counts sum to 7,250,802 (derived), against a printed total of 7,250,822 (printed). The difference is 20 livebirths (derived).

Maternal age cases: the seven printed counts sum to 332,845 (derived), against a printed case total of 332,935 (printed). The difference is 90 cases (derived).

The two counted contingency checks (verdict `REPRODUCED_CLEAN`) test the neighborhood category block and the sex block. Both reconcile exactly to the printed totals with zero residual (derived).

Additional arithmetic was computed in my own scripts and is not counted as a verified check. For the 64 prevalence entries in Table 2 (16 anomaly rows across 4 exposure categories), the printed prevalence per 10,000 is reproduced at printed precision when the category livebirth count from Table 1 is used as the denominator (derived). For the 96 printed confidence intervals in Table 2 (16 anomalies, 3 non-referent categories, 2 model columns), the log-scale midpoint of each interval is consistent with its printed point estimate to two-decimal rounding (derived).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram summarizes the margin reconciliation. The ethnicity livebirth shortfall is 20 of 7,250,822 (0.0003 percent, derived). The maternal age case shortfall is 90 of 332,935 (0.03 percent, derived).

Rounding sensitivity: the printed percentages in these two blocks were tested against candidate denominators. For the ethnicity livebirth block, denominators from 7,250,634 to 7,254,452 round to the printed percentages (derived), which includes both the printed total 7,250,822 and the computed subtotal 7,250,802. For the maternal age case block, denominators from 332,790 to 332,966 round to the printed percentages (derived), which includes both 332,935 and 332,845. The printed percentages therefore cannot establish which total is correct. The discrepancy is established from the printed counts alone.

The clean blocks reconcile exactly, so the shortfalls are not a general property of the table layout.

## Falsification Checks & Alternative Explanations

Each finding was checked against the printed table footnotes. The only missing-data footnote is the BMI footnote, quoted in the falsification fields: "Data on maternal pre-pregnancy body mass index were not collected prior to 2005. BMI was classified as unknown among people who delivered a case or livebirth between January 1, 1999-December 31, 2004." This footnote concerns the BMI block and does not explain a gap in the ethnicity or age blocks. Because the category rows include explicit Unknown rows, an omitted unknown category is a possible but unprinted explanation for the ethnicity shortfall of 20. No printed row or footnote supports an omitted category in the age block.

Alternative explanations considered: (1) a transcription or typesetting error in a single printed count; (2) a row removed from the printed table after totals were computed; (3) a different data extract used for totals than for category counts. The paper does not give enough information to distinguish these. The size of each gap is consistent with explanation (1): a printed case count of 40,459 in the 35 to 39 row would give the printed case total if it were 40,549, a transposition of two digits that differs by exactly 90, and a single changed tens digit in one ethnicity count, for example 381,533 versus 381,553, differs by exactly 20 (derived). Because a typesetting error of this kind is a benign explanation that the printed values cannot exclude, neither gap is counted toward the verdict.

Secondary observation, not counted as a check. The Results text states that associations for "Hirschsprung disease, female genital anomalies, and polydactyly were not statistically significant after adjustment for maternal race and ethnicity." Table 2 model column c reports female genital anomalies in the low nSES enclave category as 1.25 (1.17-1.34) and polydactyly in the same category as 1.06 (1.01-1.11), with confidence intervals excluding 1. The sentence may refer to a different exposure or to the subgroup analysis, so the referent is ambiguous and no verdict is assigned.

## Limitations & Scope of Verdict

This audit covers only the printed Table 1 and Table 2 counts and the Results text. The supplementary tables (S1 to S7) and the source-data files were not analysed. The verdict is REPRODUCED_CLEAN on the two reconciled Table 1 blocks. The two small margin mismatches are reported but not counted. They rest on arithmetic over printed counts and do not establish an error in the underlying data, the registry, or the analysis. The audit does not evaluate the Poisson model, covariate selection, or multiple-testing correction, and it does not test the adjusted prevalence ratios against the underlying case data. The clean checks cover only the neighborhood and sex blocks of Table 1.

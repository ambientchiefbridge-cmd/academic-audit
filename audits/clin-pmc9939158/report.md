# Audit Report: TACE versus TARE for patients with hepatocellular carcinoma: Overall and individual patient level meta analysis.

- Work ID: `clin-pmc9939158`
- Track: `clinical-trials`
- DOI: `10.1002/cam4.5125`
- PMCID: `PMC9939158`
- Journal: Cancer medicine

## Target Work & Canonical Source Anchors

The canonical source is the JATS XML record for PMC9939158, cached from the NCBI E-utilities endpoint and pinned by SHA-256 in the source snapshot. The article is a systematic review and meta-analysis of 17 published studies comparing transarterial chemoembolization (TACE) with transarterial radioembolization (TARE) for hepatocellular carcinoma. The Results text describes 2465 unique patients in the overall analysis and 311 patients in an individual-patient analysis of three studies. The article prints three tables: Table 1 (baseline characteristics of the overall analysis, by treatment arm), Table 2 (study-level treatment modalities and arm sizes) and Table 3 (baseline characteristics of the individual-patient analysis). The precheck lists one supplement (Table S1, multivariable hazard ratios), which was not retrieved.

## Audited Claims & Verbatim Quotes

The audited claims are the text values for BCLC stage shares and the individual-patient TACE group size, the hazard ratios and confidence intervals quoted in the individual-patient results, and the baseline percentages and means in Tables 1 and 3. Each claim was matched to its source locator from the cached XML with the verified quote tool. The Table 1 caption is quoted as "Descriptive statistics of overall meta-analysis stratified by treatment type" and the Table 3 caption as "Descriptive statistics of individual-level meta-analysis stratified by treatment type". The Results text states that "Individual-level meta-analysis included 311 patients, 143 in the TACE group and 168 in the TARE group", while the header of Table 3 prints "TACE (n = 179)" and "TARE (n = 168)".

## Deterministic Forensic Verification

Six text-against-table comparisons were run with the matched mode of the claim-consistency kernel. Three fail. The text says "61% of patients were BCLC stage A" in the individual-patient cohort, and the Table 3 overall value is 20.4 (tolerance 0.55). The text gives the BCLC stage B share of the overall cohort as 42.1%, and Table 1 prints 42.8 (tolerance 0.10). The text gives 143 patients in the individual-patient TACE group, and the Table 3 header prints 179 (tolerance 1). Three pass: the mean age of 67.8 years matches Table 3, the 2465 patients match Table 1, and the TARE hepatitis C share of 35.2% matches Table 1.

Five hazard ratios quoted in the text were tested against the midpoint of their confidence interval on the log scale, with two decimals: 0.90 (0.70 to 1.16), 1.43 (1.07 to 1.92), 1.36 (1.02 to 1.82), 1.58 (1.13 to 2.21) and 2.08 (1.46 to 2.95). All five pass. The sealed set has 11 checks: 3 findings and 8 that reproduce.

The overall columns of Tables 1 and 3 were also compared with the mean of the two arms, weighted by the printed arm sizes. In Table 1 (1657 and 808), 15 of 19 rows differ by more than the 0.10 rounding allowance. In Table 3, 12 of 16 rows differ at the text sizes (143 and 168) and 9 of 16 at the header sizes (179 and 168). These rows are not sealed, for the reasons given below.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the BCLC stage A share, no rounding or arm reading gives 61%: Table 3 prints 26.4% for TACE, 12.2% for TARE and 20.4% overall. The same paragraph of the text quotes 26.4% and 12.2%, so an overall share of 61% cannot be a combination of the two arms it describes.

For the group size, 143 and 168 sum to the 311 patients stated in the text and the abstract. The Table 3 header sizes, 179 and 168, sum to 347 (derived). If 143 is correct, the header is wrong. If 179 is correct, the total of 311 is wrong in several places. The abstract and the text agree on 311, which favors 143, but the paper does not settle it.

For the BCLC stage B share, the abstract and Table 1 both print 42.8%, and only the Results sentence prints 42.1%. That sentence is the likely place of the error.

## Falsification Checks & Alternative Explanations

Weighted means. A comparison of an overall value with its arms needs the number of patients behind each row. The Methods say that forms collected demographic, liver function and staging data "when available", and the tables print no row-level numbers. Several results suggest that the header sizes are not the row denominators. No whole number of patients out of 168 gives any of the 15 TARE percentages in Table 3, and none out of 808 gives the TARE values of 35.2% (hepatitis C) and 2.3% (Child-Pugh C) in Table 1. The four BCLC shares in the Table 1 overall column sum to 105.2, which is possible only if the rows use different denominators or contain an error. Every overall value also lies between its two arm values, so a different split of patients could produce it. The differences are therefore recorded as inconclusive.

Absolute survival difference. The text and abstract print -0.55 months with a 95% interval of -1.95 to 3.05. The midpoint of that interval is +0.55 (derived). The other two mean differences in the paper, 4.8 (1.3 to 8.3) and 0.27 (-2.43 to 2.97), sit exactly at their midpoints, so a sign error in the first is possible. The available check for a difference tests only whether the estimate lies inside its interval, and it does, so this item is reported but not sealed. The interval includes zero with either sign, so the conclusion of no significant difference would not change.

Other unsealed items. The Table 2 arm sizes sum to 2475 and 1289, against 1657 and 808 in Table 1; the text describes 2465 unique patients, which fits removal of overlap between studies, and the overlap is not printed. The hepatitis C p-value of 0.008 cannot be tested because neither the test nor the counts are printed. The difference in time to progression (4.8 months) is not the difference of the two arm means (17.5 and 9.8), but a pooled difference need not be. The text says sixteen of the studies were "84%" high quality, while 16 of 17 is 94.1% and 16 of 19 is 84.2% (derived); the count is printed as a word and cannot be bound to a check.

Matched context. Each sealed pair describes the same cohort, arm and quantity, and the text cites the table in the same paragraph. No footnote gives another definition or denominator for the values.

## Limitations & Scope of Verdict

The verdict covers only the printed values in the cached source. No patient-level data were used, so the checks cannot say which printed value is wrong. The hazard ratios were tested only for agreement with their intervals, and the survival models were not refitted. Table S1 was not retrieved and the figure values were not examined. The headline impact is recorded as unclear, because the size of the individual-patient TACE group differs between the text and the table and the paper does not say which size the survival analysis used. The two patient shares do not enter any survival estimate.

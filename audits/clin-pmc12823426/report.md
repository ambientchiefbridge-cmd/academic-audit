# Audit Report: Cardiovascular outcomes of semaglutide and tirzepatide for patients with type 2 diabetes in clinical practice.

- Work ID: `clin-pmc12823426`
- Track: `clinical-trials`
- DOI: `10.1038/s41591-025-04102-x`
- PMCID: `PMC12823426`
- Journal: Nature medicine

## Target Work & Canonical Source Anchors

- `pmc_pmc12823426` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12823426&retmode=xml` (SHA-256: `ec2bf8dc9a2fb8d4ef6f2f0c5966b13c6f4cc928d99f8f0cd47e5cad4f27a62d`)
- `ctgov_nct06659744` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT06659744` (SHA-256: `5ee6a873de2264bd91573a888622de201e9d03ccee06861af547ce484a25bfbc`)
- `ctgov_nct07088718` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT07088718` (SHA-256: `891674ec4889637fb70786cef4c01f33c38943efe467372d86039a5a017b6be8`)
- `ctgov_nct07096063` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT07096063` (SHA-256: `a65f4d49ac1bf412ff4ac9633c978191345ba593d6370c17ff95343e578f244a`)

The target is a five-cohort new-user study of semaglutide and tirzepatide in adults with type 2 diabetes and obesity, using US claims data (Medicare, Optum Clinformatics and MarketScan). The paper emulates SUSTAIN-6 and SURPASS-CVOT, expands the eligibility criteria, and compares tirzepatide with semaglutide head to head. The matched expanded populations contain 79,501 patients per semaglutide-sitagliptin arm, 39,152 per tirzepatide-dulaglutide arm and 86,191 per tirzepatide-semaglutide arm. The printed sources audited are the JATS full text of the article (Table 1 and Table 2 and the abstract and results text) and the registrations NCT06659744, NCT07088718 and NCT07096063. The ClinicalTrials.gov records are cached and were not used in any numerical check. Supplementary Tables 1 to 29 were not downloaded.

## Audited Claims & Verbatim Quotes

The audited claims are the printed percentages and counts of Table 1, the Table 2 hazard ratios from the two trial emulations, and three hazard ratios printed in the abstract and results. Each Table 1 check quotes its own row from the JATS table, and the column header quotes supply the arm sizes. Representative quotes are: "Semaglutide ( n = 79,501) Sitagliptin ( n = 79,501)" from the Table 1 header; "Unspecified obesity; n (%) 28,438 (35.7%)" from the BMI class block; "MACE 0.68 (0.60 to 0.77) 0.74 (0.58 to 0.95)" from Table 2; and "a hazard ratio of 0.82 (95% CI 0.74 to 0.91)" from the results. Every quote in the proof was produced by the verified quote tool against the cached JATS file, so the quoted strings match the source text.

## Deterministic Forensic Verification

Ten contingency checks cover 534 printed Table 1 percentages across the six arm columns. For each cell, the count divided by the printed arm n was rounded half-up to the printed decimals. Of the 534 cells, 533 reproduce exactly. The one that does not is the semaglutide arm of the unspecified obesity row, printed 35.7%, where 28,438 / 79,501 = 35.771% (computed) rounds to 35.8%. That check is sealed as a finding. The other nine contingency checks pass. Two of them also test column totals: the gender rows and the four passing BMI class rows, with the five BMI classes as the table, sum to the printed arm n in all six columns (79,501; 79,501; 39,152; 39,152; 86,191; 86,191), computed.

Eleven log-scale midpoint checks cover the Table 2 emulation estimates (eight) and three hazard ratios from the abstract and results. For each, the geometric mean of the printed bounds was compared with the printed estimate, allowing half a unit on each printed value. All eleven are feasible. For example, the SUSTAIN-6 MACE midpoint is sqrt(0.60 x 0.77) = 0.6797 (computed), which rounds to 0.68, and the rounding range is 0.6747 to 0.6847 (computed).

Counted in total, 21 checks were run and sealed: 10 contingency and 11 log-scale midpoint. Of these, 20 reproduce and one is a finding. The finding is FINDING_CONFIRMED, tier 3 (minor rounding), with headline_finding_impact set to does_not_affect_headline.

Rows that were examined and not sealed, with the reason for each:

- Table 1 race rows (all six arms). The semaglutide-sitagliptin arms reproduce on their own block sum of 46,312 (computed), not on the printed n of 79,501. The other four arms reproduce on the printed n (39,152 and 86,191), while their block sums are 24,795 and 60,846 (computed). The table does not state which denominator is used, and the four categories cannot be bound to a two-operand sum. Not sealed. The counts fall 33,189, 14,357 and 25,345 short of the arm n.
- Table 1 region rows (all six arms). The region rows sum to 79,439, 79,438, 39,134, 39,131, 86,133 and 86,133 (computed), each 18 to 63 short of the printed n. Percentages reproduce on the printed n. The paper prints no unassigned region row and does not state that the four regions are exhaustive, so the shortfall is not sealed as a finding.
- Table 1 mean (s.d.) rows and standardized mean differences. These have no kernel mode for means of counts without person-level data, and GRIM is not informative at this n and precision. Untested.
- The results-text ranges for the matched expanded populations (age 59.2 to 69.2 years, female 50.4 to 55.8%, CKD 18.9 to 36.7%). Table 1 gives mean age 59.24 to 63.32 and female percentages 53.5 to 55.8. The stated ranges extend beyond Table 1 and appear to cover cohorts whose tables are in the supplement. Inconclusive.
- Figures 2 to 4 and the Table 2 agreement labels. Not digitised and not tested.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the one finding, the printed count and the printed partition are consistent with each other. The five BMI class counts in the semaglutide arm sum to 79,501 (computed). The printed 35.7% would require a count between 28,343 and 28,422 at that denominator (computed from the rounding interval [35.65%, 35.75%)), so the printed count of 28,438 is 16 to 95 above the range that the printed percentage implies. Equally, the printed percentage would be correct for a denominator between 79,547 and 79,770 (computed), but no denominator of that size is printed and the arm n is 79,501. No benign alternative denominator in the paper reproduces the printed value. A rerun with the printed arm n and 35.7% therefore gives a 0.071 percentage-point gap, which is larger than the half-unit (0.05) of one-decimal rounding.

The sensitivity of the headline result to this cell is nil. The cell sits in a baseline characteristics table and does not enter any hazard ratio. The hazard ratios checked here reproduce within rounding, and the three text hazard ratios are the same figures in the abstract and results.

## Falsification Checks & Alternative Explanations

Each REPRODUCED_CLEAN check quotes the Table 1 caption as its methods statement, and each log-scale midpoint check quotes the propensity score matching sentence from the abstract. The finding check quotes the Table 1 footnote, which defines abbreviations and states no rule for missing BMI data. Alternative explanations for the one finding were considered: a different denominator (none reproduces 35.7% within rounding), a missing-data exclusion (the five BMI classes already sum to the printed n, so no patients are excluded), and a transcription error in the count (the count is consistent with the partition total and with the other arms, so the percentage is the value that differs). The check is therefore reported as a single rounding-level discrepancy.

The race and region rows are the main alternative denominators in this table. Both are listed above as not sealed, since the paper does not state which denominator or which exhaustive partition its authors used.

## Limitations & Scope of Verdict

The verdict covers the printed Table 1 percentages, the printed counts, the Table 2 emulation estimates, and three hazard ratios in the abstract and results. It does not cover the supplementary tables, which were not downloaded, the figure values, the mean rows of Table 1, or the standardized mean differences. The verdict does not assess the validity of the emulation design, residual confounding, or the claims about mortality. The race and region rows are unresolved for the reasons given above. The results-text ranges that extend beyond Table 1 cannot be tested without the supplementary tables. The single finding is a rounding-level discrepancy in one baseline characteristic and does not bear on the primary hazard ratios.

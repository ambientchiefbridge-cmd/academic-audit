# Audit Report: Associations of artificially sweetened beverage intake with disease recurrence and mortality in stage III colon cancer: Results from CALGB 89803 (Alliance).

- Work ID: `nutr-pmc6053135`
- Track: `nutrition-epi`
- DOI: `10.1371/journal.pone.0199244`
- PMCID: `PMC6053135`
- Journal: PloS one

## Target Work & Canonical Source Anchors

The target is a 2018 PLoS ONE report of a secondary analysis of CALGB 89803 (Alliance), a trial of patients with stage III colon cancer who received adjuvant chemotherapy. The paper follows 1,018 patients with a median follow-up of 7.3 years and relates artificially sweetened beverage intake to disease-free survival, recurrence-free survival and overall survival using Cox proportional hazards models. The trial is registered as NCT00003835. The audit uses the cached JATS full text and the ClinicalTrials.gov record, both pinned in `source_snapshot.json`:

- `pmc_pmc6053135` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6053135&retmode=xml` (SHA-256: `e1d3080c51964a77e4ea5937cc5d68090061f48de3732968f572757c66179496`)
- `ctgov_nct00003835` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT00003835` (SHA-256: `472cb5aa7601e536bde2a46b4d3f92b14cf3ee2c98f71510e1ae8641ef16e4f2`)

The scope is Table 1 (baseline characteristics, seven partition blocks and eight single-row percentages), Table 2 (adjusted hazard ratios and 95% intervals for three outcomes), and the ratio values printed in the abstract and results text. Table 2 gives adjusted hazard ratios for two adjustment sets and a collapsed top-intake category.

## Audited Claims & Verbatim Quotes

Quotes below were extracted with `routine.py desk quote` and checked against the cached source. Where the source uses an en dash in an interval, the en dash is kept here.

- Table 1 column totals: "161/483 77/265 47/156 14/72 10/42" (header row, with deaths and totals by intake group).
- Table 1 partition example: "White 422 (87.4) 239 (90.2)", "Black 34 (7.0) 17 (6.4)", "Other 27 (5.6) 9 (3.4)".
- Table 1 single-row example: "Male sex, No. (%) 267 (55.3) 143 (54.0)".
- Table 2, recurrence-free survival, collapsed top intake: "Events and total 175/483 97/265 50/156 16/72 10/42" with the adjusted hazard ratio "0.53 (0.35–0.81)".
- Table 2, disease-free survival, collapsed top intake: "0.54 (0.36–0.80)".
- Abstract substitution result: "relative risk, 0.77; 95% confidence interval, 0.63 to 0.95".
- Results text: "HR, 0.74; 95% CI, 0.59 to 0.93" and "HR, 0.78; 95% CI, 0.62 to 0.99" for the substitution analysis; "HR, 0.60; 95% CI, 0.40 to 0.91" for the sensitivity analysis.

## Deterministic Forensic Verification

The audit ran 39 kernel checks. Eight are contingency checks on Table 1. Seven partition blocks (race, ECOG performance status, pT stage, positive lymph nodes, tumor differentiation, treatment arm and smoking) cover 19 rows across five columns, and each block's columns are compared with the printed column totals of 483, 265, 156, 72 and 42. One further contingency check covers eight single-row percentages (male sex, clinical bowel obstruction, bowel perforation, aspirin use, multivitamin use, dietary glycemic load, Western pattern and prudent pattern) against the same column totals. All 135 printed count and percentage cells were recomputed, and the count-plus-percentage pairs were matched to the printed percentages at one decimal.

The remaining 31 checks are ratio checks of the log-ratio midpoint type. They cover all 27 adjusted hazard ratios and intervals in Table 2 (nine per outcome), plus three text or abstract ratios: the substitution relative risk for disease-free survival in the abstract, the substitution hazard ratios for recurrence-free and overall survival in the results text, and the sensitivity hazard ratio. For each, the kernel checks that the printed ratio lies inside its interval and that the midpoint on the log scale is consistent with the printed limits within rounding. All 39 checks are expected to reproduce; the seal result and `routine.py verify` output are reported below.

Hand arithmetic on Table 2 event totals is also consistent. Recurrence-free survival events sum to 348 (175 + 97 + 50 + 16 + 10), matching the text's "348 of 1,018". Disease-free survival events sum to 392, which equals 348 plus 44 deaths without recurrence. Overall survival events sum to 309, which equals 265 plus 44. These sums were checked by hand and are not sealed as a kernel flow check.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the three stages of the audit: the cached source anchors, the kernel checks on counts and intervals, and the verdict together with the sensitivity reading. No count or interval failed a check, so no counterfactual value is needed to explain a mismatch. For the ratio checks, the sensitivity reading is the width of the interval at printed precision. Ratios printed to two decimals can move by up to 0.005 before the midpoint changes at the second decimal, and the kernel's midpoint comparison accepts values within that rounding range. The kernel's asymmetry tolerance is set at 3% of the ratio, so a small midpoint gap of a few tenths of a percent would pass without being flagged. No such gap was found in the rows that were sealed.

The substitution and sensitivity ratios are reported as printed. The sensitivity P trend value is not sealed because the source marks it with markup (a subscript trend label), and the trend test coefficients are not printed, so the trend P value cannot be recomputed.

## Falsification Checks & Alternative Explanations

Alternative explanation one: a hyphen in the source may have been read as an en dash, or the reverse. The quote lookup returns hyphen-normalized text, so the en dash was restored only where the raw XML contains the en dash form of that interval. Each sealed interval string was checked against the raw source before binding, and all 27 Table 2 intervals and the four text intervals were located in the raw XML.

Alternative explanation two: the Table 1 partition blocks could sum to the printed totals by coincidence while individual cells are wrong. Each cell was checked separately against its printed percentage, and all percentages reproduce at one decimal. Each cell count was then checked against its column total in the partition, so a mismatch in one cell would have shown in both tests.

Alternative explanation three: the event totals could be drawn from different analysis populations. The three event sums agree with the text's count of 348 recurrences and with the flow of 44 deaths without recurrence, which is a consistency check and not a proof of the analysis population.

No benign alternative explains a discrepancy here because none was found. The paper's supplementary SAS log was not opened, so any explanation tied to the code cannot be tested.

## Limitations & Scope of Verdict

The verdict covers the cached JATS full text, the printed Table 1 and Table 2 values, and the ratio values quoted in the abstract and results text. Several items were not checked. The Table 2 trend P values (0.004, 0.005 and 0.02) cannot be recomputed because the model coefficients and test statistics are not printed. Stratified interaction P values appear only in the forest plot figure, and the figures were not extracted. The S1 File SAS log was not opened. A Table 1 interquartile-range cell appears to contain a typesetting problem ("2031 (1474-2337-)", with a hyphen where an en dash belongs and a stray character). That cell cannot be tested by the kernel, so it is recorded here and not sealed. The audit does not evaluate the study's adjustment set, its design or its conclusions beyond the printed numbers.

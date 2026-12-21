# Audit Report: [(99m)Tc]Tilmanocept Accurately Detects Sentinel Lymph Nodes and Predicts Node Pathology Status in Patients with Oral Squamous Cell Carcinoma of the Head and Neck: Results of a Phase III Multi-institutional Trial.

- Work ID: `clin-pmc4565859`
- Track: `clinical-trials`
- DOI: `10.1245/s10434-015-4382-x`
- PMCID: `PMC4565859`
- Journal: Annals of Surgical Oncology

## Target Work & Canonical Source Anchors

- `pmc_pmc4565859` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=4565859&retmode=xml` (SHA-256: `e85f27c0475e6d9b116d57205d0f6262514040df052de80b8d09efb1aa2dbc45`)
- `ctgov_nct00911326` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT00911326` (SHA-256: `76f3b0fdd6504965970aba07f152444e681516c14a026b41ac018533aafa08e7`)

The target is a single-arm, open-label, multicenter phase III trial (ClinicalTrials.gov NCT00911326) of a receptor-targeted radiopharmaceutical used for sentinel lymph node biopsy in oral and cutaneous head and neck squamous cell carcinoma. The article reports 101 enrolled patients, 16 of whom withdrew before injection or surgery, leaving 85 injected patients and an intent-to-treat (ITT) population of 83 who underwent biopsy and neck dissection. The primary endpoint is the false negative rate. Pathology-positive patients number 39 in the ITT population. The article was received 24 October 2014 and published 11 February 2015 according to the editorial metadata in the JATS record. The trial registry record lists a study start of May 2009 and a primary completion of August 2013.

## Audited Claims & Verbatim Quotes

The audited numbers are the printed patient-count tables (Table 1 patient characteristics, Table 3 classification and performance metrics, and Table 4 tumor location and timing), the Table 2 node counts, and the rates stated in the text. The quotes below were extracted with `desk.py quote` and are used only as source locators and methods anchors.

- Table 1 title and counts: "Patient characteristics: ECOG status, tumor staging, and tumor location", with cutaneous n = 6, intraoral n = 79 and overall n = 85.
- Table 3 performance rows: "False negative rate 0.0256", "Negative predictive value 0.9778", "Overall accuracy 0.9880".
- Methods definition of the false negative rate: "The FNR is the ratio of false negatives to the sum of true positives plus false negatives."
- Methods on secondary endpoints: "Point estimates for secondary endpoints were the observed rate; 95 % exact binomial CIs were calculated."

Figure 1 is a three-dimensional SPECT/CT reconstruction of one patient. No value was read from that image, and it is not used in any check.

## Deterministic Forensic Verification

Rows run: 25 printed percentages, plus the row and column totals of the tables they describe. Rows sealed: 4 contingency checks (chk-1 through chk-4) covering 23 of the 25 percentages. The other two percentages were recomputed and are listed below as not sealed. Rows released: 0.

- chk-1 (false negative rate, one row of Table 3 counts [38, 1] with the printed denominator 39): 1/39 = 2.56 percent, matching the printed 2.56 percent in the abstract. The printed table gives the same rate as the proportion 0.0256.
- chk-2 (Table 1 T stage, rows cutaneous and intraoral [0, 6, 0, 0] and [26, 40, 7, 6]): row totals 6 and 79, column totals 26, 46, 7 and 6, and nine printed percentages (four intraoral, four overall, and the cutaneous 100 percent). All reproduce at the printed decimal.
- chk-3 (Table 1 ECOG status): row totals 6 and 79, column totals 58, 22 and 5, and eight printed percentages. All reproduce.
- chk-4 (Table 1 M stage): row totals 6 and 79, column totals 84 and 1, and five printed percentages. All reproduce.

Printed, derived and figure values. Every count in the checks is printed. Every percentage was recomputed from printed counts. The rounding bounds and the sums were computed by the author of this bundle from the printed values. No value was read from a figure.

Rows recomputed but not sealed. The abstract and Table 3 also give a negative predictive value of 97.8 percent (44/45 = 97.78) and an overall accuracy of 98.8 percent (82/83 = 98.80). Both reproduce at the printed precision. They are not sealed because the denominator 45 and the numerator 82 are not printed anywhere in the article, so no source cell can bind them. The text states a one-sided exact binomial p of 0.0205 for the null hypothesis that the false negative rate is at least 0.14. Recomputing P(X <= 1) for n = 39 and p = 0.14 gives 0.0205, which matches. The text and table also give a 95.03 percent interval of 0.0006 to 0.1349. A two-sided Clopper-Pearson interval at alpha = 0.0497 gives 0.0006 to 0.1349, which matches. No kernel check type in `desk.py schema` runs an exact binomial test, so neither result is sealed.

Conservation checks were not counted. Table 2 splits the 323 sentinel lymph nodes into 67 pathology-positive and 255 pathology-negative nodes. These sum to 322. The non-sentinel split of 21 positive and 2,802 negative nodes sums to the printed 2,823. Because one sibling split fails, no Table 2 conservation or raw-mean check is counted. The raw means reproduce from the counts over 83 patients (3.9, 0.8, 3.1, 34.0, 0.3 and 33.8), and those are listed under near-threshold rows below.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The false negative rate depends on one patient. With one false negative among 39 pathology-positive patients, the rate is 2.56 percent. If one true positive were instead a false negative, the count would be two of 39, giving 5.13 percent, which would not reproduce the printed value. The negative predictive value would fall from 44/45 = 97.78 percent to 44/46 = 95.65 percent, and accuracy from 82/83 to 81/83 = 97.59 percent. A count of zero false negatives would give 0.00 percent. These alternatives were computed to show sensitivity only and are not findings.

Rounding bounds for each printed value were computed as the half-unit interval at the printed decimal. The false negative rate of 2.56 has an admissible interval of 2.555 to 2.565, and the exact value 2.5641 sits 0.0009 below the upper edge. The accuracy of 98.80 has an interval of 98.795 to 98.805, and the exact value 98.7952 sits 0.0002 above the lower edge. The NPV of 97.78 has an interval of 97.775 to 97.785, and the exact value 97.7778 sits 0.0028 above the lower edge.

## Falsification Checks & Alternative Explanations

Alternative denominators were tested. The false negative rate uses 39 pathology-positive patients. The five cutaneous patients had no positive nodes, so an analysis restricted to intraoral patients leaves the rate unchanged. The text says the same. The negative predictive value uses 45 patients with negative or no sentinel nodes, which matches the printed row label.

Time-of-surgery counts in Table 4 give 22 same-day and 16 next-day pathology-positive patients, a total of 38. The overall positive count is 39. The table footnote states that time of surgery was missing for one patient, which accounts for the difference. The sentinel-node-detected counts by timing (40 and 40) plus the missing patient give the printed 81 detections. These reconcile and were not counted as checks.

Registry timing was flagged by the precheck as a lead. The registry record was posted about 27 days after the start date, within the 90-day window, and the last update was 372 days after completion. No registry endpoint comparison was run, so this lead is not a finding.

## Limitations & Scope of Verdict

The verdict covers only the printed counts and percentages in Tables 1, 3 and 4, and the rates stated in the text that map onto Table 3. It does not assess the trial design, the surgical or pathology procedures, the choice of comparator, or whether the stated primary endpoint was prespecified. Table 2 is not counted because of the node-count gap described above. The exact binomial p-value and the confidence interval were recomputed but not sealed, because no kernel check type covers them. Figure 1 was not used. No supplement was found, and no individual-level records were available.

Discrepancy not counted. Table 2 reports 323 sentinel lymph nodes, but the positive (67) and negative (255) counts sum to 322. This one-node gap is shown here and is not sealed as a finding. The bundle contract in AGENTS.md treats kernel-failing sums as findings, while the routine brief excludes single-cell discrepancies that other cells contradict. The routine brief was followed, and the conflict is flagged for the reviewer.

The verdict is REPRODUCED_CLEAN on four substantive checks. The bundle makes no claim about intent, and the discrepancy above is stated only as a count that does not reconcile.

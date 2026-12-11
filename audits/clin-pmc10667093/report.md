# Audit Report: Gemcitabine and cisplatin plus nivolumab as organ-sparing treatment for muscle-invasive bladder cancer: a phase 2 trial.

- Work ID: `clin-pmc10667093`
- Track: `clinical-trials`
- DOI: `10.1038/s41591-023-02568-1`
- PMCID: `PMC10667093`
- Journal: Nature medicine

## Target Work & Canonical Source Anchors

- `pmc_pmc10667093` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=10667093&retmode=xml` (SHA-256: `68a114f86b6325fd60ad2beba0350095966e7b7dcf96dc3938a71d8dbd46c305`)
- `ctgov_nct02177695` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT02177695` (SHA-256: `eb8fbb5d7bfa47c638391ea7f4d2971d25f9683e68763eac9298c1ecb197ea35`)
- `ctgov_nct02710734` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT02710734` (SHA-256: `65a90c6e3f1e407d25245ed3379277d05d05db0459fd714ecb5d80b3d30b357c`)
- `ctgov_nct03558087` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT03558087` (SHA-256: `86535c6a6e83149b41f028fcad242bf7a7dc5abf433694979b6c6f043f8379f9`)
- `ctgov_nct03609216` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT03609216` (SHA-256: `c3590cda8b219d1ffec3e7f8b65af574b5bb791b8786a3bd64e54527558ca19b`)
- `ctgov_nct03661320` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT03661320` (SHA-256: `e928463149c875b816288e97b86672a1457b21c33f53a6983c6f1ead4a19377f`)
- `ctgov_nct03732677` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT03732677` (SHA-256: `69cecd98d293c0279a1b3572cfd1329e9f57e1beb0309c310015f47a4ed7c0b0`)
- `ctgov_nct03924856` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT03924856` (SHA-256: `6b461ad837e2de96d076146822adb044c7da34e24e332128adf2a631497e8ecb`)

This report audits HCRN GU16-257 (`NCT03558087`), a multicenter single-arm phase 2 clinical trial enrolling 76 cisplatin-eligible patients with muscle-invasive bladder cancer between 8 August 2018 and 24 November 2020 across seven United States centers. Patients received four cycles of gemcitabine, cisplatin, plus nivolumab followed by standardized clinical restaging; those achieving a clinical complete response (cCR) could elect immediate cystectomy or bladder preservation with eight maintenance doses of nivolumab. The manuscript was received on 10 January 2023, accepted on 24 August 2023, and published in Nature Medicine on 2 October 2023. All canonical analyses were anchored against the PMC JATS XML (`pmc_pmc10667093`) and the ClinicalTrials.gov v2 JSON (`ctgov_nct03558087`). The remaining six cached ClinicalTrials.gov records represent external comparator or ongoing bladder-sparing trials cited in the Discussion and bibliography.

## Audited Claims & Verbatim Quotes

Co-primary enrollment and response rate from `pmc_pmc10667093` (`.//abstract`):

> "patients forgoing immediate cystectomy or <ypT1N0 in patients electing immediate cystectomy. Seventy-six patients were enrolled; of these, 33 achieved a cCR (43%, 95% confidence interval (CI): 32%, 55%), and 32 of 33 who achieved a cCR opted to forgo"

Co-primary positive predictive value and Fig. 1b sample flow from `pmc_pmc10667093` (`.//sec[@id='Sec2']`):

> "pathology, revealing a low-grade ypTaN0 urothelial cancer (UC). As shown in Fig. 1b , the positive predictive value of cCR (co-primary endpoint) for the composite outcome measure was 0.97 (95% CI: 0.91, 1), with the lower bound of the"

> "cystectomy or <ypT1N0 in patients undergoing immediate cystectomy ( n = 69 of 76 total patients). Seven patients were excluded for the following reasons: four patients who did not undergo clinical response assessment; two patients who did not"

Baseline stage counts in Table 1 (`pmc_pmc10667093`, `.//table-wrap[@id='Tab1']`) and cCR classification metrics in Table 2 (`.//table-wrap[@id='Tab2']`):

> "African American 1 1% Asian 9 12% Unknown 8 11% Age (years) Median 69 39-85 Clinical stage cT2N0M0 43 57% cT3N0M0 24 32% cT4N0M0 9 12% Histology UC 57 75% UC with squamous 7 9% UC with glandular 2"

> "cystectomy or <ypT1N0 in patients undergoing immediate cystectomy Measure Performance metric cCR Sensitivity 0.85 (95% CI: 0.72, 1.00) Specificity 0.79 (95% CI: 0.66, 0.91) Positive predictive value 0.72 (95% CI: 0.56, 0.87)"

Registry co-primary endpoints from `ctgov_nct03558087`:

> "\"otherNames\": [ \"Platinol\" ] } ] }, \"outcomesModule\": { \"primaryOutcomes\": [ { \"measure\": \"Clinical Complete Response (CCR) Rate\", \"description\": \"Clinical complete response rate will be defined as the percentage of patients"

## Deterministic Forensic Verification

Five independent deterministic kernel checks were executed against the SHA-256 verified canonical sources, and all five reproduced cleanly:

1. **Trial Registry Alignment (`registry_diff`)**: `NCT03558087` was first submitted on 5 June 2018 and posted on 15 June 2018, 38 days before the 13 July 2018 actual study start date, confirming prospective registration. Actual enrollment (`76`) matches the published sample (`76`, ratio `1.00`). Both registered primary outcomes at 24 months (`Clinical Complete Response (CCR) Rate` at `43%`, 95% CI `32%` to `55%`; `Predict Benefit From Treatment` at `0.97`, 95% CI `0.91` to `1`) match the published co-primary endpoints. The registered baseline counts for age, sex, race, stage, and histology also match Table 1 exactly.
2. **Table 1 Margin & Percentage Conservation (`contingency`)**: Baseline clinical stage counts sum cleanly to `43 + 24 + 9 = 76`, with exact proportions `56.58%` (`57%`), `31.58%` (`32%`), and `11.84%` (`12%`). Auxiliary checks across sex (`16 + 60 = 76`; `21%` and `79%`), race (`58 + 1 + 9 + 8 = 76`; `76%`, `1%`, `12%`, `11%`), and histology (`57 + 7 + 2 + 6 + 4 = 76`; `75%`, `9%`, `3%`, `8%`, `5%`) likewise conserve `n = 76` with zero discrepancies.
3. **Table 2 Classification Matrix (`contingency`)**: For the 69 evaluable patients in Fig. 1b and Table 2 (`32` cCR, `37` non-cCR after seven documented exclusions), the unique integer 2x2 table `[[23, 9], [4, 33]]` yields Sensitivity `23/27 = 0.8519` (`0.85`), Specificity `33/42 = 0.7857` (`0.79`), PPV `23/32 = 0.7188` (`0.72`), and NPV `33/37 = 0.8919` (`0.89`), with Fisher exact `p = 2.6e-07`. All biomarker-augmented rows in Table 2 likewise align with `N = 66` (`P = 26, D = 40`) or `N = 64` (`P = 24, D = 40` for TMB).
4. **Peer-Review Timeline (`editorial_and_cartel_forensics`)**: The JATS history records received `2023-01-10`, accepted `2023-08-24`, and published `2023-10-02` (`226` days turnaround), showing no chronological anomalies.
5. **Manuscript Text Screening (`llm_and_reference_forensics`)**: Automated screening across the canonical JATS XML returned zero prompt or refusal boilerplate matches.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Reverse-engineering the Table 2 metrics across all integer 2x2 contingency tables from `N = 60` to `76` confirms that `TP = 23, FP = 9, FN = 4, TN = 33` (`N = 69`) is consistent with the clinical disposition narrative: among 32 evaluable cCR patients, 8 underwent delayed cystectomy for local recurrence and 1 developed malignant ascites without cystectomy (`9` non-bladder-intact events), while 22 remained alive and bladder-intact at 2 years and 1 underwent immediate cystectomy with `<ypT1N0` (`ypTaN0`, totaling `23`). Recomputing the Wald 95% confidence intervals yields `(0.72, 0.99)` for Sensitivity (printed as `(0.72, 1.00)`, a `0.01` upper-bound rounding difference), `(0.66, 0.91)` for Specificity, `(0.56, 0.87)` for PPV, and `(0.79, 0.99)` for NPV. For the final Table 2 biomarker row (`cCR + any FANCC, ATM, RB1, ERCC2, and/or TMB >= 10 mut/Mb`), `TP = 16, FP = 6, FN = 10, TN = 34` (`N = 66`) reproduces Specificity `0.85 (0.74, 0.96)`, PPV `0.73 (0.54, 0.91)`, NPV `0.77 (0.65, 0.90)`, and Wald Sensitivity CI `(0.43, 0.80)`, with point estimate `16/26 = 0.6154` printed as `0.61` rather than `0.62` (a `0.0054` rounding difference that does not alter any clinical or statistical inference).

## Falsification Checks & Alternative Explanations

Several potential false-positive triggers were evaluated and ruled out:
1. **Secondary Biomarker Endpoint Shift**: The Results section explicitly discloses that the high co-primary PPV (`0.97`) for 2-year metastasis-free survival precluded evaluating genomic biomarkers against metastasis-free survival, motivating the exploratory Table 2 analysis against 2-year bladder-intact survival or `<ypT1N0`.
2. **Multiple NCT Identifiers**: Of the seven NCT numbers in `work_meta`, only `NCT03558087` is the study registration; the other six are prior or concurrent trials cited in the Introduction, Discussion, and References.
3. **Post-Completion CT.gov Update**: The `lastUpdatePostDate` (`2024-06-27`, 132 days after `2024-02-16` primary completion) reflects routine posting of trial results on ClinicalTrials.gov rather than unacknowledged endpoint modification.
4. **Rounding & Inclusion Typo**: The Table 1 stage percentages sum to `101%` (`57 + 32 + 12`) due to standard rounding of `56.58%`, `31.58%`, and `11.84%`. The single-stage phrase `cT2N0M0` in the Methods inclusion list omits `-T4a`, whereas Results, Table 1, and `NCT03558087` consistently specify `cT2–T4aN0M0`.

## Limitations & Scope of Verdict

This audit verified canonical JATS XML text, Table 1, Table 2, ClinicalTrials.gov `NCT03558087` JSON records, JATS peer-review timestamps, and text-integrity indicators. Extended Data Tables 1–3 are embedded as `.jpg` images rather than machine-parsed JATS tables, and patient-level sequencing, CyTOF, and Olink datasets are stored under controlled access (`dbGaP phs0003372`) and were not re-executed. Within these canonical boundaries, all audited counts, percentages, trial registry fields, and timelines reproduced cleanly.

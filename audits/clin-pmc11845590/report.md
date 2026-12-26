# Audit Report: Immune checkpoint inhibitors plus debulking surgery for patients with metastatic renal cell carcinoma: clinical outcomes and immunological correlates of a prospective pilot trial.

- Work ID: `clin-pmc11845590`
- Track: `clinical-trials`
- DOI: `10.1038/s41467-025-57009-z`
- PMCID: `PMC11845590`
- Journal: Nature communications

## Target Work & Canonical Source Anchors

- `pmc_pmc11845590` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=11845590&retmode=xml` (SHA-256: `30ea9fc4cf7aa0033ee0d6071ff7a58e8b486274d8dfb50d060b0cce11cbddcc`)
- `ctgov_nct02210117` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT02210117` (SHA-256: `a4099bfd0c1b3ea8713516c56a52918a09dda8aa2654f7aa790e2e068f54f9be`)

The paper reports a non-comparative pilot trial of nivolumab, nivolumab plus bevacizumab, or nivolumab plus ipilimumab for six weeks, followed by cytoreductive nephrectomy, metastasectomy, or post-treatment biopsy, in patients with metastatic clear cell renal cell carcinoma. The Results describe 104 analysed patients (Table 1 arms of 29, 45 and 30), 43 surgical patients and 36 biopsy patients (Table 2). The canonical text is the main-text JATS record. The supplementary files and the figure images were not retrieved, so every value that appears only in a figure or supplement is marked as not retrieved in the sections below.

## Audited Claims & Verbatim Quotes

The audited numeric claims are the printed counts and percentages in Table 1 (grade 3 or higher treatment-related adverse events, 37 event rows across the total and three arms) and Table 2 (surgical details, five blocks). Each block was checked against its printed denominator: the arm sizes 29, 45 and 30 in the Table 1 header, the surgical n of 43 in the Table 2 header, and the footnote n of 39 for the cytoreductive nephrectomy percentages. The Table 1 header reads that the total is N = 104 and gives the arm sizes Nivo n = 29, Nivo+Bev n = 45 and Nivo+Ipi n = 30. Table 2 prints a surgical n = 43 and a footnote stating that the percentages for cytoreductive nephrectomy patients use n = 39. The text claims tested against these tables are the 43 / 36 / 25 allocation summing to 104, the 90-day surgical complication figure of 14% (6 of 43), and the 39 and 4 split of surgery types. Claims that depend on figures or supplementary tables are listed in the inventory with their reasons and are not counted as checks.

## Deterministic Forensic Verification

Six contingency checks were sealed as REPRODUCED_CLEAN:

- chk-1 (Table 1): 37 adverse-event rows, each with the three arm counts, the printed row total and the printed percentages for the total and the three arms. The three arm counts sum to the printed total in every row. Of 148 percentage cells, 103 printed percentages could be read from the cached JATS and were tested; the other 45 cells contain a superscript "44" in the XML where the percentage would be, and they are not tested (see Limitations).
- chk-2 (Table 2, ICT therapy): nivolumab 14 (33%), nivolumab plus bevacizumab 16 (37%), nivolumab plus ipilimumab 13 (30%), sum 43.
- chk-3 (Table 2, surgery type): cytoreductive nephrectomy 39 (91%) and metastasectomy 4 (9%), sum 43.
- chk-4 (Table 2, cytoreductive nephrectomy approach): open 23 (59%) and laparoscopic 16 (41%), sum 39 matching the footnote n.
- chk-5 (Table 2, cytoreductive nephrectomy procedures): included thrombectomy 9 (23%) and included RPLND 18 (46%), each against the footnote n of 39.
- chk-6 (Table 2, complications): 90-day postoperative complications 6 (14%) against n = 43.

Every printed percentage was recomputed as count divided by denominator and rounded half-up to the printed precision. All 113 percentages that were tested reproduce. The largest gap between the exact value and the printed integer is 0.444 points (4.44 printed as 4). The closest value to a rounding boundary is 4.444 for amylase increased in the nivolumab plus bevacizumab arm, 0.056 points below the half-unit boundary at 4.5. Substantive checks sealed: 6. The table in this audit has no p values, so the nhst and regression kernels were not used.

The leads script flagged two entries, thrombectomy 9 (23%) and RPLND 18 (46%), against a column of n = 43. Both percentages reproduce on the footnote denominator of 39 (9/39 = 23.1%, 18/39 = 46.2%), so they are explained by the footnote and are tested in chk-5. No other lead was reported.

Text claims checked by arithmetic (not sealed as kernel checks): 43 + 36 + 25 = 104; 17 + 3 + 5 = 25 for discontinuations; 20 + 18 = 38 for single-cell RNA sequencing; 105 randomized less one untreated nivolumab patient equals 104. All of these match the printed values.

Discrepancies seen but not sealed:

- Whole exome sequencing counts: the Methods state that tumour samples from 42 patients were processed for WES, while the Results state WES was performed on available tumour samples (n = 58). The two sentences do not state whether they describe the same set of samples, so no kernel comparison was run.
- Best overall response: the main text prints 34% for all patients and 45%, 36% and 30% by arm. A weighted average of those arm values using the arm sizes of 29, 45 and 30 gives 36.8%, which differs from 34%. The response denominators are not printed in the main text, so the comparison is inconclusive and was not sealed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the sealed tables, a printed value would change only if the count or denominator in its row were different. Each tested percentage reproduces exactly at its printed precision, so no alternative denominator is needed. The sensitivity to rounding is small: the smallest margin between an exact value and the nearest half-unit boundary is 0.056 points (amylase, 2 of 45 printed as 4%), so a count one unit different would change that printed value. For the 45 untested cells, the count is printed and the percentage is not recoverable from the XML, so no counterfactual value is stated for them. The surgery subgroup response rates are not recomputed because their denominators are not printed.

## Falsification Checks & Alternative Explanations

The rule that the arms partition the 104 patients was tested on every adverse-event row. An alternative explanation for any row total that differs from the sum of arms would be a patient counted in two arms or in none. No such row exists among the 37 rows.

The alternative denominator for thrombectomy and RPLND (43 surgical patients) was run and does not reproduce (9/43 = 20.9%, 18/43 = 41.9%). The footnote explicitly assigns those percentages to the 39 cytoreductive nephrectomy patients, so the footnote denominator is the one that reproduces the printed values.

The 36.8% derived from the arm-weighted response values is a comparison, not a finding. Its denominators are unstated, so an alternative response denominator (for example, patients with imaging at 12 weeks) could produce the printed 34%. For that reason the response comparison is reported as inconclusive.

The WES discrepancy has two possible explanations that the text does not rule out: a methods sentence that describes an earlier processing batch, or a results sentence that counts samples available for analysis rather than samples processed. Neither can be chosen from the printed text.

The trial's design statements (n = 30 randomized to nivolumab, one patient excluded, n = 29 in Table 1) are consistent with the printed values under the stated exclusion.

## Limitations & Scope of Verdict

The audit used the cached main-text JATS record and the ClinicalTrials.gov record. The supplementary material (Supplementary Tables 1 to 8, Supplementary Figures 1 to 10, Supplementary Data 1, source data) was not retrieved, and figure images were not used. Response rates, survival medians, confidence intervals, the 2-year survival of 84%, and the immune-monitoring frequencies were not recomputed, because their denominators or individual-level data are not printed in the main text.

In the XML, 45 of the 148 Table 1 percentage cells contain a superscript "44" in place of a printed percentage. Their counts are printed and were tested; their percentages cannot be read from the XML and were not tested. This is a property of the cached source, not a finding about the trial.

The verdict is limited to the tested cells: 6 contingency checks, 113 printed percentages, and the arithmetic reconciliations in the Results. It does not assess the trial's safety conclusions, its survival analysis, or its immunological analysis, which depend on data not printed in the main text.

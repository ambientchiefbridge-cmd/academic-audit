# Audit Report: Procedural learning worsens with OSA severity in older adults and is insensitive to short exposure supplemental oxygen therapy.

- Work ID: `clin-pmc12674969`
- Track: `clinical-trials`
- DOI: `10.1016/j.sleep.2025.106821`
- PMCID: `PMC12674969`
- Journal: Sleep medicine

## Target Work & Canonical Source Anchors

- `pmc_pmc12674969` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12674969&retmode=xml` (SHA-256: `5f785bd387d28d268bc723e381dc4b10269b20b77f20e9a35757764e7e85586a`)
- `ctgov_nct05094271` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT05094271` (SHA-256: `4a500d0f7134ca6a985fb44b54df6d747d6f6afb262cd84746b94f64b5a94186`)

The target is a crossover study in which 65 adults aged 65 and older with obstructive sleep apnea each completed two overnight polysomnography nights, one on nocturnal oxygen supplementation (NOS, 2 L/min by nasal cannula) and one on room air, in randomized order. The paper reports a motor sequence task (MST) overnight change, a word-pairs recall change, the apnea-hypopnea index (AHI), and endotype traits. The registry record for the parent study, NCT05094271, was retrieved from the cache. Its outcome modules were compared with the paper's description of its outcomes. Figure 1 was not used for any value in this report.

## Audited Claims & Verbatim Quotes

The Methods state: "The primary outcome measure was the overnight change in plateau performance, calculated as the percent increase in plateau performance between the evening and morning sessions."

The Results state: "Another primary aim of this investigation was to understand whether NOS treatment could mitigate cognitive deficiencies associated with the OSA."

The Results state the NREM AHI means: "The mean NREM AHI was 37.7 events/hour (SD = 20.3) at room air condition compared to 32.9 events/hour (SD = 19.7) at NOS condition."

The registry record lists the primary outcomes "Apnea Hypopnea Index - Crossover", "Loop Gain (LG) - Crossover", and "Neuroimaging - BRAAK12 tauPET". The registry's detailed description reads: "We will focus on respiratory outcomes (primary outcome: apnea hypopnea index) but also assess sleep dependent memory consolidation on word pairs task given the major impact in the elderly."

Table 3 prints the GEE row "Treatment [Ox] -5.38 3.79 -1.42 0.16", and Table 1 prints "Sex (female) 14 (41.2 %) 17 (54.8 %) 0.32 31 (47.7)".

## Deterministic Forensic Verification

Four comparisons were run with `python tools/desk.py` kernel types. Three returned REPRODUCED_CLEAN and are the counted checks. The fourth, a registry comparison, raised a divergence flag; on review it was removed from the verdict and is reported below as an uncounted discrepancy.

1. `nhst` (z, Table 3, Treatment [Ox] row): printed Z -1.42 and p 0.16. Derived Z from the printed estimate and SE is -5.38/3.79 = -1.4195, with bounds -1.423 to -1.416. The two-sided normal p is 0.1556 (bounds 0.1547 to 0.1568), which rounds to the printed 0.16.
2. `contingency` (Table 1, sex by arm): the 2x2 table is 14 and 20 against 17 and 14, with row totals 34 and 31. Printed percentages 41.2 and 54.8 reproduce (14/34 = 41.18; 17/31 = 54.84). Fisher exact two-sided p is 0.3249, matching the printed 0.32. Pearson chi-square gives 0.2707 and Yates gives 0.3937, neither matching.
3. `regression_consistency` (Table 3, screening AHI row): estimate 0.62, SE 0.07, Z 9.10. Derived Z is 0.62/0.07 = 8.857, with bounds 8.20 to 9.62 that include the printed value.
4. Registry comparison (NCT05094271, not counted): the paper's MST overnight change has token Jaccard overlap 0.00 with each of the three registered primary outcome titles. The paper's AHI claim overlaps the registered AHI title at 0.33. The kernel minimum-overlap test uses a threshold of 0.25, and the paper does not disclose the divergence.

Values in this section are printed (Tables 1 and 3, registry fields), derived (all Z, p, percentage, and overlap values), or from the registry record. No value was read from a figure image.

Several printed values were checked and not counted as defects. In Table 2 the printed Vcomp change of -5.1 does not equal the difference of the printed means (0.41 and -4.38, derived difference -4.79, bounds -4.80 to -4.78), and Table 2 does not print its N. In Table 4 the printed MST change of -0.4 has the opposite sign to the difference of the printed condition means (1.1 minus 0.73 = 0.37, bounds 0.315 to 0.425), and those means use N = 58 and 55 while the paired change uses N = 51. The Table 1 age p-value of 0.55 is not reproduced: a two-sample normal approximation gives 0.37 for both Welch (t = 0.91) and pooled (t = 0.90) tests, and the Methods do not name the Table 1 test. The Table 1 APOE4 percentage for oxygen-then-air is 16.7 percent, but 5/31 = 16.1 percent; 16.7 percent corresponds to 5/30. The NREM 3 SD is 8.7 in the Results text and 8.9 in Table 1.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The registry-divergence result depends on whether the registered outcome set contains a counterpart for the MST outcome. Under the registry record as cached, it does not. The kernel's overlap value for the MST claim is 0.00 against every registered title, below the 0.25 threshold. If the registry record listed an MST or word-pairs primary outcome, the overlap for that claim would rise and the divergence flag would not be raised by this test.

For the AHI claim, the registry's mean values for oxygen (34.9, SD 18.1) and room air (39.6, SD 18.7), with n = 65 each, differ by -4.7, the same as the paper's printed AHI difference. The paper's reported AHI means of 37.7 and 32.9 are described in the text as NREM AHI, and they differ from the registry means by 1.9 and 2.0. The registry record does not state whether its AHI is total or NREM, so this offset is not interpreted.

Rounding bounds were computed from the printed precision. The Table 3 Z values fall inside the bounds in each row checked. The pooled BMI of 28.86 derived from the two arms has bounds 28.81 to 28.91, which contain the printed 28.8 at one decimal place. No printed value was adjusted to reproduce another.

## Falsification Checks & Alternative Explanations

For the registry divergence, the required falsification fields were run. The amendment search covered the cached registry record, which has no change-history module, and the paper text, which has no amend-type wording. The registry document section lists an attached 'Study Protocol and Statistical Analysis Plan' dated 2025-04-24. That document was not downloaded, so the amendment search is incomplete. No historical registry snapshot was retrieved. The methods quote is the Methods sentence naming the MST change as the primary outcome measure.

Alternative explanations considered: the registry narrative names a word-pairs memory task, and the paper reports a word-pairs change under the same cognitive primary aim, so the kernel's divergence concerns the MST outcome as the Methods describe it. The MST may be specified in the attached protocol document, which was not examined. The registry's outcome modules may be incomplete. For the Table 1 and Table 3 checks, the match to Fisher's exact test rather than the chi-square forms is an observation about the printed value, since the test is not named.

The registry enrollment (182, ACTUAL) and the paper's consented count (170) differ, and the registry recruitment window runs to 2025-04-01 while the paper gives 2023-11-06 as its last consent date. The registry describes a parent study, so the enrollment difference is not counted as a divergence.

## Limitations & Scope of Verdict

The REPRODUCED_CLEAN verdict covers the three counted checks and the cached sources only. The registry comparison is not counted: the registry record describes a parent study of sleep apnea and Alzheimer's disease whose narrative names a sleep-dependent memory task, the paper may report an ancillary aim of that study, and the attached protocol that could specify the MST outcome was not examined, so the divergence cannot be treated as deterministic. The attached protocol and SAP document, historical registry snapshots, and the paper's supplementary material were not examined. The precheck reports a citation-integrity lookup error (HTTP 400), so references were not checked, and the 333-day post-completion registry update flagged by the precheck is not counted. No conclusion is drawn about the authors' intent, and the registry difference is reported for readers without a conclusion about its cause. Table 1 and Table 2 p-values for the between-arm and paired tests are reported as observations, not as defects, because the Methods do not name the Table 1 test and Table 2 does not print N.

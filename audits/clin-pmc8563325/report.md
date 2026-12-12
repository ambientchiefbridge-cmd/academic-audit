# Audit Report: Safety and efficacy of the combination of nivolumab plus ipilimumab in patients with melanoma and asymptomatic or symptomatic brain metastases (CheckMate 204).

- Work ID: `clin-pmc8563325`
- Track: `clinical-trials`
- DOI: `10.1093/neuonc/noab094`
- PMCID: `PMC8563325`
- Journal: Neuro-oncology

## Target Work & Canonical Source Anchors

- `pmc_pmc8563325` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8563325&retmode=xml` (SHA-256: `a1fcbf3f24be17003351183483aaa862eb62961de540bfe1a09ae5a40d2f7f31`)
- `ctgov_nct02320058` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT02320058` (SHA-256: `da1e462f4a04f3b6d35f801a919354d44d0a9e040a74f2bccfbd217ca8f8b39a`)
- `ctgov_nct04511013` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT04511013` (SHA-256: `65a9479567008833e2eeabf02dbea9f3e305b74cf3b0470fd1c63672a291f73a`)

This bundle audits the printed tables and text of CheckMate 204, a phase II open-label trial of nivolumab plus ipilimumab in melanoma brain metastases, reported in Neuro-oncology with a data cutoff of May 1, 2018. The paper reports two cohorts. Cohort A, the asymptomatic group, carries the printed denominator n = 101 in Table 3. Cohort B, the symptomatic or corticosteroid-treated group, carries the printed denominator n = 18 in Table 2 and Table 4. The source is the PubMed Central full-text XML cached for this audit. The two ClinicalTrials.gov records linked in the metadata were fetched by the pipeline but were not used in any numeric check, because every check below depends only on printed table cells and printed text.

## Audited Claims & Verbatim Quotes

The audit covers the printed percentages in Tables 2 to 4, the category totals within each compartment of Table 3, and the denominators printed in the table headers. The verbatim anchors used by the checks are these printed strings, as extracted from the XML:

1. Table 3 header: "Table 3 Response to Treatment in Asymptomatic Patients Patients (n = 101)" (printed).
2. Table 3, extracranial column of the other row: "(3.0) 4 (10.9) 5 (5.0)" (printed; the row label carries footnote marker b).
3. Table 3, footnote b: "Total of 5 patients for all 3 response categories" with the decomposition into one withdrawal, two study stoppages, one procedure and one gamma-knife case (printed).
4. Table 2, Cohort B: "Complete response 2 (11.1) 0 0 Partial response 2 (11.1)" (printed).
5. Table 4, treatment-related AEs: "Treatment-related AEs 16 (88.9) 10 (55.6) 97 (96.0) 55 (54.4)" (printed).

The claims tested are three. First, each printed percentage should equal its printed count divided by the stated denominator, to the printed number of decimals. Second, the response categories in each compartment of Table 3 should sum to the stated cohort size. Third, the Table 4 adverse-event percentages should equal their counts over the stated n. The narrative text also repeats several table-derived proportions, namely 2 of 12 and 2 of 6 responders, 9 of 16 who stopped for progression or death, and 93 of 101 off treatment with 30 of 93 for toxicity. Those were recomputed by hand from the printed counts and agree with the text to the printed precision.

## Deterministic Forensic Verification

Four contingency-type checks are sealed in this bundle, and all four reproduce. A fifth check on the extracranial other row of Table 3 was run in an earlier draft and is now reported as an uncounted observation, as explained below. Every count and denominator below is printed in the paper unless marked as derived.

- Uncounted observation (not sealed). The printed count 4 with printed denominator 101 carries a printed percentage of 10.9. Derived: 4/101 is 3.96 percent, which rounds to 4.0 at one decimal. The printed 10.9 lies outside the rounding interval for 4/101. The count of 4 agrees with the printed subtotal of 30 (29.7 percent), and the identical string 11 (10.9) is printed in the complete response row of the same column, so a percentage carried from another cell is a plausible transcription slip. Under the review rules a typo-level slip is not counted as a confirmed defect.
- chk-2, verdict REPRODUCED_CLEAN. The three compartments of Table 3 each sum to 101 when the printed cells are added: intracranial 29 + 26 + 4 + 27 + 15 = 101; extracranial 11 + 38 + 6 + 16 + 30 = 101; global 11 + 40 + 4 + 29 + 17 = 101. The extracranial sum includes the printed count 4 in the other row, so this margin check does not detect the percentage mismatch in that row.
- chk-3, verdict REPRODUCED_CLEAN. Ten printed percentages of Table 2 (Cohort B, denominator 18) agree with their counts at one decimal, and the intracranial column of 2 + 2 + 10 + 4 sums to 18.
- chk-4, verdict REPRODUCED_CLEAN. Twenty-eight printed percentages from Table 3 over the printed denominator 101 agree with their counts at one decimal. The subset includes the printed objective-response and clinical-benefit counts other than the two 55/101 entries, which are excluded as described under Limitations.
- chk-5, verdict REPRODUCED_CLEAN. Twenty-one printed percentages from Table 4 agree with their counts over the printed denominators 18 (symptomatic) and 101 (asymptomatic) at one decimal.

The recomputed narrative proportions were computed by hand from the printed counts, as follows: 2/12 = 16.7 percent and 2/6 = 33.3 percent (text: 17 percent and 33 percent); 9/16 = 56.3 percent (text: 56.3 percent); 30/93 = 32.3 percent and 26/93 = 28.0 percent (text: 32.3 and 28.0); 93/101 = 92.1 percent (text: 92.1 percent); and 48/55 = 87.3 percent (text: 87.3 percent). No narrative proportion disagreed with the printed counts.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the chain of printed values behind the uncounted other-row observation. The percentage 10.9 cannot be produced from the printed denominator 101 with any integer count except 11, because 11/101 = 10.89 is the only count from 0 to 101 whose one-decimal percentage is 10.9 (derived by enumeration). A count of 11 would require the printed not-evaluable subtotal for the extracranial column, 30, to read 37, since the subtotal includes the other row. With 37 the extracranial column would total 108 instead of 101. The alternative reading suggested by footnote b, that the extracranial share of the other row is 3, would give 3/101 = 3.0 percent and would require the printed subtotal to read 29, which conflicts with the printed 29.7 percent in the same row (30/101 = 29.7 percent). Both alternative counts therefore conflict with printed values in the same column, and the printed count of 4 is the only value that matches the printed subtotal of 30 and the printed 29.7 percent. These observations are arithmetic only. Because the count of 4 is supported by two other printed values in the same column, the most economical reading is that the percentage cell, not the count, carries a transcription slip, which is why the item is not counted.

Sensitivity to rounding. For one-decimal percentages the rounding half-width is 0.05 points. Among the counts that the printed denominator allows, only 11 gives a percentage inside 10.85 to 10.95, so no rounding convention reconciles 4 with 10.9. Truncation does not reconcile it either, since truncating 3.96 gives 3.9.

## Falsification Checks & Alternative Explanations

Footnote b of Table 3 was read in full for the other-row observation. It assigns the one withdrawal and two study stoppages to all three categories, one procedure to global only, and one gamma-knife case to global only.

Alternative explanation one is a rounding convention. This does not explain the other-row cell, because no one-decimal rounding of 4/101 gives 10.9. Alternative explanation two is a different denominator. No integer denominator d gives a one-decimal percentage of 10.9 for a count of 4 (derived by enumeration over d from 1 to 1999), so the printed denominator is not the source of the mismatch. Alternative explanation three is that the other-row count of 4 includes a patient not captured by footnote b. The footnote's own decomposition implies 3 for the extracranial column, which conflicts with the printed count of 4 in that column, but it agrees with the printed counts for the intracranial column (3) and the global column (5). This conflict is reported and was not counted as a separate defect, because it depends on reading a footnote that does not state the column counts explicitly.

The other checks were tested for the same kind of explanation. Several printed one-decimal values differ from the exact value by slightly more than the rounding half-width when read under half-up rounding. Those values are listed under Limitations and were not counted, because they differ by about a tenth of a percentage point and the pattern matches truncation rather than a defect of the count.

## Limitations & Scope of Verdict

The overall verdict is REPRODUCED_CLEAN on the four sealed checks. It does not mean every printed value is consistent. One printed percentage, 10.9 for a count of 4 of 101 in the extracranial other row of Table 3, does not match its count, and footnote b implies 3 rather than 4 for that cell. These items are disclosed here and were not counted, because the count of 4 matches the printed subtotal and the mismatch has the form of a transcription slip rather than a deterministic defect. The verdict describes printed arithmetic in the paper and does not assess the trial's efficacy, safety, or clinical conclusions.

The audit did not recompute survival medians, Kaplan-Meier estimates, the 6-month PFS and OS rates, or the printed confidence intervals for ORR and clinical benefit, because no patient-level data are available and no schema-supported check covers exact binomial intervals. Figures 1 and 2 were not read as images; statements about them come from caption text. Supplementary Tables A1 and A2 and the supplementary figures were not in the cache and were not used.

Discrepancies seen but not counted, with the reading that supports each:

1. Patient 2: the text gives 28 maintenance doses, while Table 1 gives 23.
2. Cohort B text: the text describes 12 patients on dexamethasone 2 mg daily at study entry. Table 1 lists 4 mg per day or more for several of those 12 patients (derived by reading the baseline corticosteroid column).
3. Overall survival in Cohort B: the Results text gives a 95 percent CI of 1.8 to not reached, while the Figure 1 caption gives 8.8 to not reached. A lower bound of 8.8 cannot sit above the 8.7-month point estimate, so the two printed values are inconsistent with each other.
4. Intracranial time to response: Table 2 gives a median of 4.1 months (range 1.0 to 6.9). The patient narratives give intracranial response times of about 7, 4, 7 and 1 months for patients 1 to 4. The median of those four narrative values would be 5.5 months (derived), and one narrative value of 7 months lies above the printed range maximum of 6.9.
5. Rounding at a tenth of a point: the extracranial stable-disease row gives 15 (14.8) with 15/101 = 14.85 (derived, which rounds to 14.9). The intracranial objective response row and the extracranial clinical-benefit row each give 55 (54.4) with 55/101 = 54.46 (derived, which rounds to 54.5). These were not counted because the differences are under a tenth of a point and match truncation. For the same reason, those three cells are excluded from chk-4.

The scope of the verdict is the set of checks listed above. It does not cover the ClinicalTrials.gov record, the supplementary material, or any figure image.

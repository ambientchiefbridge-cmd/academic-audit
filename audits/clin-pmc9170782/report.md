# Audit Report: Inhibition of type 1 immunity with tofacitinib is associated with marked improvement in longstanding sarcoidosis.

- Work ID: `clin-pmc9170782`
- Track: `clinical-trials`
- DOI: `10.1038/s41467-022-30615-x`
- PMCID: `PMC9170782`
- Journal: Nature communications

## Target Work & Canonical Source Anchors

The target is an open-label, single-group trial of tofacitinib (5 mg twice daily, with later dose escalation in individual patients) in long-standing cutaneous sarcoidosis, reported in Nature Communications (published 2022-06-06 according to the JATS metadata). The paper describes 10 patients prospectively treated for 6 months, with skin, whole-body PET-CT, skin and blood biomarker, and single-cell RNA sequencing analyses. The primary endpoint is the change in the Cutaneous Sarcoidosis Activity and Morphology Instrument (CSAMI) activity score after 6 months. The trial is registered as NCT03910543. The paper states that the first patient was enrolled on April 11, 2019 and the last on May 8, 2020.

Two canonical sources were used, each retrieved with the SHA-256 shown:

- `pmc_pmc9170782` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=9170782&retmode=xml` (SHA-256: `6b2e89ad77e168261b2ec378579b3ef8df1e51032e6e25eb39ab05159f358260`)
- `ctgov_nct03910543` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT03910543` (SHA-256: `6fa98304e728d458c52f8d13203058fb3e0d41533969d99587edeff6735151a6`)

The ClinicalTrials.gov record states an actual enrollment of 15, a start date of 2019-04-11, a primary completion date of 2021-06-01, and a last update posted 2021-07-14.

## Audited Claims & Verbatim Quotes

The first audited claim is the mean disease duration in the Results. The verbatim source reads: "The average duration of disease was 13.2 years." Table 1 lists per-patient durations of 6, 6, 5, 16, 22, 27, 12, 6, 1 and 31 years.

The second audited claim concerns the primary endpoint and registration. The verbatim source reads: "The primary endpoint was change in the CSAMI activity score after 6 months." The Methods state: "The trial was registered with clinicaltrials.gov ( NCT03910543 )." The Methods also give the enrollment window, and the Introduction states the number of patients: "here we prospectively evaluate tofacitinib in 10 patients with long-standing cutaneous sarcoidosis."

Spacing before punctuation and inside the identifier follows the flattened JATS text, and the quotes are reproduced as the verified locators returned them.

## Deterministic Forensic Verification

Check 1 (`grim`) tested whether a mean of 13.2 is arithmetically possible for n = 10 integer-valued durations, the unit in which Table 1 reports disease duration. A mean of 13.2 to one decimal requires an integer sum of 132, and the printed per-patient durations sum to exactly 132 (6 + 6 + 5 + 16 + 22 + 27 + 12 + 6 + 1 + 31), giving 132 / 10 = 13.2. No impossibility was found. Verdict: REPRODUCED_CLEAN.

Check 2 (`registry_diff`) compared the paper's stated primary endpoint, the analyzed sarcoidosis enrollment of 10, and the absence of retrospective registration against the ClinicalTrials.gov record. The paper's primary endpoint, change in CSAMI activity after 6 months, matches the first primary outcome registered for the sarcoidosis cohort. The registration was submitted on 2019-04-04, which precedes the first enrollment on 2019-04-11 by 7 days, so the registration was not retrospective. No endpoint divergence was returned. Verdict: REPRODUCED_CLEAN.

Further arithmetic was done by hand from printed values. Four of ten patients are female and six have brown or black skin, matching the Table 1 entries. The nine patients with thoracic history comprise three with Scadding stage 1 and six with stage 2, matching the Methods. The TLG categories in the Results are internally consistent: five patients with a reduction of at least 50%, one with essentially stable TLG, and two with a slight increase give eight patients, equal to the nine PET-CT patients minus the one study that could not be interpreted. Of the five patients taking prednisone at baseline, three discontinued it, one reduced it, and one increased it for an unrelated tendinopathy, giving 3 + 1 + 1 = 5.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the enrollment and endpoint comparison between the paper and the registry. For the duration claim, the sensitivity bound is set by the integer structure of the data: any single patient duration changed by one year moves the sum by one and the mean by 0.1, so a printed mean of 13.2 would be reproduced by a sum of 132 and would fail to be reproduced by a sum of 131 (13.1) or 133 (13.3). The printed per-patient values give exactly 132, so no alternative single-year change is needed to match the claim.

The registry comparison is more consequential. The ClinicalTrials.gov record lists an actual enrollment of 15, and its arms include a second group, "Patients with Granuloma Annulare," which is treated with the same drug dose. The record also lists a second primary outcome, percent change in body surface area involvement by granuloma annulare lesions, measured over 6 to 12 months. The paper reports ten sarcoidosis patients and does not mention a granuloma annulare cohort, a second primary outcome, or the remaining five enrolled participants. If the five unreported participants were enrolled in the registered arm, the analyzed enrollment in the paper is 10 of 15. The paper states no exclusion or screen-failure count, so the difference of five cannot be accounted for from the printed text. This difference is reported here and is not converted into a verdict, because the registry_diff verdict set covers endpoint divergence for the outcomes the paper claims, and the paper's sarcoidosis primary endpoint matches the registry.

A separate registry-metadata observation is that the last update was posted on 2021-07-14, 43 days after the recorded primary completion date of 2021-06-01. This is not verdict-bearing.

## Falsification Checks & Alternative Explanations

Each REPRODUCED_CLEAN verdict is supported by a methods quote, as the required falsification fields specify. The GRIM check depends on the assumption that Table 1 durations are integer years, which the table format and the cohort's whole-year reporting support. Had the durations been recorded in fractional years, the integer-sum test would not apply.

The enrollment difference has several candidate explanations that this audit cannot separate from the printed material. The five additional registered participants may belong to the granuloma annulare arm, which the paper may have omitted to keep the report focused on sarcoidosis. They may have withdrawn before treatment, or the registry count may reflect a planned or later-updated enrollment figure. The record is labeled ACTUAL, but its last update was in July 2021, before the paper was accepted in May 2022, so later changes to the registry entry are possible. The paper's population statements are consistent with its own Table 1, so the discrepancy is between the paper and the registry rather than within the paper.

The registered granuloma annulare primary outcome is not reported in the paper. The paper's title and abstract scope refer to sarcoidosis only, so this omission may reflect a choice of scope. The audit does not determine which explanation applies.

No raw skin, PET, or plasma data were available, so none of the molecular or imaging values were recomputed.

## Limitations & Scope of Verdict

The verdict covers two checks: arithmetic consistency of the mean disease duration with the printed per-patient durations, and the primary endpoint and registration timing against the ClinicalTrials.gov record. The CSAMI per-patient scores, the average percentage reduction of 82.7%, the TLG values in Figure 1 and Figure 2, the plasma proteomics, and the single-cell and bulk transcriptomic analyses could not be recomputed from the printed material and were not tested. The Source Data files referred to in the figure legends were not available to this audit.

The verdict REPRODUCED_CLEAN applies only to these two checks within this scope. It does not assess the efficacy or safety conclusions, the molecular interpretation, or the use of a single open-label group. The enrollment difference between the paper and the registry, and the omitted granuloma annulare arm and primary outcome, are reported above and are not counted as defects in this verdict.

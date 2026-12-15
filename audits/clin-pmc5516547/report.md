# Audit Report: Restoration of reaching and grasping movements through brain-controlled muscle stimulation in a person with tetraplegia: a proof-of-concept demonstration.

- Work ID: `clin-pmc5516547`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(17)30601-3`
- PMCID: `PMC5516547`
- Journal: Lancet (London, England)

## Target Work & Canonical Source Anchors

The target is a single-participant (`n=1`, participant ID# T8) proof-of-concept clinical demonstration inside the BrainGate2 pilot feasibility trial, published in The Lancet in 2017 (DOI 10.1016/s0140-6736(17)30601-3). Canonical anchors are the NCBI PMC JATS XML full text (`pmc_pmc5516547`) and ClinicalTrials.gov record NCT00912041 (`ctgov_nct00912041`), both recorded with SHA-256 checksums in `source_snapshot.json`.

All values cited below are printed directly in the JATS XML unless marked as derived. The JATS XML contains zero tables and four figure entries; no figure images were digitized.

## Audited Claims & Verbatim Quotes

We audited the printed functional task attempt counts, implanted cortical microelectrode channel totals, and alignment with NCT00912041. In Results, the coffee-drinking task is reported as: "He required between 20–40 seconds to complete the drinking task and was successful in 11 of 12 attempts made during the illustrated session ( Figure 4B )." In Methods, the cortical implant is described as: "Two 96-channel microelectrode arrays (Blackrock Microsystems, Salt Lake City, Utah) 17 were implanted into the hand area on the precentral gyrus 18 of his motor cortex", corresponding to Results: "Of the 192 electrodes, we identified a neural feature (threshold crossing or spectral high frequency power) that coded for hand opening/closing on 15±2 (mean±SD) electrodes". Trial registration is anchored in Methods: "The participant (ID# T8) enrolled into the BrainGate2 pilot clinical trial (ClinicalTrials.gov NCT00912041 )".

## Deterministic Forensic Verification

Three deterministic checks were executed using the forensic kernel:

1. `chk-coffee-task-attempts` (`contingency`): Successful (`11`) and failed (`1`, confirmed in Figure 4B caption: "only one trial was failed when the cup was dropped") coffee-drinking trials sum exactly to `12` attempts (`91.7%` success, derived). Verdict: `REPRODUCED_CLEAN`.
2. `chk-electrode-array-count` (`contingency`): Two `96`-channel intracortical microelectrode arrays sum exactly to `192` electrodes (`96 + 96 = 192`), matching the denominator stated in Results. Verdict: `REPRODUCED_CLEAN`.
3. `chk-registry-nct00912041` (`registry_diff`): NCT00912041 lists BrainGate2 safety as its primary endpoint and feasibility (decoding algorithms and measurement indices) as its secondary endpoint. The paper reports safety ("four minor (and no serious) device-related adverse events") alongside feasibility (`token overlap 0.556`). The difference between the registry's estimated trial enrollment (`27` across the multi-site BrainGate2 trial) and `n=1` in this proof-of-concept report is explicitly disclosed in Methods and Abstract. Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

We also examined the remaining quantitative counts printed in Results and Methods. In single-joint failed trials, the paper states that approximately `80%` were due to control interface challenges, approximately `15%` to muscle fatigue, and approximately `5%` (`only two trials`) to decoding failure (`80 + 15 + 5 = 100%`; `2 / 0.05 = 40` implied failed trials, consistent with approximate rounding). Mean electrode feature counts (`15±2`, `25±2`, `25±4`, `27±20`) were not subjected to GRIM/GRIMMER because the exact subset of sessions out of the `26` comparison and functional sessions used for each joint is not printed.

## Falsification Checks & Alternative Explanations

ClinicalTrials.gov NCT00912041 shows `startDate` `2009-05` and `studyFirstSubmitDate` `2009-06-01` (~31 days, under the 90-day retrospective threshold). The umbrella BrainGate2 trial remained active/recruiting as of 2026 (`estimated enrollment 27`), which naturally accounts for reporting a single implanted participant (`ID# T8`, implanted December 1, 2014) in a dedicated proof-of-concept paper.

## Limitations & Scope of Verdict

Because the JATS XML contains no summary tables and only one participant, verification is limited to printed task-trial counts, hardware channel totals, and ClinicalTrials.gov alignment. Supplemental Tables 1–4 and Supplemental Figures 1–9 referenced in the text were not included in the JATS XML and were not audited.

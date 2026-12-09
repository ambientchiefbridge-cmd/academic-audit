# Clean reproduction control for PMC7383595 (RECOVERY Dexamethasone)

## Target Work & Canonical Source Anchors

This control audit verifies the open-access clinical trial preliminary report "Dexamethasone in Hospitalized Patients with Covid-19" published in the New England Journal of Medicine (DOI `10.1056/nejmoa2021436`, PMCID `PMC7383595`, trial identifier `NCT04381936`). Including verified clean controls alongside confirmed discrepancy bundles maintains unbiased denominator rates across journals, subfields, and cohorts. All audited tables and counts are anchored verbatim to the canonical Europe PMC JATS full-text XML (`PMC7383595_fullText.xml`) pinned by SHA-256 in `source_snapshot.json`.

## Audited Claims & Verbatim Quotes

Two primary and secondary outcome rows in Table 2 (`(//table-wrap)[2]`, "Primary and Secondary Outcomes") were extracted and checked against the base-branch forensic kernel:

1. Primary outcome (`Mortality at 28 days`): `482/2104 (22.9)` in the Dexamethasone arm (`N = 2104`) versus `1110/4321 (25.7)` in the Usual Care arm (`N = 4321`).
2. Secondary outcome (`Discharged from hospital within 28 days`): `1413/2104 (67.2)` in the Dexamethasone arm (`N = 2104`) versus `2745/4321 (63.5)` in the Usual Care arm (`N = 4321`).

In addition, baseline randomization totals in Table 1 sum to `2104 + 4321 = 6425` across treatment arms, matching the respiratory-support strata totals `1535 + 3883 + 1007 = 6425` exactly.

## Deterministic Forensic Verification

Running `tools/forensics/stat_consistency.py::verify_contingency` on both Table 2 contingency tables returns `REPRODUCED_CLEAN` with zero arithmetic or percentage-rounding discrepancies:

1. For 28-day mortality (`[[482, 1622], [1110, 3211]]`), row totals match `2104` and `4321` exactly. Exact mortality proportions are `482 / 2104 = 22.9087%` (rounds to `22.9%`) and `1110 / 4321 = 25.6885%` (rounds to `25.7%`). Unadjusted two-sided contingency tests yield `p = 0.0154` (uncorrected chi-square) and `p = 0.0163` (Fisher exact), consistent in direction with the paper's age-adjusted Cox proportional-hazards rate ratio (`0.83`, 95% CI `0.75` to `0.93`, `P < 0.001`).
2. For 28-day hospital discharge (`[[1413, 691], [2745, 1576]]`), row totals match `2104` and `4321` exactly. Exact discharge proportions are `1413 / 2104 = 67.1578%` (rounds to `67.2%`) and `2745 / 4321 = 63.5270%` (rounds to `63.5%`). Unadjusted two-sided chi-square yields `p = 0.0043` and Fisher exact yields `p = 0.0045`.

![RECOVERY Dexamethasone Table 2 clean arithmetic verification chart](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

Because zero arithmetic or margin inconsistencies were detected, no defect perturbation is required. Sensitivity comparison confirms that the published `P < 0.001` for 28-day mortality derives from the pre-specified age-adjusted Cox regression model (described in Methods) rather than an unadjusted 2x2 chi-square test (`p = 0.0154`), demonstrating why Gate B requires verifying model-adjustment text before flagging a contingency $p$-value difference.

## Falsification Checks & Alternative Explanations

Methods text confirms that the published rate ratio (`0.83`, 95% CI `0.75` to `0.93`, `P < 0.001`) is age-adjusted due to a 1.1-year baseline age difference between arms, whereas Table 2 lists unadjusted counts and percentages. Testing raw count conservation and percentage rounding directly without substituting an unadjusted chi-square $p$-value for the age-adjusted Cox $p$-value avoids a classic false-positive trap.

## Limitations & Scope of Verdict

This `REPRODUCED_CLEAN` control verifies internal arithmetic, row and stratum total conservation, and percentage accuracy for the primary and first secondary outcomes in Table 2 of the preliminary report (`PMC7383595`). It does not re-execute individual patient-level time-to-event records, which are held under controlled clinical governance outside Europe PMC.

## License & AI-Assistance Disclosure

This audit record, structured `proof.json`, and SVG diagram are dedicated to the public domain under CC0-1.0. The verification kernel and CLI scripts are licensed under Apache-2.0. Extraction and prose drafting were assisted by an autonomous coding agent, and all numerical checks and quote anchors were verified deterministically by `tools/verify_audit.py`.

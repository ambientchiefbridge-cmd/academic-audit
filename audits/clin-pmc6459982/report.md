# Audit Report: Efficacy and risk of harms of repeat ivermectin mass drug administrations for control of malaria (RIMDAMAL): a cluster-randomised trial

- Work ID: `clin-pmc6459982`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(18)32321-3`
- PMCID: `PMC6459982`
- Journal: Lancet (London, England)

## Target Work & Canonical Source Anchors

The target work is the 2019 RIMDAMAL cluster-randomised trial published in The Lancet (DOI `10.1016/s0140-6736(18)32321-3`), audited under the clinical-trials track. The canonical source anchors are the Europe PMC JATS full-text XML (`pmc_pmc6459982`) and the ClinicalTrials.gov registry record `NCT02509481` (`ctgov_nct02509481`), with SHA-256 digests recorded in `source_snapshot.json`. Eight villages in Burkina Faso were randomly assigned (four intervention, four control) with 2712 enrolled participants (1447 intervention, 1265 control), including 590 children aged 5 years or younger in the active case detection cohort (327 intervention, 263 control).

## Audited Claims & Verbatim Quotes

Five sets of claims were anchored directly to the canonical JATS XML: (1) Table 2 serious adverse event counts and p value, `"Serious adverse event 19/45 (42%) 10/24 (42%) .. .. 0·83 †"`; (2) Table 1 sex distribution, `"Sex Male 713 (49%) 620 (49%) Female 734 (51%) 645 (51%)"`; (3) Table 2 overall adverse event comparison, `"Adverse events * 45/1447 (3%) 24/1265 (2%) 1·63 (1·00 to 2·67) 1·21 (0·04 to 2·38) 0·060 †"`; (4) Table 3 exploratory subgroup risk ratio for untreated children, `"All children not treated with ivermectin 2·19 (n=258) 2·54 (n=205) 0·86 (0·75 to 0·99)"`; and (5) registration alignment with `"NCT02509481"`.

## Deterministic Forensic Verification

1. `chk-t2-sae-p-mismatch` (`contingency`): Table 2 reports 19/45 (42%) serious adverse events in the intervention group versus 10/24 (42%) in the control group with `p=0·83†`, where footnote `†` specifies `"Yates' corrected p value for χ 2"`. Exact recomputation of the 2x2 table `[[19, 26], [10, 14]]` produces Yates-corrected chi-square `p=1.0000`, Fisher exact two-sided `p=1.0000`, and uncorrected chi-square `p=0.9645`. None of these analytical tests reproduces `0.83`, triggering `CONTINGENCY_MARGIN_IMPOSSIBILITY`.
2. `chk-t1-sex-by-arm` (`contingency`): Table 1 sex counts (`713` and `734` in intervention; `620` and `645` in control) sum exactly to `1447` and `1265` (total `2712`), and all four rounded percentages (`49%`, `51%`, `49%`, `51%`) reproduce cleanly. Verdict: `REPRODUCED_CLEAN`.
3. `chk-t2-ae-overall` (`contingency`): For overall adverse events (`45/1447` vs `24/1265`), the exact Yates-corrected chi-square p value is `0.0603`, matching the printed `0·060†`. Verdict: `REPRODUCED_CLEAN`.
4. `chk-t3-untreated-rr` (`table_ratio_and_subgroup`): For all cohort children not treated with ivermectin, the printed risk ratio `0·86` matches the geometric midpoint (`0.862`) of the printed 95% CI `(0·75 to 0·99)`. Verdict: `REPRODUCED_CLEAN`.
5. `chk-registry-nct02509481` (`registry_diff`): ClinicalTrials.gov record `NCT02509481` lists actual enrollment `2712` (matching analyzed total `2712`, ratio `1.000`) and primary outcome `"Incidence of Clinical Malaria Episodes"` over 18 weeks, matching the published primary endpoint. Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Across Table 2, every other p value tagged with `†` or `§` matches its stated test (`0.060` Yates for overall adverse events; `1.00` Fisher for adverse reactions; `0.38`, `0.83`, `0.66`, `0.51`, `0.46`, `0.42` Yates for Grades 1, 2, 5 and outcomes; `0.70`, `1.00` Fisher for Grades 3 and 4). Specifically, the row for Intensity grade 2 (`18/45` vs `11/24`) yields Yates-corrected chi-square `p=0.8325` (`0.83†`), whereas `19/45` (`42.2%`) versus `10/24` (`41.7%`) has virtually identical proportions and yields Yates `p=1.0000`. The reported `0.83` in the serious adverse event row diverges from Yates-corrected chi-square by `0.17` and from uncorrected chi-square (`0.9645`) by `0.1345`.

## Falsification Checks & Alternative Explanations

Alternative denominators were tested using Table 2 footnote `*`, which notes `"69 total adverse events in 65 participants (23 in the control group and 42 in the intervention group)"`. Using participant-level denominators (`19/42` vs `10/23`), Yates-corrected chi-square p remains `1.0000` (uncorrected `0.891`, Fisher `1.0000`). Using total enrolled denominators (`19/1447` vs `10/1265`) yields uncorrected `p=0.187`, Yates `p=0.257`, and Fisher `p=0.197`. Excluding one unclassified intensity event (`19/44` vs `10/24`) yields Yates `p=1.000` and uncorrected `0.904`. No plausible denominator yields `0.83`. Note also that for `Adverse events in child cohort only` (`18/327` vs `14/263`), the printed `p=0.93†` matches the Wald risk-ratio test (`0.9324`) and uncorrected chi-square (`0.9230`) closely rather than Yates (`1.000`), so it is noted as a test-label discrepancy and not counted as a mathematical impossibility.

## Limitations & Scope of Verdict

This audit evaluates printed summary tables, ratios, and ClinicalTrials.gov metadata in the canonical PMC JATS XML without access to individual participant-level trial data or supplementary appendix PDFs. The confirmed discrepancy in Table 2 does not cross the alpha = 0.05 significance threshold (`0.83` vs `1.00` both indicate non-significance), and the primary malaria efficacy result, Table 1 baseline balance, Table 3 subgroup ratios, and overall safety conclusions stand unaffected.

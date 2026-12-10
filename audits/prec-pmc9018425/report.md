# Computational Audit: Dizman et al. (2022), Nature Medicine

## Target Work & Canonical Source Anchors

This audit examines Nazli Dizman, Luis Meza, Paulo Bergerot, Marice Alcantara, Sumanta K. Pal, and co-authors, "Nivolumab plus ipilimumab with or without live bacterial supplementation in metastatic renal cell carcinoma: a randomized phase 1 trial," published in Nature Medicine (2022; DOI `10.1038/s41591-022-01694-6`, PMCID `PMC9018425`, trial registration `NCT03829111`, cited 452 times in OpenAlex). The paper reports a 2:1 randomized single-center trial at City of Hope evaluating whether adding the live bacterial product CBM588 modulates gut Bifidobacterium abundance, progression-free survival, objective response rate, and treatment-related toxicity in 29 analyzed patients with metastatic renal cell carcinoma (19 assigned to nivolumab-ipilimumab plus CBM588 and 10 assigned to nivolumab-ipilimumab alone after one post-randomization histology exclusion).

One canonical public source record is SHA-256-pinned in `source_snapshot.json`:

- Canonical NCBI PubMed Central JATS XML (`pmc_pmc9018425`, `PMC9018425`): SHA-256 `4eea5b34ead61fb8962643cd1b0d9d6ca31e7ea34cdd82fa0e5507e234a630f8`.

The JATS XML editorial timeline records receipt on `2021-07-26`, acceptance on `2022-01-13`, and publication on `2022-02-28` (`171` days turnaround), with no named handling editor in XML metadata and trial identifier `NCT03829111`.

## Audited Claims & Verbatim Quotes

Table 2 (`id="Tab2"`, "Grade 2 or greater toxicities observed in >=1 patient") partitions treatment-related adverse events across the control arm (`Nivolumab-ipilimumab (n = 10) n (%)`) and the experimental arm (`Nivolumab-ipilimumab plus CBM588 (n = 19) n (%)`) across Grades 2, 3, and 4. Six verbatim anchors from the canonical JATS XML are verified in `proof.json`:

- Check 1 (`c1_tab2_fatigue_3_of_19`, `/pmc-articleset/article/body/sec[2]/sec[3]/p/table-wrap/table/tbody/tr[3]`): `"Fatigue 1 (10) 3 (19) 1 (5)"`.
- Check 2 (`c2_tab2_adrenal_3_of_19`, `/pmc-articleset/article/body/sec[2]/sec[3]/p/table-wrap/table/tbody/tr[6]`): `"Adrenal insufficiency 3 (19) 1 (5)"`.
- Check 3 (`c3_tab2_hypo_hyper_3_of_19`, rows `tr[17]` and `tr[18]`): `"Hypothyroidism 1 (10) 3 (19)"` and `"Hyperthyroidism 3 (19)"`.
- Check 4 (`c4_safety_grade34_52pct`, `/pmc-articleset/article/body/sec[2]/sec[3]/p`): `"Overall, 50% of the patients who received nivolumab–ipilimumab and 52% of the patients who received nivolumab–ipilimumab plus CBM588 had a grade 3 or 4 adverse event attributable to the treatment."`.
- Check 5 control (`c5_tab2_overall_grade2_clean`, `tr[1]`): `"Overall 2 (20) 5 (50) 0 (0) 6 (32) 9 (47) 1 (5)"`.
- Check 6 control (`c6_tab2_transaminitis_clean`, `tr[14]`): `"Transaminitis 1 (10) 5 (26) 1 (5)"`.

## Deterministic Forensic Verification

Running `tools/forensics/stat_consistency.py` (`verify_contingency`) against the SHA-256-verified JATS XML of `PMC9018425` confirms four arithmetic conservation discrepancies and two clean within-table controls:

1. Fatigue Grade 2 in the CBM588 arm (`c1_tab2_fatigue_3_of_19`): `3 / 19 = 15.7895%`, which rounds to `16%` under standard nearest-integer rounding. The table prints `3 (19)`, exceeding the exact percentage by `+3.21` percentage points (`CONTINGENCY_MARGIN_IMPOSSIBILITY`).
2. Adrenal insufficiency Grade 2 in the CBM588 arm (`c2_tab2_adrenal_3_of_19`): `3 / 19 = 15.7895%` (`16%`), whereas Table 2 again prints `3 (19)` (`+3.21` percentage points; `CONTINGENCY_MARGIN_IMPOSSIBILITY`).
3. Hypothyroidism and Hyperthyroidism Grade 2 in the CBM588 arm (`c3_tab2_hypo_hyper_3_of_19`): both rows print `3 (19)` for `3 / 19 = 15.7895%` (`16%`), while the control arm entry `1 (10)` for `1 / 10 = 10.0%` reproduces cleanly (`CONTINGENCY_MARGIN_IMPOSSIBILITY`).
4. Overall Grade 3 or 4 adverse event summary in the Safety prose (`c4_safety_grade34_52pct`): the prose reports `52%` for the `n = 19` CBM588 arm alongside `50%` (`5 / 10`) for the control arm. With `n = 19`, `9 / 19 = 47.37%` (`47%`) and `10 / 19 = 52.63%` (`53%`); no integer patient count divided by `19` rounds to `52%` (`CONTINGENCY_MARGIN_IMPOSSIBILITY`).
5. Control check on Table 2 Overall Grade 2 row (`c5_tab2_overall_grade2_clean`): `6 / 19 = 31.58% -> 32%` and `2 / 10 = 20.0% -> 20%` return `REPRODUCED_CLEAN`.
6. Control check on Table 2 Transaminitis Grade 2 row (`c6_tab2_transaminitis_clean`): `5 / 19 = 26.32% -> 26%` and `1 / 10 = 10.0% -> 10%` return `REPRODUCED_CLEAN`.

![Mechanism diagram](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

Every other integer count in the `n = 19` CBM588 column of Table 2 (`1/19 = 5.26% -> 5%`, `2/19 = 10.53% -> 11%`, `5/19 = 26.32% -> 26%`, `6/19 = 31.58% -> 32%`, and `9/19 = 47.37% -> 47%`) follows exact standard nearest-integer rounding over denominator `19`. Only the four cells with count `3` print `19` in parentheses (`3 (19)`). Two concrete numerical mechanisms explain this exact pattern: either the denominator `19` was copied into the percentage slot for every `count = 3` row, or `3` was divided by an unintended denominator `16` (`3 / 16 = 18.75% -> 19%`). Meanwhile, the prose value `52%` for Grade 3 or 4 adverse events in the CBM588 arm matches integer truncation (`floor(10 / 19 * 100) = 52%`) rather than the standard nearest-integer rounding (`53%`) applied throughout Table 1 and Table 2.

We also verified the secondary objective response rate comparison reported in Section 2.2 (`11 / 19 [58%]` versus `2 / 10 [20%]`, printed `P = 0.06`). Exact two-sided Fisher's exact testing gives `P = 0.1142`, whereas one-sided Fisher's exact testing gives `P = 0.0602` (`0.06`); because both values remain above `0.05` and Methods explicitly specified a one-sided test for the primary microbiome endpoint, this is documented for completeness rather than elevated as a decision-flipping error.

## Falsification Checks & Alternative Explanations

Four alternative explanations were tested before confirming the discrepancies. First, Table 2 contains zero table footnotes (`<table-wrap-foot>` is empty), and the Safety section declares no per-event denominator exclusions that would reduce the CBM588 safety set from `19` to `16` for Fatigue, Adrenal insufficiency, Hypothyroidism, and Hyperthyroidism while leaving Grade 3 events in the exact same rows (`1 (5)` = `1 / 19`) on denominator `19`. Second, rounding rules cannot reconcile `3 / 19 = 15.79%` with `19%`: floor (`15%`), nearest-integer (`16%`), and ceiling (`16%`) all remain at least 3 percentage points below `19%`. Third, checking `n = 20` (including the one patient excluded after randomization for non-renal-cell-carcinoma histology) gives `3 / 20 = 15%` and `10 / 20 = 50%`, matching neither `19%` nor `52%`. Fourth, ClinicalTrials.gov record `NCT03829111` confirms the registered primary endpoint (`Change in Bifidobacterium composition of stool`, baseline to week 12) and total enrollment of `30`, matching the text's disclosure that the primary microbiome endpoint was not formally met.

## Limitations & Scope of Verdict

This audit verifies table arithmetic, prose-to-denominator conservation, and ClinicalTrials.gov registration alignment from the published canonical JATS XML of `PMC9018425`. It does not re-analyze patient-level progression-free survival curves, Kaplan-Meier censoring tables, or metagenomic FASTQ sequencing files. The confirmed arithmetic inconsistencies are localized to the four `3 (19)` Grade 2 toxicity cells in Table 2 and the `52%` Grade 3/4 summary percentage in the Safety section and do not alter the reported progression-free survival hazard ratio or the primary microbiome endpoint outcome.

## License & AI-Assistance Disclosure

The audit report prose, structured proof metadata, source snapshot, and SVG diagram are dedicated to the public domain under `CC0-1.0`, and the verification code in `tools/` is licensed under `Apache-2.0`. This audit was assembled with AI-assisted forensic tooling (`claude-opus-4-6`) and verified deterministically against SHA-256-pinned NCBI PubMed Central XML with RFC 3161 cryptographic timestamping.

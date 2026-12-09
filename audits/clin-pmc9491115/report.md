# Computational audit of PMC9491115 (NCT04890392)

## Target Work & Canonical Source Anchors

This audit examines the open-access phase 2 clinical trial report "Neoadjuvant tislelizumab and tegafur/gimeracil/octeracil (S-1) plus oxaliplatin in patients with locally advanced gastric/gastroesophageal junction cancer: A prospective, single-arm, phase 2 trial" published in Frontiers in Oncology (DOI `10.3389/fonc.2022.959295`, PMCID `PMC9491115`). All numerical checks and textual comparisons are anchored byte-for-byte to two canonical public records pinned in `source_snapshot.json`: the Europe PMC JATS full-text XML for `PMC9491115` and the ClinicalTrials.gov APIv2 study record for `NCT04890392`. JATS front-matter records a 62-day editorial turnaround from June 1, 2022 to August 2, 2022 and lists `Chunlei Zheng` under `Edited by`.

## Audited Claims & Verbatim Quotes

Two quantitative and protocol claims from the canonical XML were tested by the base-branch forensic kernel.

1. Table 2 (`(//table-wrap)[2]`), titled "Treatment-related adverse events for all patients (N=32)", reports three schedule columns: `Neoadjuvant schedule (N=32)`, `Postoperative schedule (N=30)`, and `Adjuvant schedule (N=29)`. Under the Postoperative schedule (`N=30`), the Hypoproteinemia row prints `5 (15.6)`, `4 (12.5)`, and `1 (3.3)`. In the same column, Gamma-glutamyl transferase increase prints `2 (6.7)` for ALL and `2 (6.3)` for Grade I-II.
2. In the Methods section (`//sec`), the article states: "The primary endpoints were tumor major pathology response (MPR) and other events of tumor response assessed by the RECIST 1.1 and Becker criteria." Section 2.9 states that 32 assessable patients were enrolled. By contrast, ClinicalTrials.gov record `NCT04890392` lists a single registered primary outcome ("Objective response rate (ORR)") and an estimated enrollment of 20 patients.

## Deterministic Forensic Verification

Executing `tools/forensics/stat_consistency.py::verify_contingency` on the anchored Postoperative schedule (`N=30`) cells confirms three percentage-to-integer conservation violations (`CONTINGENCY_MARGIN_IMPOSSIBILITY`). For denominator `N = 30`, exact percentages are `5 / 30 = 16.6667%` (rounds to `16.7%`, not `15.6%`), `4 / 30 = 13.3333%` (rounds to `13.3%`, not `12.5%`), and `2 / 30 = 6.6667%` (rounds to `6.7%`, not `6.3%`). The adjacent cell in the same row prints `2 (6.7)` for the same count of two patients, confirming internal inconsistency within one row of the same column.

Executing `tools/forensics/registry_diff.py::verify_trial_registry_alignment` against the canonical `NCT04890392` JSON confirms `REGISTERED_ENDPOINT_DIVERGENCE`. The lexical overlap between the registered primary outcome ("Objective response rate (ORR)") and the published primary outcome ("Tumor major pathology response (MPR)") is `0.1429` (below the `0.25` alignment floor), and the ratio of analyzed to registered sample size is `32 / 20 = 1.60` (a 60% increase above the registry entry).

![Table 2 denominator carry-over counterfactual and NCT04890392 registry diff](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

The deterministic counterfactual explains exactly how the miscalculated percentages in the Postoperative (`N=30`) column arose. Dividing the reported counts by the Neoadjuvant column denominator `N = 32` yields `5 / 32 = 15.625%` (`15.6%`), `4 / 32 = 12.500%` (`12.5%`), and `2 / 32 = 6.250%` (`6.3%`). Every flagged Postoperative cell converges to the exact printed percentage to one decimal place when evaluated with `N = 32` instead of `N = 30`. Meanwhile, the third cell in the Hypoproteinemia row (`1 (3.3)`) and the ALL cell in Gamma-glutamyl transferase increase (`2 (6.7)`) used `N = 30`. This pattern is consistent with a partial spreadsheet formula carry-over from the left-adjacent `N = 32` block into selected cells of the `N = 30` column.

## Falsification Checks & Alternative Explanations

Before confirming either verdict, two alternative explanations were tested against the full JATS XML text:

1. Table footnotes check: The Table 2 footnote reads verbatim: "All values presented as n (%). All adverse events were defined and evaluated by CTCAE v5.0." No footnote redefines the Postoperative schedule denominator from 30 to 32 for Hypoproteinemia, Pulmonary infection (`5 (15.6)`), or Grade I-II Gamma-glutamyl transferase increase (`2 (6.3)`).
2. Protocol amendment disclosure search: A full-text case-insensitive search for "amend" across `PMC9491115_fullText.xml` returns zero hits. Although Section 2.9 provides a sample-size power calculation targeting 32 patients for MPR, the published text does not disclose a protocol modification from the ClinicalTrials.gov `NCT04890392` primary outcome (ORR) or registered enrollment (`N = 20`).

## Limitations & Scope of Verdict

This audit evaluates only deterministic arithmetic consistency inside Table 2 and alignment between `PMC9491115` and the current public `NCT04890392` APIv2 record. It does not examine individual patient records, pathology slides, or clinical efficacy conclusions, and it makes no claim about author intent. If the authors published a formal erratum correcting Table 2 or updated a separate registry record explaining the change from ORR (`N = 20`) to MPR (`N = 32`), they may submit a `[REBUTTAL]` pull request verified by `tools/verify_rebuttal.py`.

## License & AI-Assistance Disclosure

This audit record, structured `proof.json`, and SVG diagram are dedicated to the public domain under CC0-1.0. The verification kernel and CLI scripts are licensed under Apache-2.0. Initial extraction and prose drafting were assisted by an autonomous coding agent, and every numeric check and quote anchor was verified deterministically by `tools/verify_audit.py`.

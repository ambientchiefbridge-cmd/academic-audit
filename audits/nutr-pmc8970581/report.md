# Audit Report: Acute coronary syndromes

- Work ID: `nutr-pmc8970581`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(21)02391-6`
- PMCID: `PMC8970581`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target work is the clinical Seminar on acute coronary syndromes published in The Lancet in 2022 (DOI `10.1016/s0140-6736(21)02391-6`, cited 678 times). The canonical source anchor is the PubMed Central JATS full-text XML (`pmc_pmc8970581`), hashed with SHA-256 in `source_snapshot.json`. No ClinicalTrials.gov identifier is assigned because the paper is a clinical review article (`review-article`) rather than an interventional trial. The JATS XML contains two descriptive summary tables (Table 1 ECG criteria for STEMI and Table 2 P2Y12 inhibitor dosing), four figure captions, and 106 reference entries.

## Audited Claims & Verbatim Quotes

Five deterministic checks were anchored to verbatim strings in the Seminar text and search-strategy section (`.//sec[@id='cesec260']`): "We searched MEDLINE and Embase for “acute coronary syndrome”, “STEMI”, “NSTEMI”, and “NSTEACS” for articles published since inception through May 1, 2021."

1. MINOCA sex odds ratio (`.//sec[@id='cesec30']`): "with a predominance in women compared with men (14·9% vs 3·5%, odds ratio [OR] 4·84; 95% CI 3·29–7·13), 14".
2. ISAR-REACT 5 ticagrelor versus prasugrel hazard ratio (`.//sec[@id='cesec130']`): "among patients randomised to ticagrelor (9·3 vs 6·9%; hazard ratio [HR] 1·36, 95% CI 1·09–1·70)".
3. Emergency department ECG disparity adjusted odds ratio (`.//sec[@id='cesec200']`): "to have an ECG ordered in the emergency department (adjusted odds ratio [aOR] 0·82; 95% CI 0·69–0·99), 78".
4. Sex disparity in PCI revascularisation adjusted odds ratio (`.//sec[@id='cesec210']`): "are less likely than men to undergo revascularisation (adjusted OR for PCI 0·68; 95% CI 0·66–0·70;".
5. Full-text LLM boilerplate check anchored to `.//sec[@id='cesec260']`.

## Deterministic Forensic Verification

Five kernel checks were executed against the SHA-256-verified XML:

1. `chk-or-minoca-4-84` (`table_ratio_and_subgroup`, mode `log_ratio_ci_midpoint`). Geometric midpoint of `3.29` and `7.13` is `4.8433`, reproducing the printed OR of `4.84`. Verdict: `REPRODUCED_CLEAN`.
2. `chk-hr-ticagrelor-1-36` (`table_ratio_and_subgroup`, mode `log_ratio_ci_midpoint`). Geometric midpoint of `1.09` and `1.70` is `1.3612`, reproducing the printed HR of `1.36`. Verdict: `REPRODUCED_CLEAN`.
3. `chk-aor-black-0-82` (`table_ratio_and_subgroup`, mode `log_ratio_ci_midpoint`). Geometric midpoint of `0.69` and `0.99` is `0.8265`, whose bound-rounding range overlaps `0.815` to `0.825` for `0.82`. Verdict: `REPRODUCED_CLEAN`.
4. `chk-aor-pci-0-68` (`table_ratio_and_subgroup`, mode `log_ratio_ci_midpoint`). Geometric midpoint of `0.66` and `0.70` is `0.6797`, reproducing the printed adjusted OR of `0.68`. Verdict: `REPRODUCED_CLEAN`.
5. `chk-llm-residue` (`llm_and_reference_forensics`, mode `llm_prompt_residue`). Full-text screening found `0` unquoted conversational LLM prompt or refusal boilerplate patterns. Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Each ratio-CI check computes the log-scale midpoint `sqrt(ci_low * ci_high)` and tests overlap between the bound-rounding interval and the point-estimate rounding interval `[ratio - 0.005, ratio + 0.005]`. All four audited ratios sit within rounding tolerances (`0.0003` to `0.0065` point difference). Because this paper is a secondary narrative review, each ratio reflects statistics reported by cited primary studies rather than new regression fits by the Seminar authors.

## Falsification Checks & Alternative Explanations

Primary sources for the audited quotes in the women-in-ACS section were inspected directly via PubMed Central and PubMed. Reference `14` (`PMC6064896`, Safdar et al. 2018) prints `14.9% versus 3.5%; odds ratio: 4.84; 95% confidence interval, 3.29–7.13` verbatim. In `.//sec[@id='cesec210']`, the Seminar cites reference `86` (Lichtman et al. 2018, `PMC5822747`) for two claims: symptom misattribution (`53.4% vs 36.4%; p<0.001`) and lower revascularisation (`adjusted OR for PCI 0.68; 95% CI 0.66–0.70; CABG 0.40; 95% CI 0.39–0.44`). In `PMC5822747`, the symptom proportions are `53.4%` vs `36.7%` (`p<0.001`), and PCI/CABG adjusted odds ratios do not appear; instead, those exact PCI and CABG estimates (`adjusted OR: 0.68; 95% CI: 0.66-0.70` and `adjusted OR 0.40; CI 0.39-0.44`) appear verbatim in reference `89` (Steitieh et al. 2021, PMID `33358184`), cited in the immediately following sentence.

## Limitations & Scope of Verdict

This audit verifies log-scale ratio-CI symmetry for four quoted effect estimates and full-text prompt-residue screening in the cached JATS XML. Minor discrepancies noted but not counted as defects of the Seminar's own quantitative analysis: (a) superscript `86` appears where reference `89` (`Steitieh et al. 2021`) is the source of the PCI and CABG adjusted ORs; (b) `36.4%` is printed in place of `36.7%` from reference `86` (`PMC5822747`); and (c) the quoted CABG estimate from reference `89` (`0.40; 95% CI 0.39–0.44`) has a geometric midpoint of `0.4142`, reproduced verbatim from the cited primary abstract. Crossref reference checking returned HTTP 429 during precheck.

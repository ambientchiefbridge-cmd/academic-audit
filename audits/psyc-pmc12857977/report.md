# Audit Report: psyc-pmc12857977

## Target Work & Canonical Source Anchors

This audit examines Avishek Choudhury, Christopher W. Wheldon, Safa Elkefi, and Priyanka Dixit, "Antecedents of loneliness among cancer survivors: An exploratory analysis of the Health Information National Trends Survey (HINTS) data," PLoS ONE 2026;21(1):e0323159 (`DOI: 10.1371/journal.pone.0323159`, `PMCID: PMC12857977`, `PMID: 41615990`, received `2025-04-03`, accepted `2026-01-07`, published `2026-01-30`, editorial turnaround `279 days`, cited `0` times in the catalog snapshot).

One canonical record is pinned by SHA-256 in `source_snapshot.json`:

- Target article JATS XML (`pmc_pmc12857977`, `PMC12857977`): SHA-256 `930e9ba970a1c935aec028444877dba9a70996122ae52622efb3aa1079cbdb83`.

Inspection of JATS `<contrib-group>` metadata confirms four authors in `contrib-group[1]` (Avishek Choudhury, Christopher W. Wheldon, Safa Elkefi, and Priyanka Dixit) and one handling editor in `contrib-group[2]` (`contrib-type="editor"`), Taiwo Opeyemi Aremu (`Touro University California College of Pharmacy, UNITED STATES OF AMERICA`, `/pmc-articleset/article/front/article-meta/contrib-group[2]/contrib`). Peer-review sub-articles in the same XML record editorial handling by Mohammad Mofatteh and Taiwo Opeyemi Aremu without listing them among manuscript authors.

## Audited Claims & Verbatim Quotes

Four source-anchored Likert frequency blocks were verified verbatim from Table 3 (`/pmc-articleset/article/body/sec[3]/table-wrap[2]`, caption "Data description", columns `Observed variables`, `Frequency (%)`, `Mean (SD)`):

- Check 1 (`chk-table3-cancer-frustrated-pct`): Table 3 prints: "Cancer Frustrated 2.89 (0.97) Strongly agree 54 (8.77) Somewhat agree 164 (26.62) Somewhat disagree 191 (20.63) Strongly disagree 207 (22.35)".
- Check 2 (`chk-table3-cancer-effort-pct`): Table 3 prints: "Cancer Lot of Effort 2.77 (0.96) Strongly agree 62 (6.70) Somewhat agree 183 (19.76) Somewhat disagree 209 (33.66) Strongly disagree 167 (26.89)".
- Check 3 (`chk-table3-cancer-hard-understand-pct`): Table 3 prints: "Cancer Hard to Understand 2.93 (0.92) Strongly agree 30 (6.51) Somewhat agree 160 (26.06) Somewhat disagree 215 (35.02) Strongly disagree 199 (32.41)".
- Check 4 (`chk-table3-cancer-quality-clean`, clean control): Table 3 prints: "Cancer Concerned Quality 2.56 (1.03) Strongly agree 108 (17.45) Somewhat agree 205 (33.12) Somewhat disagree 160 (25.85) Strongly disagree 146 (23.59)".

## Deterministic Forensic Verification

Running `tools/verify_audit.py` against the SHA-256-pinned JATS XML confirms three percentage-to-count arithmetic conservation failures under `CONTINGENCY_MARGIN_IMPOSSIBILITY` and one reproducing control check:

- Check 1 (`chk-table3-cancer-frustrated-pct`, `contingency`): The four counts sum to `616` (`54 + 164 + 191 + 207`). While `54 / 616 = 8.7662%` (`8.77%`) and `164 / 616 = 26.6234%` (`26.62%`) match exactly, `191 / 616 = 31.0065%` contradicts printed `20.63%` (error `-10.38` percentage points) and `207 / 616 = 33.6039%` contradicts printed `22.35%` (error `-11.25` percentage points). Printed percentages sum to `78.37%`. Kernel verdict: `feasible = false`, `CONTINGENCY_MARGIN_IMPOSSIBILITY`.
- Check 2 (`chk-table3-cancer-effort-pct`, `contingency`): The four counts sum to `621` (`62 + 183 + 209 + 167`). While `209 / 621 = 33.6554%` (`33.66%`) and `167 / 621 = 26.8921%` (`26.89%`) match exactly, `62 / 621 = 9.9839%` contradicts printed `6.70%` (error `-3.28` percentage points) and `183 / 621 = 29.4686%` contradicts printed `19.76%` (error `-9.71` percentage points). Printed percentages sum to `87.01%`. Kernel verdict: `feasible = false`, `CONTINGENCY_MARGIN_IMPOSSIBILITY`.
- Check 3 (`chk-table3-cancer-hard-understand-pct`, `contingency`): The four counts sum to `604` (`30 + 160 + 215 + 199`), yet all four printed percentages disagree with denominator `604` (`4.97%`, `26.49%`, `35.60%`, `32.95%` vs printed `6.51%`, `26.06%`, `35.02%`, `32.41%`). Kernel verdict: `feasible = false`, `CONTINGENCY_MARGIN_IMPOSSIBILITY`.
- Check 4 (`chk-table3-cancer-quality-clean`, `contingency`): Adjacent item `Cancer Concerned Quality` (`108 + 205 + 160 + 146 = 619`) reproduces all four printed percentages (`17.45%`, `33.12%`, `25.85%`, `23.59%`) with `anomalies = []` and verdict `REPRODUCED_CLEAN`.

![Mechanism diagram](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

Solving `round(count / N * 100, 2)` across all four cancer-information items isolates two distinct table-construction defects:

- Incompatible denominators inside single 4-category Likert items (`Cancer Frustrated` and `Cancer Lot of Effort`): Methods state that the HINTS cancer survivor cohort totals `n = 926`, with pairwise deletion excluding missing item responses (~`305` to `312` respondents who did not seek cancer information). In `Cancer Frustrated`, the first two cells divide by the non-missing item denominator `616` (`54/616 = 8.77%`, `164/616 = 26.62%`), while the last two cells switch to the full cohort denominator `926` (`191/926 = 20.63%`, `207/926 = 22.35%`). In `Cancer Lot of Effort`, the pattern reverses: the first two cells divide by `926` (`62/926 = 6.70%`, `183/926 = 19.76%`), while the last two cells divide by the non-missing denominator `621` (`209/621 = 33.66%`, `167/621 = 26.89%`).
- Ten-respondent transcription error in `Cancer Hard to Understand`: Dividing `[40, 160, 215, 199]` by `N = 614` reproduces every printed percentage to two decimal places (`40/614 = 6.5147% -> 6.51%`, `160/614 = 26.0586% -> 26.06%`, `215/614 = 35.0163% -> 35.02%`, `199/614 = 32.4104% -> 32.41%`, summing to `100.00%`). Replacing `40` with `30` in `Strongly agree` lowers the row sum from `614` to `604` while leaving all four percentages anchored to `N = 614`.

## Falsification Checks & Alternative Explanations

We tested three alternative explanations before confirming these defects:

1. HINTS survey weights: Methods (`/pmc-articleset/article/body/sec[2]/sec[3]/p[3]`) note that HINTS sampling weights were applied in the PLS-SEM model. However, Table 3 prints unweighted integer ratios rather than survey-weighted estimates, proved simultaneously by `Cancer Concerned Quality` (`108/619`, `205/619`, `160/619`, `146/619` all exact to `0.00` percentage points), by all other Table 3 items (such as `Chance Ask Questions` `515/864 = 59.61%`, `276/864 = 31.94%`, `65/864 = 7.52%`), and by the exact unweighted ratios `191/926 = 20.63%` and `40/614 = 6.51%` inside the affected rows themselves.
2. Omitted "Missing" category rows: Including missing responses in the denominator (`926`) consistently across all four levels would have required all four percentages in an item to use `926`, not two cells divided by `616` (or `621`) paired with two cells divided by `926`.
3. Terminal-digit screen excluded: Automated precheck also noticed excess digits `4`, `5`, and `6` across Table 4-6 standard errors (`0.04`, `0.05`, `0.06`), which carry only one significant digit and reflect low-precision SE clustering rather than synthetic data generation. Terminal-digit non-uniformity was therefore rejected and excluded from `proof.json`.

## Limitations & Scope of Verdict

This audit establishes three objective arithmetic conservation failures inside Table 3 of `PMC12857977` under `CONTINGENCY_MARGIN_IMPOSSIBILITY`, using only the SHA-256-pinned JATS XML. Because these errors appear in descriptive Table 3 summaries and respondent-level HINTS files were not re-estimated for the PLS-SEM path model here, this audit does not evaluate whether the downstream PLS-SEM path coefficients in Table 5 were affected and reports the observed arithmetic contradictions without inferring intent.

## License & AI-Assistance Disclosure

Audit narrative, structured proof JSON, source snapshot, and SVG diagram are dedicated to the public domain under `CC0-1.0`. Verification kernel and CLI scripts are licensed under `Apache-2.0`. This audit bundle was prepared with AI assistance (`antigravity-audit`) and verified deterministically against SHA-256-pinned NCBI PMC JATS XML and RFC 3161 cryptographic timestamping.

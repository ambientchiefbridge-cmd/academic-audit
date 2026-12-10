# Audit Report: clin-pmc4921029

## Target Work & Canonical Source Anchors

This audit examines Larissa Shamseer, Sally Hopewell, Douglas G Altman, David Moher, and Kenneth F Schulz, Update on the endorsement of CONSORT by high impact factor journals: a survey of journal "Instructions to Authors" in 2014, Trials 2016;17:301 (`DOI: 10.1186/s13063-016-1408-z`, `PMCID: PMC4921029`, received `2016-02-26`, accepted `2016-05-04`, published `2016-06-24`, turnaround 68 days, cited 122 times in OpenAlex). The paper surveys the online author instructions of 168 high-impact biomedical journals in 2014 and compares them against two prior surveys from 2007 (`N = 165`) and 2003 (`N = 166`). No non-author handling editor appears in the JATS XML front matter, so `editors` is recorded as empty.

Two canonical NCBI PMC JATS XML records are SHA-256-pinned in `source_snapshot.json`:

- Target article (`pmc_pmc4921029`, `PMC4921029`): SHA-256 `d4c1872ee029e4b6eb2461e275444c9c3fd46ad5d5eb6ff3668c72afc592cf27`.
- Upstream 2007 survey cited as Reference 9 (`pmc_pmc2359733`, Hopewell et al., Trials 2008;9:20, `10.1186/1745-6215-9-20`): SHA-256 `70e7fe76881ba31338786a4404109a7e7e82f3a878c0ac1366e1eb117e7dd99b`.

Cross-audit catalog records link co-authors of `clin-pmc4921029` to prior audited works in both outcome categories. Douglas G Altman, David Moher, and Sally Hopewell co-authored `nutr-pmc2844943` (CONSORT 2010 Explanation and Elaboration, confirmed arithmetic impossibility), and Douglas G Altman co-authored `nutr-pmc2020496` (confirmed contingency margin impossibility). Lead author Larissa Shamseer co-authored two prior clean controls (`ml-pmc8005924` and `ml-pmc8005925`). All findings below are established exclusively from the canonical XML of `PMC4921029` and upstream `PMC2359733`.

## Audited Claims & Verbatim Quotes

Seven deterministic checks are anchored directly to verbatim passages and table rows in `PMC4921029_fullText.xml`:

- Check 1 (`c1_trial_reg_icmje_pct_impossibility`, `/pmc-articleset/article/body/sec[3]/sec[3]/p[2]`): "Furthermore, 27/106 journals (35 %) referred only to the ICMJE statement about trial registration"
- Check 2 (`c2_tbl1_2007_web_address_pct_impossibility`, `//table-wrap[@id='Tab1']//tbody/tr[7]`): "Web address 84 (79 %) 46 b (58 %) 15 + 1 c (44 %)" (repeated verbatim in Results `sec[3]/sec[1]/p[3]` as "46 (58 %) of the endorsing journals in 2007").
- Check 3 (`c3_tbl1_2003_1996_stmt_pct_impossibility`, `//table-wrap[@id='Tab1']//tbody/tr[14]`): "1996 Statement 2 (2 %) 6 d (10 %) 9 d (17 %)"
- Check 4 (`c4_tbl1_2003_icmje_web_pct_impossibility`, `//table-wrap[@id='Tab1']//tbody/tr[17]`): "Web address 117 (90 %) 48 (70 %) 23 (40 %)"
- Check 5 (`c5_abstract_checklist_flow_pct_impossibility`, `/pmc-articleset/article/front/article-meta/abstract/sec[3]/p`): "Forty-four endorsers (42 %) explicitly stated that authors “must” use CONSORT to prepare their trial manuscript, 38 % required an accompanying completed CONSORT checklist as a condition of submission, and 39 % explicitly requested the inclusion of a flow diagram with the submission."
- Check 6 (`c6_rr_icmje_consort_clean`, `/pmc-articleset/article/body/sec[3]/sec[3]/p[1]`): "Journals that referred to CONSORT were more likely to refer to ICMJE in the “Instructions to Authors” (97/106, 92 %) than those journals not referring to CONSORT (33/62, 53 %) (relative risk 1.72, 95 % confidence interval [CI] 1.35 to 2.19)."
- Check 7 (`c7_rr_trial_reg_consort_clean`, `/pmc-articleset/article/body/sec[3]/sec[3]/p[2]`): "Journals mentioning CONSORT were more likely to mention trial registration (91/106, 86 %) than those not mentioning CONSORT (15/62, 24 %) (relative risk 3.55; 95 % CI 2.27 to 5.55)."

## Deterministic Forensic Verification

Executing `tools/forensics/stat_consistency.py` (`verify_contingency`) against the SHA-256-verified JATS XML of `PMC4921029` confirms `CONTINGENCY_MARGIN_IMPOSSIBILITY` on Checks 1 through 5 and `REPRODUCED_CLEAN` on control Checks 6 and 7:

- Check 1 (`c1_trial_reg_icmje_pct_impossibility`): `27 / 106 = 25.47%` (rounds to `25%`, matching Table 1 row 26), contradicting the printed `35 %` by 9.53 percentage points (`verdict_code = CONTINGENCY_MARGIN_IMPOSSIBILITY`).
- Check 2 (`c2_tbl1_2007_web_address_pct_impossibility`): Under the bolded 2007 CONSORT denominator `62`, `46 / 62 = 74.19%` (rounds to `74%`), contradicting the printed `58 %` by 16.19 percentage points (`verdict_code = CONTINGENCY_MARGIN_IMPOSSIBILITY`).
- Check 3 (`c3_tbl1_2003_1996_stmt_pct_impossibility`): Under the bolded 2003 CONSORT denominator `36`, `9 / 36 = 25.00%`, contradicting the printed `17 %` by 8.00 percentage points (`verdict_code = CONTINGENCY_MARGIN_IMPOSSIBILITY`).
- Check 4 (`c4_tbl1_2003_icmje_web_pct_impossibility`): Under the bolded 2003 ICMJE denominator `72`, `23 / 72 = 31.94%` (rounds to `32%`), contradicting the printed `40 %` by 8.06 percentage points (`verdict_code = CONTINGENCY_MARGIN_IMPOSSIBILITY`).
- Check 5 (`c5_abstract_checklist_flow_pct_impossibility`): Using the paper's own counts (`n = 38` checklist, `n = 39` flow diagram out of `106` CONSORT endorsers in Table 1 rows 5 and 6 and Results `sec[3]/sec[1]/p[2]`), `38 / 106 = 35.85%` (`36%`) and `39 / 106 = 36.79%` (`37%`), contradicting the Abstract's `38 %` and `39 %` (`verdict_code = CONTINGENCY_MARGIN_IMPOSSIBILITY`).
- Checks 6 and 7 (`c6_rr_icmje_consort_clean`, `c7_rr_trial_reg_consort_clean`): Both 2x2 contingency tables sum cleanly to `N = 168` (`[[97, 9], [33, 29]]` and `[[91, 15], [15, 47]]`), every cell percentage matches to the nearest integer, and exact Wald relative risks (`1.7193`, 95% CI `1.3518 to 2.1866`; `3.5484`, 95% CI `2.2686 to 5.5503`) reproduce the published `1.72 (1.35 to 2.19)` and `3.55 (2.27 to 5.55)` (`verdict_code = REPRODUCED_CLEAN`).

![Mechanism diagram](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

Each confirmed discrepancy exhibits a traceable arithmetic mechanism rather than ambiguous rounding:

- In Check 1, the sentence immediately before `"27/106 journals (35 %)"` states that `78 (74 %)` journals required trial registration. Dividing `27` by `78` gives `34.62%`, which rounds to `35%`, showing that the wrong subgroup denominator (`78`) was used for the prose percentage even though the fraction itself prints `27/106` and Table 1 prints `27 (25 %)`.
- In Check 2, fetching upstream Hopewell et al. 2008 (`PMC2359733`, SHA-256 `70e7fe76881ba31338786a4404109a7e7e82f3a878c0ac1366e1eb117e7dd99b`) proves that Table 1 of the 2008 paper reported `CONSORT Statement 62 (38%)` and `Web address 46 *` with no percentage. Thus `58 %` was newly miscalculated in `PMC4921029` (possibly from `36/62 = 58.06%`). That 16-percentage-point error visually magnifies the reported 2007-to-2014 rise in CONSORT website links from 5 percentage points (`74%` to `79%`) to 21 percentage points (`58%` to `79%`).
- In Check 3, `6 / 36 = 16.67%` rounds to `17%`, suggesting the 2007 count (`6`) was divided by the 2003 denominator (`36`) instead of `9 / 36 = 25%`.
- In Check 5, the Abstract printed the raw counts (`n = 38` and `n = 39`) directly as percentages (`38 %` and `39 %`) instead of `36 %` and `37 %`.

Four secondary internal inconsistencies appear elsewhere in `PMC4921029` and corroborate the pattern of copy-transcription slips: (1) Results `sec[3]/sec[4]/p` states that 14 of 39 publishers published more than one journal, whereas Table 3 lists 16 multi-journal publishers totaling 145 journals (`145 + (39 - 16) = 168` exactly); (2) Discussion `sec[4]/p[1]` claims `90 %` of endorsing journals linked to the CONSORT website (conflating the `90%` = `117/130` ICMJE website rate with the `79%` = `84/106` CONSORT website rate) and describes the 2007-to-2014 endorsement rise as a `63 %` relative increase instead of Results' `66 %`; (3) Results `sec[3]/sec[3]/p[2]` reports `Thirteen journals (12 %)` with no trial-registry link, whereas Table 1 row 31 prints `None: 14 (13 %)` (summing the six registry rows to `106`, whereas `13` sums to `105`); and (4) Results `sec[3]/sec[3]/p[1]` prints `59 (50 %)` for obsolete ICMJE citations (`59/117 = 50.4%`, even though only `92%` of those `59` linked to the website), whereas Table 1 row 19 prints `59 (45 %)` (`59/130 = 45.4%`).

## Falsification Checks & Alternative Explanations

We tested rounding, missing-data footnotes, and alternative denominators across all five confirmed checks. Table 1 Footnote 1 states verbatim: "Bolded rows are the denominator for the numbers immediately following." Every adjacent row in the 2014, 2007, and 2003 blocks obeys that exact rule (for example, in 2003 CONSORT: `16/36 = 44%`, `16/36 = 44%`, `3/36 = 8%`; in 2003 ICMJE: `27/72 = 38%`, `41/72 = 57%`, `4/72 = 6%`). Footnote `b` (`Web address was misspelled, n = 2`) and Footnote `d` (`Reference to an article citing the 1996 CONSORT Statement, n = 1`) do not change the denominators, and even subtracting those subsets yields `44/62 = 70.97%` (not `58%`) and `8/36 = 22.22%` (not `17%`). For Check 5, neither `N = 168` (`23%`, `23%`) nor `N = 44` (`86%`, `89%`) reproduces `38%` or `39%`. Meanwhile, all nine rows of Table 2 (CONSORT extensions against `N = 168`), both relative-risk 2x2 tables, all 24 DOI-bearing references checked against OpenAlex, and the editorial competing-interest disclosure (stating that DGA was Co-Editor-in-Chief and KFS was on the editorial board of Trials with no role in manuscript handling) passed cleanly.

## Limitations & Scope of Verdict

This audit establishes five deterministic percentage-conservation failures inside `PMC4921029` (plus four secondary text-to-table inconsistencies) without evaluating the external Open Science Framework dataset (`https://osf.io/xb3jv/`) or re-auditing the 168 journal websites from 2014. Because the paper's core relative-risk findings (`RR 1.72` and `RR 3.55`) and primary 2014 endorsement totals (`106/168 = 63%`) reproduce cleanly, these findings document localized arithmetic and transcription errors in reporting percentages rather than invalidity of the underlying 2014 journal survey.

## License & AI-Assistance Disclosure

Audit narrative, proof JSON, source snapshot, and SVG diagram are dedicated to the public domain under `CC0-1.0`. Verification code in `tools/` is licensed under `Apache-2.0`. This audit bundle was prepared with AI assistance (`antigravity-top10`) and verified deterministically against SHA-256-pinned NCBI PMC JATS XML records (`PMC4921029` and `PMC2359733`) with RFC 3161 cryptographic timestamping.

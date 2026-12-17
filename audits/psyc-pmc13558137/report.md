# Audit Report: Evaluating the effectiveness of an educational curriculum on physician comfort in screening and managing eating disorders in the outpatient pediatric setting.

- Work ID: `psyc-pmc13558137`
- Track: `psych-behavior`
- DOI: `10.3389/fped.2026.1897533`
- PMCID: `PMC13558137`
- Journal: `Frontiers in pediatrics`

## Target Work & Canonical Source Anchors

Begaj et al. (2026) conducted a single-center pre/post educational cohort study (IRB `#CHLA-24-00118`) at a Children's Hospital Los Angeles (CHLA) AltaMed outpatient pediatric clinic to test whether five one-hour educational lectures delivered in partnership with Equip Health plus an Epic EMR screening dot phrase (`.EDscreen`) improved physician self-reported comfort and screening rates over six months. Thirty-five physicians enrolled, 25 completed baseline Survey 1, 7 completed three-month Survey 2, 23 completed six-month Survey 3, and 11 matched complete-case physicians were analyzed via Wilcoxon signed-rank tests with bootstrap 95% confidence intervals.

This audit anchors deterministically to the immutable canonical Europe PMC / NCBI JATS XML (`pmc_pmc13558137`):

- `pmc_pmc13558137` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13558137&retmode=xml` (SHA-256: `592e47b187c50c83edca656aea375e9f47773cbe406d8beffdd4489e01e2859f`)

Author `<contrib>` tags in JATS XML contain only the four authors (`contrib-type="author"`), with first author Xhesika Begaj (`ORCID 0000-0002-5308-3490`, `OpenAlex A5079448200`) and senior author Colleen Kraft (`OpenAlex A5018571002`); handling editor Paula Diogo (University of Lisbon) and reviewers Mohsen Khosravi and Janet Lee are recorded in `<fn-group>` rather than `<contrib>` metadata, so `work_meta.editors` remains empty. For cross-audit institutional context (`University of Southern California`, `ROR 03taz7m60`), the six previously completed USC audits in `priority_profile.json` all concluded `REPRODUCED_CLEAN` (`0` confirmed prior-finding links), while three related catalog entries (`clin-pmc12796553`, `clin-pmc5754736`, `nutr-pmc13660046`) remain unaudited.

## Audited Claims & Verbatim Quotes

Primary comfort gains across all three domains and patient-screening increases hold cleanly across the Abstract, Table 1, Table 2 row 1, and Results text. However, Table 2 row 2 reports a post-intervention positive screening/diagnosis percentage of `15%` alongside a `+0 pp` change from the `5%` baseline, contradicting Results section 3.3 paragraph 3:

> "screening comfort rose from 5.0 to 8.0 ( p = 0.0010), anorexia/restrictive eating disorder management comfort rose from 3.0 to 6.0 ( p = 0.0164), and binge eating management comfort rose from 2.0 to 7.0 ( p = 0.0090)." (`pmc_pmc13558137`, Abstract)

> "% Patients Screened ( n = 11) 5% [IQR 5%–15%] 45% [IQR 15%–75%] +40 pp 0.0039 Yes" (`pmc_pmc13558137`, Table 2 row 1)

> "% Screened Positive/Diagnosed ( n = 11) 5% [IQR 5%–5%] 15% [IQR 5%–15%] +0 pp 0.0625 No" (`pmc_pmc13558137`, Table 2 row 2)

> "The median remained at 5% in both the baseline (IQR 5%–5%) and follow-up (IQR 5%–15%) surveys, corresponding to an estimated median change of 0 percentage points (95% CI 0–10; p = 0.0625; r = 1.000)." (`pmc_pmc13558137`, Results section 3.3 paragraph 3)

## Deterministic Forensic Verification

Check `chk_01_table2_positive_median_mismatch` (`claim_consistency`, `mode="matched"`) confirms `CLAIM_CONSISTENCY_MISMATCH` between Table 2 row 2 (`15% [IQR 5%–15%]` under the `Post Mean` column header) and Results section 3.3 paragraph 3 (`5%`), yielding a `10`-percentage-point discrepancy on the same `n = 11` six-month follow-up cohort (`severity_tier = tier2_table_arithmetic`, `headline_finding_impact = does_not_affect_headline`). All six sibling verification checks returned `REPRODUCED_CLEAN`:

1. `chk_02_table2_screened_pct_clean`: Table 2 row 1 (`45% [IQR 15%–75%]`) matches Results section 3.3 paragraph 2 (`45% (IQR 15%–75%)`), establishing that Table 2 columns duplicate Results medians despite `Pre Mean`, `Post Mean`, and `Mean Change` headers.
2. `chk_03_table1_comfort_headline_clean`: Abstract screening comfort (`5.0` to `8.0`, `p = 0.0010`) matches Table 1 row 1 verbatim.
3. `chk_04_reexecution_wilcoxon_survey_clean`: Sandboxed execution of `repro.py` against SHA-256-verified `PMC13558137_fullText.xml` confirms `8.0 - 5.0 = 3.0` (`+3.00`), verifies `0` mismatches across all `10` printed survey percentages (`25/35 = 71.4%`, `7/35 = 20.0%`, `23/35 = 65.7%`, `24/25 = 96%`, `23/25 = 92%`, `21/25 = 84%`, `18/25 = 72%`, `10/25 = 40%`, `15/23 = 65%`, `20/23 = 87%`), and confirms exact Wilcoxon `n = 11` exact-tail bounds (`2/2048 = 0.0010`, `2/512 = 0.0039` with two tied zeros, `2/32 = 0.0625` with six tied zeros).
4. `chk_05_contingency_survey_rates_clean`: Survey completion counts (`[[25], [7], [23]]` out of `35` enrolled physicians) reproduce `71.4%`, `20.0%`, and `65.7%` within one-decimal rounding bounds.
5. `chk_06_editorial_timeline_clean`: Receipt (`2026-06-01`), acceptance (`2026-08-18`), and online publication (`2026-08-27`, `78`-day turnaround) show no timeline inversions or hyper-fast acceptance stamps.
6. `chk_07_llm_prompt_residue_clean`: Full JATS body scan finds `0` unedited conversational AI boilerplate or refusal matches, consistent with authors reviewing manuscript text after disclosed Claude language editing.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Under an exact `n = 11` paired analysis, replacing Table 2 row 2's printed `15%` with `5%` resolves both the external conflict against Results paragraph 3 and Table 2's internal mean-change arithmetic (`15% - 5% = +10 pp` vs printed `+0 pp`). Because `[IQR 5%–15%]` appears immediately after the cell point value, `15%` reflects a plausible transcription slip copying the Q3 upper quartile (`15%`) into the point-estimate slot while copying Table 2's column headers (`Pre Mean`, `Post Mean`, `Mean Change`) from a parametric draft template even though all reported statistics are Wilcoxon medians and IQRs.

We also tested two apparent secondary numerical puzzles counterfactually:

1. In Table 1 row 3 (binge eating comfort), baseline median `2.0 [IQR 2–4]` rises to `7.0 [IQR 4–7]`, a median difference between marginal medians of `+5.0`, yet the table prints `+3.00`. Because paired Hodges-Lehmann shift equals the median of pairwise Walsh averages of differences `(Post_i - Pre_i)` rather than `Median(Post) - Median(Pre)`, `repro.py` constructs an `n = 11` integer dataset on `[1, 10]` with exact `Q1 = 2, Median = 2, Q3 = 4` (pre), `Q1 = 4, Median = 7, Q3 = 7` (post), and exact Hodges-Lehmann `+3.00`, confirming mathematical feasibility.
2. In Results section 3.1, `25` physicians completed Survey 1 (with `10` completing baseline only, leaving `25 - 10 = 15` completers of both) and `23` completed Survey 3 (with `8` completing follow-up only, also leaving `23 - 8 = 15`), yet only `11` entered paired analysis and only `1` (`ID 030`) was excluded for non-attendance (`gap = 3`). Because Methods section 2.6 requires both attendance and matching across surveys via self-entered unique numeric codes, we record this `3`-participant gap as `inconclusive` in `examination_inventory` pending the raw Google Forms ID table.

## Falsification Checks & Alternative Explanations

Four alternative explanations were tested against the canonical record:

1. Could Table 2 column 3 (`15%`) represent an arithmetic Post Mean while Results (`5%`) reports the Post Median? Rejected independently twice: Table 2 Row 1 copies the Results medians and IQRs verbatim (`5% [IQR 5%–15%]`, `45% [IQR 15%–75%]`, `+40 pp`), and under linearity of the mean on `n = 11` paired observations (`ID 030 excluded from all analyses`), `Pre Mean = 5%` and `Post Mean = 15%` require `Mean Change = +10 pp`, contradicting Table 2's printed `+0 pp`.
2. Reference integrity and citation fidelity: Although precheck logged `HTTP Error 400` during batched DOI lookup, individual OpenAlex queries resolved all `8/8` reference DOIs with `0` retractions, Crossref recorded `update-to: None`, and full-text XML inspection of cited open-access works `PMC7807397` (Lebow 2021: `mean 5.53, SD 2.09, n = 60`), `PMC12662879` (Laboe 2025: `637` programs, `81%`), and `PMC9875472` (Moreno 2023: `one-third`, `half`) confirmed cited figures.
3. Editorial cartel and COI screening: Reference-list checks show `0` of `8` bibliography entries cite handling editor `Paula Diogo` or reviewers `Mohsen Khosravi` and `Janet Lee`. CHLA advocacy funding and curriculum collaboration with Equip Health are explicitly disclosed in Methods, Funding, and Acknowledgments.
4. Tie-corrected Wilcoxon p-value feasibility (`0.0010`, `0.0164`, `0.0090`, `0.0039`, `0.0625`): Discrete `n = 11` simulations confirm `0.0010 = 2/2048` (all pairs same sign), `0.0039 = 2/512` (two zeros), `0.0625 = 2/32` (six zeros), and `0.0164` and `0.0090` are feasible under tie-corrected asymptotic Wilcoxon approximations.

## Limitations & Scope of Verdict

Because no supplemental dataset or Google Forms identifier log accompanies the article, individual respondent scores, tie counts, and the `3`-participant survey-ID matching gap could not be re-executed at the microdata level; findings are bounded to verbatim JATS XML text, Crossref metadata, OpenAlex API records, and referenced open-access PMC XML articles. Consigliere MCP governance was inactive in this runtime and could not execute evidence logging through that server.

## License & AI-Assistance Disclosure

Audit prose, structured evidence JSON (`proof.json`, `source_snapshot.json`), and SVG diagrams are released under `CC0-1.0`; verification scripts (`repro.py`) are released under `Apache-2.0`. An AI auditing agent (`antigravity-hourly`) authored the deterministic verification checks, counterfactual script, diagram, and report.

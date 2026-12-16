# Forensic Audit Report: Rheinbay et al. (2020), PCAWG Non-Coding Somatic Drivers

Work ID: `ml-pmc7054214` | DOI: `10.1038/s41586-020-1965-x` | PMCID: `PMC7054214` | OpenAlex: `W3004859565`
Audited: `2026-12-16 10:25 CST` (`America/Chicago`) | Stratum: `stratified_random` | Track: `ml-compbio` | Model: `antigravity-hourly`
Bundle License: `CC0-1.0` | Verifier Code License: `Apache-2.0` | Verdict: `FINDING_CONFIRMED` (`does_not_affect_headline`, `tier2_table_arithmetic`)

## Target Work & Canonical Source Anchors

This audit examines Rheinbay, Nielsen, Abascal, Wala et al., "Analyses of non-coding somatic drivers in 2,658 cancer whole genomes," *Nature* (`2020-02-05`, DOI `10.1038/s41586-020-1965-x`, PMCID `PMC7054214`). The canonical JATS XML record (`pmc_pmc7054214`) is published under a CC-BY-4.0 license and includes `1,622` author `<contrib>` entries, `0` non-author or handling-editor entries, a `682`-day peer-review interval (`2018-01-19` received, `2019-12-02` accepted, `2020-02-05` published), and `69` listed bibliography items.

Prior scrutiny records show `0` PubPeer feedback entries for `10.1038/s41586-020-1965-x` and one published Author Correction (`10.1038/s41586-022-05599-9`, `PMC9931557`, published online `2023-01-25` and in print `2023-02-16`). Full-text XML verification of `PMC9931557` confirms that the correction appended the Pan-Cancer Analysis of Whole Genomes (PCAWG) Consortium author list and updated affiliations for two authors while leaving all numerical results, figures, and supplementary files unchanged. Canonical anchors pin the main XML (`pmc_pmc7054214`), the correction XML (`pmc_pmc9931557`), the OpenAlex target and Reference 7 records, the Supplementary Data workbook (`MOESM4_ESM.xlsx`), an exact CC-BY-4.0 worksheet extract (`sources/moesm4_tables.txt`), the Supplementary Notes PDF (`MOESM3_ESM.pdf`), main and extended-data figures (`Fig2_HTML.jpg`, `Fig4_HTML.jpg`, `Fig7_ESM.jpg`, `Fig8_ESM.jpg`), and the pinned GitHub tree for `broadinstitute/getzlab-PCAWG-power_calculations` (`419b63ae1da1bc02d73830da7ce61d711f99a71d`).

## Audited Claims & Verbatim Quotes

In Results section `sec[12]/p[3]`, the main text summarizes the NBR background excess-mutation model across `603` Cancer Gene Census (`CGC` v80) genes in `936` high-detection-sensitivity tumors (`Pancan-no-skin-melanoma-lymph`): "Overall, this approach predicted more than 1,475 driver mutations" (with a 95% confidence interval of `1,410` to `1,687` from `1,069` SNVs and `406` indels) in protein-coding sequences of these cancer genes (`Fig. 4d`), compared with `96` (`95% CI 30-190`) estimated driver mutations in promoters (`73` attributed to `TERT`), `22` (`95% CI 0-88`) in `5'UTRs`, and `68` (`95% CI 0-178`) in `3'UTRs`. Every confidence interval in that passage matches the `Expression 2` model row (`R9`) of `Supplementary Table 8` in `MOESM4_ESM.xlsx`, yet all four maximum-likelihood point estimates in `Table 8` are higher (`1547` in CDS, `109` in promoters, `27` in `5'UTR`, and `73` in `3'UTR`).

Additional audited prose-versus-supplement claims include the `TOB1` `3'UTR` expression fold change in `sec[5]/p[5]` ("P = 0.053, fold difference = 0.7") compared with `Supplementary Table 10` (`R8`: `0.7862408`, `p = 0.05338196`), `GALNTL5` promoter expression P values between `Supplementary Table 5` (`R61`/`R97`: `exp_p = 0.37328075`) and `Supplementary Table 10` (`R15`: `0.4422925`), point-mutation candidate filtering counts (`1,294` pre-filter hits in `520` unique elements -> `589` removed -> `705` retained across `602` coding + `103` non-coding hits in `sec[3..5]/p[1]`), structural-variant counts (`53` SRBs partitioned into `8` fusion-like and `45` dispersed in `sec[9]/p[2]`, plus `90` SRJs partitioned into `13` known and `77` novel, with `26` at robustness `>= 3` and `22` stated for doubled rate in `sec[11]/p[1]`), and passenger gene counts (`19,082` in Methods `sec[14]/sec[15]/p[1]`).

## Deterministic Forensic Verification

Deterministic `claim_consistency`, `citation_forensics`, `subpanel_duplication`, `paper_code_drift`, `editorial_and_cartel_forensics`, and `llm_and_reference_forensics` checks in [proof.json](proof.json) and visual checks summarized in [diagrams/mechanism.svg](diagrams/mechanism.svg) establish five matched arithmetic or cross-table mismatches alongside clean conservation, figure, citation, timeline, and code checks.

| Comparison | Main Text or Primary Table | Companion Source | Discrepancy / Check Outcome |
| --- | --- | --- | --- |
| 603-gene CDS excess drivers | `1,475` (`1,069` SNV + `406` indel, CI `[1,410-1,687]`) | `Table 8 R9`: `1,547` (`[1410-1687]`), `Note 11`: `1,118` SNV | Mismatch (`72` total, `49` SNVs) |
| 603-gene regulatory excess | Promoter `96`, `5'UTR` `22`, `3'UTR` `68` | `Table 8 R9`: `109`, `27`, `73` (same CIs) | Mismatch (`13`, `5`, `5`) |
| `TOB1` `3'UTR` fold difference | `0.7` (`sec[5]/p[5]`) | `Table 10 R8`: `0.7862408` (rounds to `0.8`) | Mismatch (`0.086` > `0.050` tol) |
| `GALNTL5` expression P value | `Table 5 R61/R97`: `0.37328075` (`Fig. 4a`: `0.37`) | `Table 10 R15`: `0.4422925` (`3` mut, `43` wt) | Mismatch (`0.069` difference) |
| Point-mutation filter flow | `1,294` -> `589` removed -> `705` (`602 + 103`) | `Tables 4-5` match exact, `Ext. Fig. 3c`: `1,276` | Flow clean, `Ext. Fig. 3c` omits `18` |
| `Table 15` SRJ counts | `90 = 13 + 77`, `26` >= 3, `22` doubled rate | `Table 15`: `90` (`13 + 77`), `26` >= 3, `18` in `[2, 3)` | Flow clean, prose `22` vs `18` rows |
| Figures, Refs, Timeline, Code | `15/15` figs, `69/69` refs, `682` d, `power_nb` | Clean subpanels, OpenAlex, tree artifacts | Clean across all auxiliary layers |

All four primary driver-filter flows pass exact integer conservation in `proof.json` (`748 + 546 = 1,294 = 602 + 103 + 589`, `193 + 327 = 520 = 143 + 36 + 341`, `8 + 45 = 53` SRBs, and `13 + 77 = 90` SRJs), `Table 19` LOH ratios reproduce directly from cell counts (`0.7059`, `0.6667`, `1.1822`, `0.7000` with ratios `0.9518`, `0.9002`, `1.5904`, `1.0017`), `0` of `69` cited references show retractions in OpenAlex, all `15` S3 figures pass `subpanel_duplication` with `0` candidate pairs, `review_timeline_impossibility` (`682` days) and `llm_prompt_residue` (`0` hits) pass clean, and the pinned `PCAWG power analyses.ipynb` tree confirms removal of `<20`-sample cohorts and `lncrna.prom` matching Fig. 4a.

## Counterfactual Mechanism & Sensitivity Analysis

If the `sec[12]/p[3]` prose is updated to match the `Expression 2` estimates in `Supplementary Table 8`, `Fig. 4d`, and `Supplementary Note 11` (`1,547` coding driver mutations vs. `109` promoter, `27` `5'UTR`, and `73` `3'UTR` mutations), total non-coding cis-regulatory excess (`209` across all three non-coding classes) remains under one-seventh of the protein-coding excess (`1,547`). Likewise, correcting `TOB1` fold change from `0.7` to `0.8` (`0.7862408`) leaves its nominal `P = 0.053` trend unchanged, and correcting the doubled-rate SRJ count from `22` to `18` leaves all `90` significant SRJs and the `26` tripling-resilient SRJs unchanged. None of the five internal transcription or version mismatches alters the paper's core scientific conclusions (`does_not_affect_headline`).

## Falsification Checks & Alternative Explanations

Before confirming any mismatch, we tested five alternative explanations:

1. Alternative covariate specification in `Table 8`: We checked all four models in `Supplementary Table 8` (`Basic`, `Copy number`, `Expression 1`, `Expression 2`). None yields `(1,475, 96, 22, 68)`, while only `Expression 2` produces the exact four 95% CIs printed in `sec[12]/p[3]`, confirming stale MLEs paired with `Expression 2` CIs. Pixel measurement of `Fig. 4d` (`x = 348 px` at `0` and `x = 577 px` at `1,500`, with the CDS bar right edge at `x = 584 px`, i.e., `1,546` mutations) confirms `Fig. 4d` plots `1,547` rather than `1,475` (`x = 573 px`).

2. `"More than 1,475"` lower-bound framing: Even if `1,475` were read as an imprecise lower bound, its parenthetical decomposition `1,069 SNVs and 406 indels` sums to `1,475` and conflicts with `Supplementary Note 11` (`MOESM3` p. 35: `1,118` CDS driver substitutions), while `96`, `22`, and `68` carry no inequality qualifier.

3. `Table 10` vs. `Table 5` and `Extended Data Fig. 4a`: Checking BH step-up FDR across all `16` rows in `Table 10` shows exact `N = 17` scaling from `rank 1` through `rank 16` (e.g., `TOB1`: `0.05338196 * 17 / 8 = 0.113436665`), showing one omitted test in the `17`-test BH family. Conversely, `Extended Data Fig. 4a` `MTG2` (`wt = 1,184` vs. `973`) and `HES1` (`wt = 1,181` vs. `970`) plot full RNA-seq cohort sizes rather than `Pancan-no-skin-melanoma-lymph` counts (`979`), while `GALNTL5` (`n = 3` vs. `43`) retains `P = 0.37` matching `Table 5` (`0.37328`) rather than `Table 10` (`0.44229`).

4. `Table 15` known vs. novel and robustness thresholds: Reading `Supplementary Note 8` (`MOESM3` p. 28) resolved `R78` (`THADA-IGF2BP3`, only `1` PubMed paper, excluded under the `> 1` sample filter), confirming `13` known and `77` novel SRJs cleanly. Sorting all `90` rows by `Robustness factor` leaves `26` at `>= 3.0` (`11` known + `15` novel) and only `18` in `[2.0, 3.0)` (`44` total `>= 2.0`), refuting `22` (`48` total) under the explicit column definition.

5. Automated `.xlsx` tamper heuristic (`verify_spreadsheet_forensics`): Direct ZIP/XML inspection ruled out the automated `SPREADSHEET_OR_MICRODATA_TAMPER_ANOMALY` alert on `MOESM4_ESM.xlsx` as benign formatting and genomic tiling artifacts: `Table 9` `start`/`end` offset `1999.0` represents tiled `2`-kb genomic windows (`end = start + 1,999`), and precision warnings flag integer `"1"` floor q-values alongside full-precision scientific p-values. `Table 19` (`19,083` passengers), `Methods` (`19,082`), and `Supplementary Note 12` (`19,107` passengers and `"603 CGC genes combined with 157 genes"` for `757`) reflect minor cross-section count drift.

## Limitations & Scope of Verdict

Because ICGC controlled-access somatic MAF/SV/CNA callsets (`syn7152699`, `syn8042988`, `syn7596712`), BAM coverage BigWig tracks, and full local execution of MATLAB (`SVsig`) and R (`pvalue_run.R`) pipelines were outside public live-fetch scope, this audit did not re-run genome-wide permutation or empirical Brown combination from raw variant calls. Separately, `raw.githubusercontent.com` closed HTTP connections from this environment during individual source file tests (script inspection ran via `api.github.com` base64 contents endpoints, and the pinned `repo_tree_json` is anchored via `api.github.com`). The `consigliere` MCP server (`get_life_context`, `check_authority`, `log_evidence`) was inactive in this runtime environment during the audit cycle. All confirmed findings concern internal arithmetic and version synchronization between main text, supplementary notes, and supplementary tables while leaving the primary conclusions of Rheinbay et al. (2020) intact.

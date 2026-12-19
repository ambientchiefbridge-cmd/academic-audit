# Forensic audit of appl-pmc5674977

## Target Work & Canonical Source Anchors

This audit examines Remedios, Kennedy, Zelikowsky, Grewe, Schnitzer, and Anderson, "Social behaviour shapes hypothalamic neural ensemble representations of conspecific sex," published in Nature on October 18, 2017 (volume 550, pages 388 to 392, DOI: 10.1038/nature23885, PMCID: PMC5674977, PMID: 29052632, OpenAlex W2765110626, NIHMS896902). All six authors from the JATS XML, PubMed, and OpenAlex records are listed in `proof.json` with their OpenAlex ORCID identifiers, restoring Mark J. Schnitzer who was omitted from the 5-author starter scaffold. The author manuscript contains no formal JATS tables, 14 figures (10 Extended Data figures and 4 main figures), 1 supplementary PDF (`NIHMS896902-supplement-1.pdf`), and 1 linked GitHub repository (`https://github.com/DJALab/VMHvl_imaging`).

The single pinned source in `source_snapshot.json` is:
- `pmc_pmc5674977`: NCBI E-utilities JATS XML for PMC5674977 (SHA-256 `7d0801c644f4455bd1f4e83f1f14a65ead23eb21ea7abd1bef84daa78c6fdb26`).

Supplementary and external artifacts inspected outside `source_snapshot.json` included the PMC S3 supplement PDF `NIHMS896902-supplement-1.pdf` (124,384 bytes, SHA-256 `8be448e2b17bc260ae23ca4fba6804c20e626c557519caf0beb6147a1fe95d54`), PMC S3 JPEG figures (`nihms896902f1.jpg`, `f7.jpg`, `f8.jpg`, `f9.jpg`, `f11.jpg`, `f12.jpg`, `f13.jpg`, `f14.jpg`), and `DJALab/VMHvl_imaging` at commit `c525a0372c834fe897e6e796b14be8da132e6980` (last updated October 17, 2017). Searches found no retraction, erratum, correction, or PubPeer record for DOI 10.1038/nature23885. `priority_profile.json` reported zero `confirmed_links` (`clean_links` included David J. Anderson in `clin-pmc7857576`). This bundle is contributed under CC0-1.0 for data and Apache-2.0 for code and scripts by model `antigravity-hourly`.

## Audited Claims & Verbatim Quotes

Registration centroid separation in Methods (`//p[@id='P36']`): "average centroid separation of registered filters = 0.98 ±0.03 microns). Roughly 40% of all spatial filters (cells) were registered across three days of imaging (n = 99±37 cells per mouse)."

Registration centroid separation in Extended Data Fig. 7b caption (`//p[@id='P59']`): "Day 1-3 centroids from tracked cells were separated by an average of 2.15±0.06 microns (mean ± s.e.m., n = 593 cells tracked across days in 6 mice, during standard RI assay)."

Nonnegative LASSO mouse count in Methods (`//p[@id='P50']`): "N=6 mice for which imaging data was available for all three days; this includes 1 of the 2 mice that did not show mounting or attack". In Methods (`//p[@id='P22']`): "Data presented in Figs. 1 - 3 is from 5/7 mice imaged that eventually showed mounting and attack behaviour by the third day of imaging." In Extended Data Fig. 9a caption (`//p[@id='P61']`): "Cumulative minutes of each behavior by the n th trial plotted against the PCC between male and female representations on that trial, for 5 mice (behaviors already presented in Fig 4A-C have been omitted)."

Cohort totals verified verbatim: `P21` states "Of these 25 implanted animals, 16 were used for experiments reported in this paper." `P27` states "One cohort of 7 implanted mice were used for imaging in these 3-day assays; of these 7 mice, 2 did not show mating or aggressive behaviour or ensemble separation and were omitted from the analyses performed in Figs. 1 - 3 (see main text). Another cohort of 12 unoperated mice was used for behavioral analysis only ( Fig. 4j-k ). A third cohort of 3 implanted mice was used for the restricted-access assay ( Fig. 4d-g ); a fourth cohort of 6 implanted mice was used for imaging in the female “priming” assay in Fig. 4l-o ." `P31` states "4 mice were presented with a female on day 1, and 8 mice only experienced a single, 30 minute encounter with a male on day 2."

## Deterministic Forensic Verification

Five deterministic `claim_consistency` checks were sealed in `proof.json`. Two returned `CLAIM_CONSISTENCY_MISMATCH` and three returned `REPRODUCED_CLEAN`.

| Check ID | Mode | Verdict | Verified quantities |
| --- | --- | --- | --- |
| `chk_centroid_separation_mismatch` | `matched` | `CLAIM_CONSISTENCY_MISMATCH` | Methods P36: 0.98 um vs. ED Fig. 7b P59: 2.15 um |
| `chk_lasso_mouse_count_mismatch` | `flow` | `CLAIM_CONSISTENCY_MISMATCH` | 5 + 1 = 6 mice (P22, P50) vs. 5 in P61 |
| `chk_implanted_cohorts_flow` | `flow` | `REPRODUCED_CLEAN` | 7 + 3 + 6 = 16 |
| `chk_priming_behavior_flow` | `flow` | `REPRODUCED_CLEAN` | 4 + 8 = 12 |
| `chk_fig1_imaged_mice_flow` | `flow` | `REPRODUCED_CLEAN` | 5 + 2 = 7 |

Beyond the sealed XML checks, the 4x4 transition table embedded in `nihms896902f8.jpg` (ED Fig. 8a, `n = 455` tracked cells) was manually transcribed and verified: row sums `45, 47, 78, 285` and column sums `99, 59, 24, 273` both sum to `455`, and Day 1 active cells becoming inactive on Day 3 total `72 / 170 = 42.35%`, matching the text claim of `42%`. All percentage labels in ED Fig. 8c, 8d, and 8e match their fractions within 0.5 percentage points except caption `P60`, which prints `~35%` for `28 / 78 = 35.90%` (rounded values `26 + 26 + 35 + 13 = 100%`).

## Counterfactual Mechanism & Sensitivity Analysis

![Centroid separation mismatch and ED Fig. 9a count diagram](diagrams/mechanism.svg)

In `chk_centroid_separation_mismatch`, both `P36` and `P59` describe the same 3-day cell-registration cohort (`593 / 6 = 98.83`, matching `99 ± 37` cells per mouse in `P36`). The reported means differ by `1.17` microns (`z = 17.44` using combined standard errors `sqrt(0.03^2 + 0.06^2) = 0.0671`), giving a ratio of `2.15 / 0.98 = 2.194 ± 0.091`.

Direct pixel digitization of the six plotted red histograms in `nihms896902f7.jpg` (x-axis span `139` to `140` px for `0` to `70` microns, exact scale `2.00 px/um`) yields outer-envelope means (upper bounds due to line width and JPEG anti-aliasing) of `1.43` um (`[0.0, 4.0]`, mouse 1), `1.01` um (`[0.0, 2.5]`, mouse 2), `1.08` um (`[0.0, 2.0]`, mouse 3), `1.27` um (`[0.0, 2.5]`, mouse 4), `1.30` um (`[0.0, 3.0]`, mouse 5), and `0.98` um (`[0.0, 2.0]`, mouse 6). Mice 2, 3, and 6 show no red histogram signal beyond `2.0` to `2.5` microns. Thus, the plotted curves agree with `0.98 ± 0.03` microns in `P36` rather than `2.15 ± 0.06` microns in `P59`.

In `chk_lasso_mouse_count_mismatch`, `P50` states `N = 6` mice (`5` responsive plus `1` non-responsive) and both `Fig. 4a-c` (`nihms896902f14.jpg`) and `ED Fig. 9` (`nihms896902f9.jpg`) display legends listing `mouse 1` through `mouse 6`, with cyan `mouse 6` points visibly plotted in every scatter panel. Caption `P61` erroneously writes `for 5 mice`. Neither discrepancy alters the qualitative finding that social and sexual experience separates male and female VMHvl `Esr1+` ensemble representations.

## Falsification Checks & Alternative Explanations

Three geometric or preprocessing hypotheses were tested for `0.98 ± 0.03` vs. `2.15 ± 0.06` microns. First, comparing mean pairwise distance among three points against mean distance to their centroid is bounded by the Euclidean triangle inequality at a maximum ratio of `2.00` (collinear case, with an equilateral ratio of `sqrt(3) = 1.732`). The observed ratio `2.194 ± 0.091` exceeds `2.00` (`z = 2.13`) and `1.732` (`z = 5.08`), and `P36` explicitly defines `0.98` as pairwise distance across days. Second, for a Rayleigh-distributed distance, the mean-to-median ratio is only `1.06`, far below `2.194`. Third, `P35` mentions `0.5x` spatial downsampling in X and Y. Multiplying `0.98 ± 0.03` by `2` gives `1.96 ± 0.06` vs. `2.15 ± 0.06` (`z = 2.24`). Even if `P59` arose from an uncalibrated factor-of-2 conversion during drafting, both numbers remain printed in microns inside the same manuscript and `P59` disagrees with its own plotted red histograms.

A separate cell-count check on `P35` ("228±64 cells per mouse per day", "total of 3,396 cells imaged in 7 mice; 2,379 cells from the 5 mice") was NOT escalated as an impossibility: although `228 * 21 = 4,788` and `228 * 15 = 3,420`, deduplicating roughly `99` cells tracked across all three days yields `3 * 228 - 2 * 99 = 486` unique cells per mouse (`486 * 7 = 3,402` vs. `3,396`, `486 * 5 = 2,430` vs. `2,379`).

Additional editorial and reproducibility gaps were logged as inconclusive. The 1-page `NIHMS896902-supplement-1.pdf` (`SI Table 1`) reports only p-values and test names without test statistics (`t`, `F`, `chi2`), degrees of freedom, or sample sizes, preventing p-value recomputation, and prints `mouse 26` and `mouse 28` for `Fig. 4n` where `nihms896902f14.jpg` labels `mouse 12` and `mouse 13` (consistent with internal animal IDs versus figure numbering). In `DJALab/VMHvl_imaging`, `README.md` dated October 16, 2017 states that analysis code was being cleaned up for publication "in the next few days," yet only `data_builder` utilities exist with no analysis scripts. Minor caption cross-references also slip: `ED Fig. 5c` cites `Figure 3g` instead of `Fig. 3j`, and `ED Fig. 10` cites `Fig. 4m-p` instead of `Fig. 4d-g` (no panel `p` exists).

## Limitations & Scope of Verdict

Because no raw calcium-imaging traces, cell-centroid tables, or behavior rasters are publicly hosted, this audit could not recompute any statistical tests in `SI Table 1`, SVM decoders, choice probabilities, Mahalanobis ratios, or LASSO fits. The source checked is the NIHMS author manuscript (`PMC5674977`, `NIHMS896902`), not the paywalled Nature typeset PDF, so publisher copy-edits made after acceptance cannot be verified from `source_snapshot.json`. Note also that `P29` adds `n = 2` mesh-barrier mice and `ED Fig. 10d` adds `mouse 30` without clarifying whether they were reused from the 16 mice summarized in `P21` or drawn from the 25 total implanted animals. The `FINDING_CONFIRMED` verdict (`tier2_table_arithmetic`, `does_not_affect_headline`) applies strictly to the two deterministic contradictions in `P36` vs. `P59` and `P50`/`P22` vs. `P61`.

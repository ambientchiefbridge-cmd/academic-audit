# Forensic audit of ml-pmc12725706

## Target Work & Canonical Source Anchors

This audit examines Sharma et al. (2025), "Integrating intramuscular fat radiomics with hamstrings-to-quadriceps structure and function ratios to predict future hamstring strain injury," published in PLOS Digital Health on December 23, 2025 (DOI: 10.1371/journal.pdig.0001144; PMCID: PMC12725706; PMID: 41433243). The JATS XML canonical record was retrieved from NCBI PMC E-utilities on December 22, 2026 at 02:25:05 CST (2026-12-22T08:25:05Z; 249,183 bytes; SHA-256 `b9b83c34ed35bd609465434e2fdb0b9b47488742750059be3a1f0ab11fa6eb6b`).

In the JATS metadata, `<contrib-group[2]>` lists one handling editor, Cleva Villanueva (`contrib-type="editor"`, role `Editor`). The manuscript was received June 3, 2025 and accepted December 3, 2025, a 183-day review turnaround. All 17 authors in `<contrib-group[1]>` hold `contrib-type="author"`.

The article's Data Availability statement cites the public repository `https://github.com/Emory-Empathathetic-AI-for-Health-Inst/Hamstring-Injury-Detection` (Apache-2.0 license, pinned commit `13213cf3844d334c9f32076a5658a1fc0fa33341`, committed October 14, 2025). Five Excel feature matrices reside at that commit: `Cross_section_area.xlsx`, `Torque_features.xlsx`, `Injury_profile_features.xlsx`, `Hamstring_radiomics_features.xlsx`, and `Quadricep_radiomics_features.xlsx`. The pinned input used in `repro.py` is `data/Cross_section_area.xlsx` (13,861 bytes; SHA-256 `f2ff0b61949df234f752e86b3da9178bfd8ca30a84e0c21b7ad04399d8179b59`). The repository also references Zenodo record `7213391`, which hosts the cited `statannotations` v0.5 software package rather than study data.

In the priority queue, `ml-pmc12725706` carried 8 `confirmed_links` sharing the funder `NCI NIH HHS`: `appl-pmc5358512` (`NUCLEOTIDE_REAGENT_MISMATCH`), `appl-pmc7850547`, `appl-pmc9140236`, `clin-pmc13157340`, `clin-pmc6656521`, and `nutr-pmc13653217` (`CONTINGENCY_MARGIN_IMPOSSIBILITY`, with `RATIO_CI_OR_SUBGROUP_ARITHMETIC_IMPOSSIBILITY` also on `appl-pmc9140236`), plus `prec-pmc10954546` and `psyc-pmc8939766` (`UNDECLARED_SUBSET_DEPENDENCE`). None of those prior records share authors, co-author teams, handling editor, or journal with `ml-pmc12725706`. Three clean control audits (`prec-pmc6039276`, `prec-pmc6690743`, `prec-pmc6776443`) also share `NCI NIH HHS`, which here funds co-senior author Anant Madabhushi via 12 NCI grants listed in `<funding-group>`.

## Audited Claims & Verbatim Quotes

Table 1 (`/pmc-articleset/article/body/sec[2]/sec[1]/table-wrap`) reports group means, standard deviations, and Wilcoxon rank-sum p-values for 84 uninjured (HS-) and 9 injured (HS+) professional football players. The Table 1 footnote states verbatim:

> P-value stated using Wilcoxon ranksum test.

Row 8 (`tr[8]`) reports hamstring cross-sectional area (`CSA HM`):

> CSA HM (µ ± σ), 16229.01 ± 2384.29 15392.88 ± 2545.90 0.1317

Row 9 (`tr[9]`) reports quadriceps cross-sectional area (`CSA QM`): `23696.66 ± 3165.11` (HS-) vs `23721.55 ± 4047.23` (HS+), `p = 0.9480`. Row 10 (`tr[10]`) reports the anatomical hamstring-to-quadriceps ratio (`AH:Q`): `0.68 ± 0.07` (HS-) vs `0.65 ± 0.04` (HS+), `p = 0.4056`. Row 5 (`tr[5]`) reports prior hamstring strain injury history: `17 yes | 67 no` (HS-) and `5 yes | 4 no` (HS+), matching the Methods statement:

> Of the 93 athletes included in the final analysis, nine participants (prior HSI = 5) developed an in-season HSI [referred to as injured (HS+)], and 84 participants (prior HSI = 17) had no in-season HSI [referred to as uninjured (HS−)].

## Deterministic Forensic Verification

Two deterministic kernel checks executed against the pinned canonical JATS XML and upstream Excel dataset:

1. `chk_csa_pvalue_transposition` (`reexecution_sandbox` running `repro.py` in a network-isolated sandbox): Recomputing the two-sided Wilcoxon rank-sum test (normal approximation without continuity correction, identical to `scipy.stats.ranksums` to machine precision) on `data/Cross_section_area.xlsx` produces `z = 0.831660, p = 0.405601` for `HM_CSA` (HS- mean `16229.011905`, SD `2384.293518`; HS+ mean `15392.888889`, SD `2545.905214`) and `z = 1.507384, p = 0.131712` for `A_H:Q` (HS- mean `0.6879`, SD `0.0772`; HS+ mean `0.6509`, SD `0.0484`). The literal `HM_CSA` p-value (`0.405601`) differs from published Table 1 `CSA HM` (`0.1317`) by `+0.273901`, exceeding the `0.05` divergence threshold. For `QM_CSA`, the recomputed p-value is `0.948195` (published `0.9480`, delta `-0.000195`). All six means and all six sample standard deviations in `Cross_section_area.xlsx`, plus all remaining 16 means and standard deviations in `Torque_features.xlsx` and `Injury_profile_features.xlsx`, match published Table 1 under 2-decimal floor truncation.
2. `chk_table1_prior_injury_margins` (`contingency`): Verifying `[[17, 67], [5, 4]]` confirms exact row totals `[84, 9]`, column totals `[22, 71]`, and grand total `93` with zero arithmetic anomalies (`chi2` uncorrected `p = 0.017814`, Yates `p = 0.050370`, two-sided Fisher exact `p = 0.031501`).

Under the fixed repository taxonomy (`catalog/taxonomy.json`), `reexecution_sandbox` maps any verified non-leakage divergence between the literal Methods execution and a reproducing counterfactual specification to `UNDECLARED_SUBSET_DEPENDENCE`. Here, the verified mechanism is a column-to-row transposition of two Table 1 p-values rather than an undocumented row exclusion.

## Counterfactual Mechanism & Sensitivity Analysis

The deposited file `Cross_section_area.xlsx` orders its numeric columns as `['Participant', 'A_H:Q', 'QM_CSA', 'HM_CSA']`. Evaluating `ranksums` in that column order yields the three-element vector `[0.131712, 0.948195, 0.405601]`. Published Table 1 reverses the row display order to `['CSA HM', 'CSA QM', 'AH:Q']` while displaying `[0.1317, 0.9480, 0.4056]`, which matches the unreversed column-order p-value vector to four decimal places for both `CSA HM` (delta `0.000012`) and `AH:Q` (delta `0.000001`). The diagram in [diagrams/mechanism.svg](diagrams/mechanism.svg) illustrates this row-to-column mapping.

```text
Excel col order : [A_H:Q (0.131712), QM_CSA (0.948195), HM_CSA (0.405601)]
Table 1 rows    : [CSA HM (0.1317),  CSA QM (0.9480),   AH:Q (0.4056)]
```

Sensitivity across alternative rank-sum implementations leaves the transposition unchanged: `scipy.stats.mannwhitneyu(..., use_continuity=True)` yields `p = 0.4093` for `HM_CSA` and `p = 0.1334` for `A_H:Q`, and exact Mann-Whitney U yields `p = 0.4156` and `p = 0.1351`, respectively. Neither `0.1317` nor `0.4056` crosses `alpha = 0.05`.

Across the other deposited Table 1 variables, `Right Hamstring Torque` matches `ranksums` exactly (`0.0214` vs `0.0214`), `Left Hamstring Torque` (`0.0419` vs `0.0420`), `Right Quad Torque` (`0.8250` vs `0.8252`), `Left Quad Torque` (`0.5200` vs `0.5201`), `HaOS` (`0.7403` vs `0.7404`), and `TH:Q` (`0.0060` vs `0.0066`) show small non-flipping differences between `0.0001` and `0.0006`.

## Falsification Checks & Alternative Explanations

1. Participant-set mismatch and undeclared exclusions: All five Excel workbooks contain the exact same 84 HS- and 9 HS+ participant identifiers with zero overlap and identical row order. The 19 exclusions from 112 enrolled athletes sum exactly (`7 + 6 + 3 + 2 + 1 = 19`).
2. Rounding versus truncation artifact: Checking all 14 means and 14 sample SDs across `Cross_section_area.xlsx`, `Torque_features.xlsx`, and `Injury_profile_features.xlsx` confirms exact 2-decimal floor truncation in 28 of 28 cells (for example, `HaOS` HS+ SD `2.439987` printed as `2.43`). Floor truncation explains why `Age` (`23.77` at `n = 9`) appears 0.01 below `214/9 = 23.7778` without requiring a discrete arithmetic discrepancy.
3. Global oversampling leakage in Table 2 classifiers: Testing KNN (`k = 5`, 250 x 3-fold CV) on `TH:Q`, `AH:Q`, `HaOS`, `Mb`, and `Mi` rules out oversampling prior to splitting. Oversampling before splitting inflates `HaOS` AUC from `0.4924` (leak-free; published `0.49`) to `0.7991`, `TH:Q` from `0.7414` (published `0.79`) to `0.9242`, `Mb` from `0.6611` (published `0.6419`) to `0.9353`, and `Mi` from `0.6176` (published `0.6702`) to `0.8657`. Table 2 reported accuracy tracks balanced accuracy `(sensitivity + specificity) / 2` closely (for example, `Mr+iH`: `(68.13 + 68.03)/2 = 68.08`).
4. Competing-interests disclosure check: Although the automated precheck snippet captured only the final sentence of the COI statement, manual inspection of `<fn id="coi001">` confirms that Anant Madabhushi discloses sponsored research agreements with AstraZeneca and Bristol Myers-Squibb, equity and advisory roles, and licensed technologies. No undisclosed funding contradiction was found.
5. `T_H:Q` formula check: `max |T_H:Q - mean(R_H/R_Q, L_H/L_Q)| = 5.55e-17` across all 93 rows, confirming exact limb-averaged ratio computation.

## Limitations & Scope of Verdict

This finding is limited to the transposed Wilcoxon rank-sum p-values between `CSA HM` and `AH:Q` in Table 1 (`0.1317` vs `0.4056`, delta `0.2739`). It does not alter statistical significance at `alpha = 0.05`, does not indicate any row dropping or data manipulation, and does not contradict the article's predictive modeling conclusions. Age, weight, and height are not present in the deposited GitHub workbooks and were not recomputed from raw rows. The full PyRadiomics image extraction pipeline and 3D MRI masks beyond `Sample_MRI/Sub1` are not public in the repository, and the authors do not deposit a fixed random seed for the 250 x 3-fold KNN splits, so Table 2 and Table 3 radiomics model metrics were evaluated via distributional leakage bounds rather than bit-exact reproduction. Both `Hamstring_radiomics_features.xlsx` and `Quadricep_radiomics_features.xlsx` contain one constant-zero column (index 24) and one duplicate column pair (index 25 equals index 20), which are noted as hygiene observations outside the verified verdict.

## License & AI-Assistance Disclosure

Audit records, structured proof files (`proof.json`, `source_snapshot.json`, `manifest.json`), narrative report (`report.md`), and local SVG diagram (`diagrams/mechanism.svg`) are dedicated to the public domain under `CC0-1.0`. Verification and reproduction scripts (`repro.py`) are licensed under `Apache-2.0`. The deposited upstream dataset `data/Cross_section_area.xlsx` originates from the authors' public GitHub repository under `Apache-2.0`.

AI assistance disclosure: This audit was executed by `antigravity-hourly` (automated hourly audit workflow using Google Antigravity) on December 22, 2026 (Central Time, America/Chicago). All quoted XML anchors, SHA-256 digests, contingency margins, and Wilcoxon rank-sum statistics were computed deterministically by local Python execution and verified against the base-branch kernel before submission.

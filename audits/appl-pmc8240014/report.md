# Verification Audit Report: appl-pmc8240014

## Target Work & Canonical Source Anchors

This report audits "Outcomes of a multicomponent safe surgery intervention in Tanzania's Lake Zone: a prospective, longitudinal study" by Shehnaz Alidina et al. (2021), published in the International Journal for Quality in Health Care (DOI `10.1093/intqhc/mzab087`, PMCID `PMC8240014`, PMID `34057187`, OpenAlex `W3165405283`). The canonical audit source is the Europe PMC / NCBI E-utilities full-text JATS XML retrieved on `2026-12-12` (105,579 bytes, SHA-256 `76e61affc180ccfa4a697860544f2e424cbf66efbd3ebdb5b7ee48d0ccf4866f`).

Crossref metadata queried for DOI `10.1093/intqhc/mzab087` on `2026-12-12` records `update-to: []`, `updated-by: []`, and `relation: {}`, confirming zero published corrections, errata, or retractions, and OpenAlex records `is_retracted: false`. All 44 `<contrib>` records in the JATS XML carry `contrib-type="author"` with zero handling-editor entries (`editors: []`); acknowledgements credit Christina Smiraglia and Deen Garba for word-count copy-editing assistance (not editorial handling). Reference 15 cites the published study protocol (`10.1136/bmjopen-2019-031800`, `PMC6797473`), inspected for outcome and model specification cross-checks. In `priority_profile.json`, `confirmed_links` and `clean_links` are both empty; `related_work_ids` lists one un-audited catalog neighbor (`appl-pmc12229211`, `PMC12229211`, pediatric cardiac surgery pathway study sharing biostatistics co-authors), which does not represent a prior confirmed finding.

![Verified arithmetic, contingency, and Wald NHST discrepancies in appl-pmc8240014](diagrams/mechanism.svg)

## Audited Claims & Verbatim Quotes

Five numerical discrepancies span Tables 1, 3, and 4 alongside four verified clean controls across Tables 1, 2, 3, and 4. The verbatim normalized JATS table passages verified against `PMC8240014_fullText.xml` are reproduced below.

```text
Table 1 (.//table-wrap[@id='T1']):
Patient sample with SSC observation completed n = 626 n = 611 Sex (Female)—no. (%) 541 (86) 526 (86) 0.93 Age—no. (%) Less than 18 years 46 (7.4) 34 (5.6) 0.93 Between 18 and 34 years 385 (61.5) 387 (63.3) Greater than 34 years 195 (31.2) 190 (31.1)

Table 3 (.//table-wrap[@id='T3']):
Total maternal sepsis, postoperative sepsis and SSI cases n = 157 n = 53 Patient files found—No. (%) 107 (68) 44 (81) 0.07 Perioperative documentation a b 86.8% 88.4%

Table 4 (.//table-wrap[@id='T4']):
Postoperative sepsis d 25/413 (5.8%) 29/423 (6.9%) 6/401 (1.5%) 12/423 (2.8%) -0.07% (-0.4%, 0.2%) 0.96 SSI e 113/1539 (7.3%) 129/1540 (8.4%) 73/1626 (4.5%) 76/1542 (5%) 0.04% (-1.5%, 1.6%) 0.61
```

In the Methods section, statistical modeling is specified verbatim:

```text
Multivariable difference-in-differences regression models were implemented for determining intervention effects on patient outcomes using Generalized Estimating Equations (GEEs) with a normal link function and exchangeable correlation structure while adjusting for potential confounders and baseline covariates [ 23 ].
```

## Deterministic Forensic Verification

Five deterministic checks in `proof.json` confirm objective mathematical or NHST inconsistencies (`overall_verdict: FINDING_CONFIRMED`, verdict codes `CONTINGENCY_MARGIN_IMPOSSIBILITY` and `MINOR_NHST_DRIFT`):

1. Table 3 Patient files found (`chk-t3-files-found-margin`): Out of `n = 157` pre-intervention and `n = 53` post-intervention infection cases, Table 3 prints `107 (68)` and `44 (81)` with `P = 0.07`. Exact division gives `44 / 53 = 83.02%` (83%), not `81%`. Evaluating the 2 x 2 contingency matrix `[[107, 44], [50, 9]]` yields uncorrected Pearson chi-square `4.3347` (`P = 0.03734`), Yates-corrected chi-square `P = 0.05675`, and two-sided Fisher exact `P = 0.05095`, none matching `0.07` (and uncorrected chi-square falls below `alpha = 0.05`).

2. Table 4 Postoperative sepsis pre-intervention percentage (`chk-t4-postop-sepsis-pct`): Table 4 prints `25/413 (5.8%)` in the pre-intervention group while printing `29/423 (6.9%)`, `6/401 (1.5%)`, and `12/423 (2.8%)` in the remaining cells. Exact division `25 / 413` equals `6.0533%` (rounding to `6.1%`), inconsistent with `5.8%` while denominator `413` matches Table 1 (`4,343 - 3,930 = 413`, non-obstetric procedures `180 + 1 + 232 = 413`).

3. Table 4 Surgical site infection GEE DiD p-value (`chk-t4-ssi-nhst-drift`): For `SSI`, Table 4 prints adjusted difference `0.04%`, `95% CI (-1.5%, 1.6%)`, and `P = 0.61`. The symmetric Wald interval implies `SE = 0.79083` (`|z| = 0.05058`), giving exact two-sided `P = 0.95966` against printed `P = 0.61` (absolute delta `0.34966`).

4. Table 4 Postoperative sepsis GEE DiD p-value (`chk-t4-postop-nhst-drift`): For `Postoperative sepsis`, Table 4 prints `-0.07%`, `95% CI (-0.4%, 0.2%)`, and `P = 0.96`. The symmetric Wald interval implies `SE = 0.15306` (`|z| = 0.45732`), giving exact two-sided `P = 0.64744` against printed `P = 0.96` (absolute delta `0.31256`).

5. Table 1 SSC sample Age p-value (`chk-t1-ssc-age-p`): Under `Patient sample with SSC observation completed` (`n = 626`, `n = 611`), the 3 x 2 Age contingency table `[[46, 34], [385, 387], [195, 190]]` prints `P = 0.93`. Unadjusted Pearson chi-square is `1.6885` (`df = 2`, `P = 0.42989`; Monte Carlo `P = 0.4293`; two-sided Fisher exact `P = 0.4393`). Notice that the immediately preceding row (`Sex (Female)`, `541/626` vs `526/611`) has Yates-corrected `P = 0.93015` (0.93).

Four verified clean control checks (`REPRODUCED_CLEAN`) confirm arithmetic consistency elsewhere in the same tables: Table 1 Maternal characteristics Age (`[[201, 259], [3311, 3843], [418, 513]]`, `P = 0.4345` vs `0.43`), Table 2 Overall SSC adherence point-CI symmetry and Wald p-value (`29.1%`, `95% CI 9.4% to 48.8%`, `P = 0.00379` vs `0.004`), Table 3 SSI documentation Wald p-value (`22.3%`, `95% CI 4.7% to 39.8%`, `P = 0.01276` vs `0.01`), and all four Table 4 Maternal sepsis cell percentages (`2.0%`, `1.5%`, `0.3%`, `1.1%`).

## Counterfactual Mechanism & Sensitivity Analysis

Exhaustive integer-fraction enumeration across `n_post` from 10 to 53 shows why Table 3 diverges: substituting counterfactual `n_post = 43` files found (10 missing) yields `43 / 53 = 81.13%` (`81%`), gives Pearson uncorrected chi-square `P = 0.0705` (`0.07`), matches the sole integer fraction on `[10, 53]` reproducing post-intervention Perioperative documentation (`38 / 43 = 88.37%`, impossible at `n = 44`), and matches Clinical progress documentation (`22 / 43 = 51.16%`, also impossible at `n = 44`). In Table 4 `Postoperative sepsis`, `24 / 413 = 5.81%` or transposed denominator `25 / 431 = 5.80%` yields `5.8%`, whereas `25 / 413` yields `6.05%`.

Sensitivity testing across all 1-decimal rounding boxes and cluster degrees of freedom (`df = 17, 18, 19`, and normal `z`) rules out rounding and finite-sample jackknife t-distributions as explanations for the Table 4 regression p-values. Feasible two-sided `P` spans `[0.5352, 0.7159]` for `Postoperative sepsis` and `[0.9503, 0.9658]` for `SSI`. Because exact Wald `P = 0.9597` (`0.96`) matches the `SSI` row and `0.61` sits inside/adjacent to the `Postoperative sepsis` feasible interval (for example `est = -0.073`, `SE = 0.143`, CI `[-0.353, 0.207]` rounding to `(-0.4%, 0.2%)` with `|z| = 0.51 -> P = 0.610`), the printed values `0.96` and `0.61` appear inverted between those two consecutive Table 4 rows. Neither anomaly alters significance thresholds (`alpha = 0.05`).

## Falsification Checks & Alternative Explanations

We tested five alternative hypotheses: (1) Table 3 missingness footnotes: footnote `a ("Among files found")` applies only to the four documentation-completeness sub-rows (`88.4%`, `85.0%`, `67.5%`, `51.2%`), not to `Patient files found` out of all `53` identified cases; (2) Table 4 alternative link functions: crude unadjusted logistic DiD p-values on the printed counts (`Postoperative sepsis OR = 0.59, P = 0.368`; `SSI OR = 1.05, P = 0.834`) do not reproduce `0.96` and `0.61`, and Methods explicitly specifies normal-link GEEs (`Beta` plus symmetric 95% CIs on the percentage-point scale, confirmed across Tables 2 and 3); (3) finite-sample GEE jackknife `df`: bounds tested down to `df = 17` fail to cover either `0.96` (`<= 0.716`) or `0.61` (`>= 0.950`); (4) Table 1 continuous or clustered age test: Table 1 prints no continuous age means/SDs, all 11 other categorical rows across Table 1 match unadjusted R `chisq.test` or `fisher.test` (including both other three-bin Age panels at `P = 0.9537` and `P = 0.4345`), and `0.93` duplicates the row immediately above (`Sex (Female)` Yates `P = 0.9301`); and (5) protocol deviations: the shift from binomial mixed-effects GLM (`PMC6797473`) to normal-link GEE is openly disclosed in Methods, so no protocol divergence defect is claimed. No published erratum or correction exists in Crossref or PMC.

## Limitations & Scope of Verdict

No patient-level dataset or analysis script is publicly archived (`data_deposit_urls: []`, and `mzab087_supp.zip` is restricted behind publisher/PMC HTTP access controls), so individual-level GEE covariates and jackknife cluster residuals cannot be re-executed. Competing-interest declarations are absent from the PMC JATS XML and cannot be evaluated solely from XML. None of the five detected discrepancies alters a primary `P < 0.05` study claim (`SSI` and `Postoperative sepsis` remain non-significant under both printed and recomputed p-values, and Table 1 `Age` stays non-significant), though Table 3's uncorrected chi-square (`P = 0.0373`) shifts across `alpha = 0.05` relative to printed `P = 0.07` (`43/53 = 81%`, `P = 0.0705`). This audit documents strictly observable arithmetic and statistical inconsistencies without inferring author intent.

## License & AI-Assistance Disclosure

The audit record (`proof.json`, `source_snapshot.json`, `report.md`, `manifest.json`), RFC 3161 timestamp metadata, and `diagrams/mechanism.svg` are dedicated to the public domain under `CC0-1.0`. All supporting verification and rendering scripts in this repository are licensed under `Apache-2.0`. This audit was produced with AI assistance (`antigravity-hourly`) and verified deterministically against the canonical JATS XML via `tools/verify_audit.py` on `2026-12-12` (America/Chicago).

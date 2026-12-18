# Forensic Audit Report: Metabolic syndrome and incident subclinical hypothyroidism (PMC5533753)

## Target Work & Canonical Source Anchors

This audit examines Chang et al. (2017), "Metabolic syndrome is associated with an increased incidence of subclinical hypothyroidism - A Cohort Study," published in Scientific Reports on July 28, 2017 (volume 7, article 6754; DOI [10.1038/s41598-017-07004-2](https://doi.org/10.1038/s41598-017-07004-2), PubMed Central [PMC5533753](https://pmc.ncbi.nlm.nih.gov/articles/PMC5533753/), OpenAlex [W2738322524](https://openalex.org/W2738322524)). Contributor metadata in the JATS XML contains six author entries (`contrib-type="author"`) and zero handling editors, and the timeline runs cleanly from submission on March 16, 2017 through acceptance on June 20, 2017 to publication on July 28, 2017 (96 days elapsed). The authors declare no competing interests.

Canonical open-access sources pinned by SHA-256 in source_snapshot.json comprise the NCBI E-utilities JATS full-text XML (`pmc_pmc5533753`), the PMC Open Access S3 supplementary Word file `41598_2017_7004_MOESM1_ESM.doc` (`supp_moesm1_doc`), and the immutable OpenAlex snapshot (`openalex_W2738322524`). Auxiliary verification also inspected the PMC typeset PDF (`PMC5533753.1.pdf`, 8 pages) and Figure 1 JPEG (`41598_2017_7004_Fig1_HTML.jpg`).

## Audited Claims & Verbatim Quotes

Primary longitudinal results and baseline cross-sectional exclusions are quoted verbatim from the abstract and Results section of `pmc_pmc5533753`:

> In a prospective study, an unselected cohort of 66,822 participants with and without metabolic syndrome were followed.

> After controlling for risk factors, patients with metabolic syndrome were at a 21% excess risk of developing subclinical hypothyroidism (adjusted HR 1.21; 95% CI 1.03–1.42).

> At the baseline, a total of 11,437 (16.6%) participants had met the criteria for metabolic syndrome and 1,151 (2%) had hypothyroidism, including 92 overt and 1,059 subclinical hypothyroidism.

> During an average follow-up of 4.2 years, a total of 1,247 new cases of hypothyroidism were identified, including 51 overt and 1,196 subclinical cases.

The Table 1 baseline hypothyroidism row (`pmc_pmc5533753`), Table 1 missing-data footnotes, and Supplementary Table 3 male high-waist hazard ratio (`supp_moesm1_doc`) read verbatim:

> No (N = 57,306) Yes (N = 11,437) OR (95% CI) n (%) n (%) Age ≥ 40 a 68,743 23,149 40.4 8,721 76.3 4.74 (4.52–4.96) Male a 68,743 26,393 46.1 6,286 55.0 1.43 (1.37–1.49) Lower educational level a 68,743 12,661 22.1 5,397 47.2 3.15 (3.02–3.28) Hypothyroidism a 68,743 886 1.6 265 2.3 1.51 (1.32–1.74) Overt hypothyroidism 67 0.1 25 0.2 1.89 (1.19–2.99) Subclinical hypothyroidism 819 1.4 240 2.1 1.48 (1.28–1.71)

> a Items could be evaluted in all the 68,743 subjects. b Due to missing data in some variables, the participant numbers that could be evaluated were 65,766 for physical inactivity, 62,688 for cigarette smoking, and 63,476 for alcohol consumption.

> 1.28 (1.99-1.64)

## Deterministic Forensic Verification

Two deterministic kernel checks confirmed objective arithmetic errors in secondary table entries, while four clean kernel checks verified the primary cohort estimates, follow-up totals, and text integrity:

- `chk_table1_hypothyroidism_pct` (`contingency`, `CONTINGENCY_MARGIN_IMPOSSIBILITY`): In Table 1 (`No Metabolic syndrome`, `N = 57,306`), total baseline hypothyroidism cases equal `67 + 819 = 886`. Dividing `886 / 57,306` yields `1.546086%`, which rounds strictly to `1.5%` under both half-up and half-even rounding, contradicting the printed `1.6%`. The two sub-rows (`67 / 57,306 = 0.1169% -> 0.1%` and `819 / 57,306 = 1.4292% -> 1.4%`) also sum to `1.5%`.
- `chk_supp_table3_waist_ci` (`table_ratio_and_subgroup`, `RATIO_CI_OR_SUBGROUP_ARITHMETIC_IMPOSSIBILITY`): In `41598_2017_7004_MOESM1_ESM.doc` Supplementary Table 3 (`Men, n = 31,936`, `High waist circumference`), the multivariable-adjusted HR reads `1.28 (1.99-1.64)`, presenting an inverted confidence interval (`1.99 > 1.64`) with point estimate `1.28` outside `[1.99, 1.64]`.
- `chk_headline_hr_log_ci` (`table_ratio_and_subgroup`, `REPRODUCED_CLEAN`): The primary longitudinal adjusted hazard ratio `1.21 (95% CI 1.03 to 1.42)` in Abstract and Table 2 matches its exact log-scale geometric midpoint `sqrt(1.03 * 1.42) = 1.2094`.
- `chk_table2_incidence_conservation` (`contingency`, `REPRODUCED_CLEAN`): Longitudinal incident cases in Table 2 (`43` overt + `946` subclinical = `989` without metabolic syndrome; `8` overt + `250` subclinical = `258` with metabolic syndrome) conserve both row sums and column sums (`51` overt + `1,196` subclinical = `1,247`).
- `chk_table3_component_conservation` (`contingency`, `REPRODUCED_CLEAN`): All five metabolic syndrome component partitions in Table 3 sum exactly to `N = 66,822`.
- `chk_llm_prompt_residue` (`llm_and_reference_forensics`, `REPRODUCED_CLEAN`): Full-text screening detected zero AI prompt or refusal phrases.

Additional checks confirmed log-CI symmetry across all 11 crude odds ratios in Table 1 and all 19 hazard ratios in Tables 2 and 4, exact person-year totals (`233,363.0 + 44,057.6 = 277,420.6`) across Table 2 and all five Table 3 splits, `39/39` resolved DOIs via `doi.org/api/handles`, and zero retractions across `39/39` PubMed IDs and OpenAlex `W2738322524`.

![PMC5533753 Cohort Conservation and Verified Findings Diagram](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

Removing the two confirmed defects leaves the paper's headline finding unaltered (`does_not_affect_headline`). Under counterfactual replacement in Table 1 (`886 / 57,306 = 1.5461% -> 1.5%`), neither baseline counts (`886` vs. `265`, OR `1.51`, 95% CI `1.32 to 1.74`) nor longitudinal exclusions (`1,151`) change. In Supplementary Table 3, replacing the digit error `1.99` with `0.99` yields `1.28 (0.99-1.64)` with geometric midpoint `sqrt(0.99 * 1.64) = 1.2742`, matching the crude-to-adjusted attenuation structure seen in the adjacent `Age < 40` stratum (`1.27, 0.99-1.64`) and preserving non-significance for waist circumference in men (`1.99` appears to represent a leading-digit `0` to `1` transcription slip).

Two additional structural details warrant counterfactual documentation without over-claiming defects: first, Figure 1 removes `10,633` participants with only one visit while text and Supplementary Table 1 analyze `9,970` one-visit participants; Supplementary Table 1 footnote `a` accounts for the `663` difference identically (`6 + 94 + 14 + 6 + 4 + 85 + 454 = 663`; `9,970 + 663 = 10,633`). Second, Table 4 prints `57,578` on the `Independent effect` header row while leaving the five component rows blank; `57,578` equals Table 3's non-hypertensive count, whereas the footnote `b` reference group (`normal value for all 5 components`) cannot exceed `40,978` (`Low HDL-cholesterol No = 40,978`), indicating a header-cell alignment mismatch in the published Table 4 layout.

## Falsification Checks & Alternative Explanations

Before confirming the two anomalies, we tested non-error explanations:

1. Denominator missingness for Table 1 hypothyroidism (`1.6%`): Footnote `a` explicitly attaches to `Hypothyroidism` and confirms evaluation in all `68,743` participants (`57,306 + 11,437`). Missing data applies solely to physical inactivity (`65,766`), smoking (`62,688`), and alcohol (`63,476`) under footnote `b`. Reaching `1.55%` (`1.6%`) from `886` cases would require excluding at least `145` control participants, which is incompatible with sub-row percentages (`67 / 57,306 = 0.1%`, `819 / 57,306 = 1.4%`) and Supplementary Table 1 (`1,151 / 68,743 = 1.674% -> 1.7%`).
2. Asymmetric CI scale for Supplementary Table 3 (`1.28, 1.99-1.64`): Even non-symmetric confidence intervals satisfy `ci_low <= estimate <= ci_high`, whereas `1.99 > 1.64 > 1.28` violates interval ordering itself.

## Limitations & Scope of Verdict

This `FINDING_CONFIRMED` verdict is scoped to deterministic table conservation and CI bounds across the published JATS XML (`PMC5533753`) and legacy Word supplement (`41598_2017_7004_MOESM1_ESM.doc`). Individual-level screening records from the MJ Health Management Institute require institutional approval and were unavailable for multivariable Cox model re-execution or exact Table 1 missing-data regression verification (`Physical inactivity`, `Smoking`, `Alcohol`).

## License & AI-Assistance Disclosure

This audit bundle is dedicated under `CC0-1.0` (`proof.json`, `source_snapshot.json`, `report.md`, and `diagrams/mechanism.svg`), while repository verification tools remain under `Apache-2.0`. Automated data extraction, statistical verification, diagram authoring, and manuscript drafting were performed by model `antigravity-hourly`, with every finding verified by base-branch scripts.

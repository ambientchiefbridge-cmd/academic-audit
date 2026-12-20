# Forensic audit report: psyc-pmc8939766 (PMC8939766)

## Target Work & Canonical Source Anchors

This audit examines Evans et al. (2022), "Neutralizing antibody responses elicited by SARS-CoV-2 mRNA vaccination wane over time and are boosted by breakthrough infection," published in Science Translational Medicine on February 15, 2022 (DOI 10.1126/scitranslmed.abn8057, PMCID PMC8939766, PMID 35166573, OpenAlex W4213257347). All eight authors list affiliations at The Ohio State University (ROR 00rs6vg23). The article carries a Creative Commons Attribution 4.0 International (CC BY 4.0) license.

Canonical XML metadata record receipt on December 21, 2021 and acceptance on February 3, 2022 (44-day turnaround). Every `<contrib>` entry in the JATS XML carries `contrib-type="author"`, so no handling editor appears in the canonical XML (`editors: []`). PubMed, Europe PMC, OpenAlex, and Crossref list zero retractions, errata, or published corrections as of December 20, 2026 (2026-12-20T14:28:00-06:00 CST).

All forensic checks anchor to three SHA-256-pinned public sources:

- JATS full-text XML (`PMC8939766_fullText.xml`), retrieved from NCBI E-utilities, SHA-256 `55bba6d2b435c0e1fbe6fbd0fb195372f6f77ae0dd453e4057ba8d2fee45519d`.
- Immutable OpenAlex snapshot (`10.1126/scitranslmed.abn8057`), SHA-256 `7ae044a2546e521ea5e1294015576c622e212e401897f258a86e328fcf850a8d`.
- CC BY 4.0 Data file S1 (`scitranslmed.abn8057_data_file_s1.xlsx`, SHA-256 `455f8f37825fd6ff916d30f3a7f4836ac734faf3f46cb24add707b70c592dfc9`), extracted from the Europe PMC supplementary archive (SHA-256 `5c72a0984072c1866a2c0f23ab8eb9713bc794e37b84c466c28fdd53cf1a7007`), with sheet `NT50 and Patient Info` exported verbatim to `sources/data_file_s1_nt50.csv` (16,687 bytes, SHA-256 `8bc54452850c2e548157362b9e1f64f311ba36fb600d85e6179d80b3b315a526`).

In the priority-ranking profile (`priority_profile.json`), the target shares US federal NIH grant-institute funders with previously audited works: `NIAID NIH HHS` (`appl-pmc5358512`, `NUCLEOTIDE_REAGENT_MISMATCH`), `NCI NIH HHS` (`appl-pmc7850547`, `appl-pmc9140236`, `clin-pmc13157340`, `clin-pmc6656521`, contingency and ratio arithmetic findings), and `NHLBI NIH HHS` (`prec-pmc10954546`, `UNDECLARED_SUBSET_DEPENDENCE`; `prec-pmc8387338`, cell-line and plot-geometry findings). Four clean audits share the same NIH institute tags (`appl-pmc13766613`, `nutr-pmc13138925`, `prec-pmc6690743`, `prec-pmc6776443`). Because these are broad federal funding agencies and zero authors, teams, or handling editors overlap, these links supply catalog context only.

## Audited Claims & Verbatim Quotes

1. Results, Omicron post-second-dose below-detection rate (`/pmc-articleset/article/body/sec[2]/sec[1]/p[3]`): "Once again, 25.0% (12 of 48) of samples remained below the detection limit for Omicron for the post-second dose, and the overall increase in NT 50 was not significant compared to the first dose (p > 0.05, Fig. 1G )."

2. Figure 3A caption (`/pmc-articleset/article/body/sec[2]/sec[3]/fig/caption`): "HCWs were divided by types of mRNA vaccine received, either Moderna mRNA-1273 (n = 22) or Pfizer/BioNTech BNT162b2 (n = 26), and NT 50 values were combined for all variants at all time points."

3. Results, post-second-dose fold differences vs. D614G and 6-month declines (`/pmc-articleset/article/body/sec[2]/sec[1]/p[3]`): "Overall, we found that, following two vaccine doses, the Alpha, Beta, Delta, and Omicron VOCs exhibited a 1.3- (p < 0.01), 3.2- (p < 0.001), 2.2- (p < 0.001), and 28.6-fold (p < 0.001) lower NT 50 values compared to D614G, respectively (Fig. 1C to G)." And: "Critically, six months post-vaccination, there was a 3.5 to 10.7-fold reduction in nAb titers against the Alpha, Beta, and Delta variants, with 37.5% (18 of 48) to 56.3% (27 of 48) of HCWs exhibiting NT 50 values below the limit of detection (Fig. 1C to F)."

4. Results, linear-decay goodness of fit (`/pmc-articleset/article/body/sec[2]/sec[1]/p[4]`): "This corresponded to an approximately 10-fold decline in NT 50 for D614G, Alpha, and Delta (R 2 = 0.0452 to 0.594, p < 0.0001) every 22 weeks compared with Beta (R 2 = 0.286, p < 0.001) every 37 weeks ( Fig. 1H to K )."

5. Results, D614G first-dose summary (`/pmc-articleset/article/body/sec[2]/sec[1]/p[3]`): "including against D614G (mean = 1140, 95% CI = 317-1963, range = 100-15954)".

## Deterministic Forensic Verification

Running `repro.py` offline against `sources/data_file_s1_nt50.csv` (48 participants, 5 variants, 4 time points = 960 NT50 values) produces two kernel-verified `UNDECLARED_SUBSET_DEPENDENCE` checks and six clean control checks. The diagram at `diagrams/mechanism.svg` visualizes the three primary numerical divergences.

First, for Omicron (`B.1.1.529`) post-second-dose NT50 values (`chk_omicron_post2nd_lod_inversion`), the paper defines values below 100 as below the limit of detection. In `Data file S1`, 36 of 48 samples (75.0%) fall strictly below 100, and 12 of 48 samples (25.0%) are at or above 100 (highest below-LOD value: 94.79; lowest above-LOD value: 104.59). Visual inspection of Figure 1G matches `Data file S1`: 12 plotted points sit above the dashed NT50 = 100 line and 36 sit below it. The Results sentence reports the exact complement (12 of 48, 25.0%) as below the detection limit, a 50.0 percentage-point inversion.

Second, for Figure 3A (`chk_fig3a_pre_exclusion_subset`), combining all 5 variants across all 4 time points as stated in the caption yields Moderna mean 827.89 (n = 440) and Pfizer mean 379.28 (n = 520). Omitting the Pre time point and combining only the 3 post-vaccination time points yields Moderna mean 1093.97 (n = 330) and Pfizer mean 496.43 (n = 390), matching Figure 3A's printed numerals 1094 and 496 to the nearest integer.

Third, control checks reproduce cleanly from the same CSV: D614G post-first-dose mean equals 1140.12 (published 1140; `chk_d614g_post1st_mean_repro`); D614G post-second-dose mean equals 2888.23 (printed 2888; `chk_d614g_post2nd_mean_repro`); Delta post-second-dose mean equals 1293.22 (printed 1293; `chk_delta_post2nd_mean_repro`); Figure 2B post-second-dose means equal 1188.58 (anti-N-negative, n = 200, printed 1189; `chk_fig2b_post2nd_antin_neg_repro`) and 3039.77 (anti-N-positive, n = 40, printed 3040; `chk_fig2b_post2nd_antin_pos_repro`); and 6-month anti-N-stratified below-LOD percentages match exactly (`15/36 = 41.7%`, `24/36 = 66.7%`, `1/12 = 8.3%`, `3/12 = 25.0%`; `chk_6mo_delta_antin_contingency`).

## Counterfactual Mechanism & Sensitivity Analysis

Beyond the two sandbox-gated checks, four cross-checks expose secondary numeric inconsistencies visible in `Data file S1` and the published figures:

- Beta post-second-dose mean: `Data file S1` sums to 47,812.64 across n = 48 participants, giving mean 996.10. Figure 2B's printed post-second-dose means (3040 and 1189) imply an overall 240-observation mean of 1497.11, which equals the average of the five variant means only when Beta equals 996.10 (substituting 916 lowers the overall mean to 1481.09). Figure 1E instead prints 916, which accounts for both downstream Results ratios: `2888.23 / 916 = 3.15` (reported as 3.2-fold; raw `Data file S1` gives 2.90-fold) and `916 / 264.48 = 3.46` (reported as 3.5-fold; raw `Data file S1` gives 3.77-fold).
- Decay R2 decimal typo: Figure 1I prints `R2 = 0.452` for Alpha (raw `Data file S1` using median days 26 and 194 yields 0.4436), whereas Results prints `R2 = 0.0452 to 0.594`.
- Repeated-measures pooling sensitivity: Figure 3A and Figure 3C pool 15 observations per participant (5 variants x 3 post-vaccination time points) into unpaired Welch t-tests. For Moderna vs. Pfizer (n = 330 vs. n = 390 pooled), Welch t = 4.56 (df = 439.47, p = 6.68e-06). Aggregating to one mean per participant (n = 22 vs. n = 26) reduces t to 2.17 (df = 26.65) and raises p to 0.0395.
- First-dose D614G confidence interval and range: `Data file S1` matches 95% CI 317 to 1963 under an asymptotic normal multiplier (`z = 1.96`, 317.45 to 1962.79); the t-interval at df = 47 is 295.73 to 1984.51. Seven raw values fall below 100 (minimum 5.77), floored to 100 in the reported range.

## Falsification Checks & Alternative Explanations

All 48 participant rows were checked for missingness, duplicate rows, and values equal to exactly 100; none exist. For Omicron post-second-dose NT50, the highest value below 100 is 94.79 and the lowest above 100 is 104.59, ruling out a strict vs. non-strict inequality discrepancy (`< 100` vs. `<= 100`). For Figure 3A, the printed means match the 3-post-vaccination-time-point convention already stated in Figure 3C's caption, so "all time points" in Figure 3A's caption plausibly represents shorthand for "all post-vaccination time points"; the Moderna-to-Pfizer ratio remains nearly identical (2.18 vs. 2.20). Exact per-participant sample collection days and participant sex are absent from `Data file S1`, so regression slopes were approximated using the reported median collection days (26 and 194), and Figure 3C could not be re-executed at the participant level.

## Limitations & Scope of Verdict

This audit evaluates arithmetic and reporting consistency between the canonical PMC8939766 XML, published figures, and deposited `Data file S1`. It does not re-analyze raw luminescence curves used to fit NT50 values, does not verify anti-N ELISA OD450 plates, and does not access exact sampling dates or sex annotations absent from `Data file S1`. The core scientific conclusion that neutralizing titers decline from one to six months and are lowest against Omicron is unaffected; in fact, the actual Omicron post-second-dose below-LOD proportion (75.0%) is larger than the 25.0% stated in Results.

## License & AI-Assistance Disclosure

Audit documentation, structured proof JSON, and SVG diagrams in this bundle are dedicated to the public domain under CC0-1.0. Reproduction and verification scripts (`repro.py`) are licensed under Apache-2.0. The underlying target article and exported `Data file S1` CSV remain under their original CC-BY-4.0 license.

This audit was produced with automated AI assistance under contributor model identifier `antigravity-hourly`, verified deterministically through local and CI kernel checks.

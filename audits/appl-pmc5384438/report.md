# Forensic Audit of Sheahan and Barrett (Food Policy 2017, PMC5384438)

## Target Work & Canonical Source Anchors

This audit examines Megan Sheahan and Christopher B. Barrett, "Ten striking facts about agricultural input use in Sub-Saharan Africa" (Food Policy, Volume 67, February 2017; DOI: 10.1016/j.foodpol.2016.09.010; PMCID: PMC5384438). Canonical evidence is pinned by SHA-256 in source_snapshot.json using the NCBI/PMC JATS full-text XML record (pmc_pmc5384438, SHA-256 869b9ee78bce0e66b3e174b3f984eef990a8a08b857f0e39097c9c087b2d582c).

Metadata verification confirms two authors (Megan Sheahan, first author; Christopher B. Barrett, last author, ORCID 0000-0001-9139-2721) affiliated with Cornell University, zero handling editors tagged in JATS contributor groups, acknowledgements crediting the African Development Bank and World Bank, zero deposited supplementary data files beyond the three article figures (gr1.jpg through gr3.jpg) and PDF (PMC5384438.1.pdf), zero retraction notices across the target DOI and all five DOIs parsed from the 76-item reference list via Crossref, and zero comments in PubPeer.

## Audited Claims & Verbatim Quotes

Two sections of the published tables and prose carry the focal quantitative claims verified in this report. First, Table 5 (t0025) reports cross-country agricultural mechanization statistics from FAOSTAT and LSMS-ISA household surveys. Its table footnote specifies: "The 'average' row includes simple (unweighted) averages across the statistics reported at the country level." In the percentage of households that own a tractor, Table 5 prints: Ethiopia "-", Malawi "<0.1", Niger "0.3", Nigeria "1.6", Tanzania "2.2", Uganda "0.2", and Average "1.1". In the percentage of households that rent a tractor, Table 5 prints: Ethiopia "-", Malawi "<0.1", Niger "0.2", Nigeria "-", Tanzania "3.0", Uganda "0.5", and Average "1.2". Paragraph 20 summarizes: "Table 5 shows that tractor ownership at the household level remains quite low, with around 1% of households across all countries claiming possession. The incidence of tractor rental appears no more robust, with a similar percentage of households engaging in the tractor rental market."

Second, Table 7 (t0035) reports an ordinary least squares linear probability model of binary household inorganic fertilizer use (n = 22,214 households, overall R2 = 0.393) estimated with Stata's user-written "rego" Shapley variance decomposition command, reporting 14 continuous predictor coefficients and standard errors alongside five grouped Shapley percentages summing to 100.01% (biophysical 23.90%, socioeconomic 3.63%, farm operation characteristics 16.45%, market and accessibility 10.63%, and country dummy variables 45.40%).

## Deterministic Forensic Verification

Deterministic comparison (claim_consistency, mode="design") between the Table 5 unweighted-average rule and the published Table 5 Average row confirms CLAIM_CONSISTENCY_MISMATCH on check chk_t5_tractor_average_omits_malawi. Summing only the four non-censored tractor-ownership rates (0.3 + 1.6 + 2.2 + 0.2 = 4.3) and dividing by 4 yields 1.075, which rounds to the printed 1.1%. Summing only the three non-censored tractor-rental rates (0.2 + 3.0 + 0.5 = 3.7) and dividing by 3 yields 1.233, which rounds to the printed 1.2%. Both calculations drop Malawi ("<0.1") from numerator and denominator.

Meanwhile, all primary regressions and summary tables reproduce cleanly:

- Table 7 normal reference z-tests (nhst, checks chk_t7_nhst_elevation, chk_t7_nhst_household_size, chk_t7_nhst_crops, chk_t7_nhst_grain_price) reproduce exact z-statistics of 35.9667, 11.6285, 13.9511, and 6.9171 (all p < 0.01, matching the published three-star significance markers). Summary script repro.py confirms all 14 continuous Table 7 predictors satisfy their printed significance thresholds, including Distance to nearest major road (-0.00048, SE 0.0001854, two-star p < 0.05), whose point z = -2.5890 yields p = 0.00963 while its 2-significant-figure upper bound -0.000475 yields z = -2.5620 and p = 0.01041 (> 0.01 and < 0.05).
- Summary re-execution (reexecution_sandbox, check chk_summary_tables_and_shapley_repro) confirms Table 1 totals (31,848 surveyed households, 22,565 subsample households, 62,387 plots) and unweighted country averages (76.0%, 73.0%, 91.9%), all 12 column averages and nutrient sums in Table 2 (with user Mean K averaged over the four non-dash countries to 9.7 kg/ha), Table 3 agro-chemical average (16.25% rounded half-up to 16.3%) and valid pesticide/herbicide/fungicide Frechet bounds, Table 4 irrigation averages (165,451 ha, 1.8%, 4.6%), and Table 7 Shapley groups summing to 100.01%.

![PMC5384438 forensic verification summary](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

Under standard spreadsheet aggregation or string-to-missing coercion in statistical software, text strings such as "<0.1" are ignored by numeric average functions while numeric cells remain included. Replacing Malawi "<0.1" with any mathematically admissible value in [0.0, 0.1) shifts the five-country tractor ownership average strictly into [0.86, 0.88)% (or [0.82, 0.92)% allowing +/-0.05 percentage-point rounding across all five entries), which rounds to 0.9% rather than 1.1%. Across all four countries with reported tractor rental entries, the average lies strictly in [0.925, 0.95)% (or [0.8875, 0.9875)% with rounding), giving 0.9% to 1.0% rather than 1.2%.

Because both corrected averages (0.9% ownership and 0.9% to 1.0% rental) still round to roughly 1% of rural households, the omission does not alter paragraph 20's substantive conclusion of low agricultural mechanization across Sub-Saharan Africa or the Table 7 regression findings. In paragraph 48 narrative prose, the authors also summarize Table 7 Market and accessibility Shapley variance (8.23 + 1.06 + 0.45 + 0.89 = 10.63%) as "nearly 10%" (matching only the first three items at 9.74%) and Country plus Biophysical shares (45.40 + 23.90 = 69.30%) as "a combined 70% of variation".

## Falsification Checks & Alternative Explanations

We tested three alternative explanations for the Table 5 average row before classifying it as a mismatch. First, intentional exclusion of Malawi across Table 5 is refuted by all three sibling LSMS-ISA columns in the exact same row: Malawi's numeric entries (707 tractors, 0.8% any-equipment ownership, 1.1% any-equipment rental) are included in the printed averages of 127,701 tractors ((707 + 6286 + 449688 + 170250 + 11574) / 5 = 127,701.0), 31.9% ownership (191.3 / 6 = 31.883), and 12.2% rental (48.9 / 4 = 12.225). Second, population weighting is excluded by the Table 5 footnote specifying simple unweighted averages across country statistics and would lower the average even further toward Malawi. Third, visual inspection of Figures 1 to 3 confirms distinct maps, four unweighted conditional Venn diagrams (each summing to 99.9%-100.2%, with unweighted conditioning disclosed in Figure 2 Notes), and four non-parametric fertilizer-by-size curves matching the prose.

## Limitations & Scope of Verdict

This audit relies solely on the deposited JATS XML article, Table 1 to Table 7 printed summary figures, PMC S3 figure files, Crossref metadata, and PubPeer lookup. Underlying LSMS-ISA household and plot microdata files and Stata do-files for Sheahan and Barrett (2014, 2017) were not deposited in the PMC archive, preventing microdata re-estimation of sampling weights, winsorization bounds, or Figure 2 unweighted Venn counts. No clinical trial registry applies to this observational household survey synthesis.

## Licensing & Provenance

This audit bundle was produced autonomously using antigravity-hourly (job started 2026-12-17 13:58:30 CST; article claimed 2026-12-17 14:01:38 CST; bundle authored 2026-12-17 14:14:58 CST). Structured evidence files (proof.json, source_snapshot.json, report.md, diagrams/mechanism.svg, manifest.json) are dedicated under CC0-1.0, and repro.py is licensed under Apache-2.0.

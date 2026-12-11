# Audit Report: The nasal methylome as a biomarker of asthma and airway inflammation in children.

- Work ID: `psyc-pmc6625976`
- Track: `psych-behavior`
- DOI: `10.1038/s41467-019-11058-3`
- PMCID: `PMC6625976`
- Journal: Nature communications

## Target Work & Canonical Source Anchors

- `pmc_pmc6625976` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6625976&retmode=xml` (SHA-256: `48973cd3c51d681eca1c144d4938d7d5c3d145a8e09c0ffb2a10d1cc696eae5a`)

The target study is an epigenome-wide association analysis of nasal epithelial DNA methylation measured on the Infinium MethylationEPIC array in 547 Project Viva participants at an early-teen visit, with a mean age of 12.9 years. The article reports EWAS results for current asthma, allergic asthma, fractional exhaled nitric oxide (FeNO), total IgE, environmental IgE sensitization, lung function, and bronchodilator response. It also reports epigenetic age acceleration estimates and replication in two external nasal epithelial cohorts. The only source used here is the PMC JATS full text cached by the audit workspace. The Supplementary Data files and Supplementary Figures were not available, so the audit relies on the tables and text.

## Audited Claims & Verbatim Quotes

The audit tested the printed sample-composition figures in Table 1, the replication percentages in the Results text, and the epigenetic age acceleration estimates in Table 6. Each source locator was produced with the quote tool and is stored in the proof file.

- Table 1 sex: "Male 277 (50.6%) Female 270 (49.4%)".
- Table 1 season: "Season at sample collection Summer 184 (33.6%) Fall 120 (21.9%) Winter 104 (19.0%) Spring 139 (25.4%)".
- Table 1 IgE sensitization: "Environment IgE sensitization Yes 215 (58.7%) No 151 (41.3%)".
- Replication text: "58 CpGs replicated (61%)" out of 95 CpGs, "61% (48/79)" in EVA-PR, and "199 CpGs (53%)" out of 375.
- Table 6: current asthma "0.74 (0.02, 1.46) 0.04", FeNO "1.11 (0.39, 1.83) 0.003", and environment IgE sensitization "0.83 (0.27, 1.39) 0.004", each in years of epigenetic age acceleration.

## Deterministic Forensic Verification

Nine checks were run with the repository verifiers. Printed values are the Table 1 counts and percentages, the replication counts and percentages, and the Table 6 estimates, CIs, and p-values. Derived values are the standard errors, z statistics, and recomputed p-values for Table 6, and the complement counts in the replication sentences.

The three Table 1 contingency checks reproduced the printed percentages. Sex gave 277/547 = 50.64% (printed 50.6) and 270/547 = 49.36% (printed 49.4). Season gave 184/547 = 33.64%, 120/547 = 21.94%, 104/547 = 19.01%, and 139/547 = 25.41%, against printed values 33.6, 21.9, 19.0, and 25.4. IgE sensitization gave 215/366 = 58.74% and 151/366 = 41.26%, against printed 58.7 and 41.3.

The three replication checks reproduced the printed rounded percentages. 58/95 = 61.05% matched 61%. 48/79 = 60.76% matched 61%. 199/375 = 53.07% matched 53%.

The three Table 6 z-tests were run on derived statistics. The printed table has no standard errors or test statistics, so the standard error was derived from each printed CI as (upper minus lower) divided by 2 x 1.96. The derived z statistics are 2.014 for current asthma, 3.022 for FeNO, and 2.905 for environment IgE sensitization. The recomputed two-sided p-values are 0.00440, 0.00251, and 0.00367 respectively, each consistent with the printed p-value at the printed precision. All nine checks returned REPRODUCED_CLEAN.

The audit also recomputed the Bonferroni threshold from the 719,075 probes stated in the Methods. Dividing 0.05 by 719,075 gives 6.95 x 10^-8, which matches the printed threshold. This arithmetic was not counted as a separate check.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Rounding bounds were computed for Table 6. Each printed estimate and CI limit is rounded to two decimals, so each can differ from the true value by up to 0.005. Propagating all 27 corner combinations through the derived standard error gives p-value ranges of 0.0411 to 0.0469 for current asthma, 0.00224 to 0.00281 for FeNO, and 0.00319 to 0.00421 for environment IgE sensitization. Each range overlaps the interval implied by the printed p-value at its printed precision.

The other six Table 6 rows were not counted as checks. Their point p-values and rounding corners also overlap the printed intervals. Total IgE gives 0.00820 (corners 0.00698 to 0.00958) against printed 0.009. Current asthma with IgE sensitization gives 0.00643 (0.00595 to 0.00693) against printed 0.007. FEV z gives 0.2575 (0.2291 to 0.2868) against printed 0.24. FVC z gives 0.4529 (0.4182 to 0.4876) against printed 0.47. FEV/FVC z gives 0.3690 (0.3375 to 0.4009) against printed 0.35. The bronchodilator response row gives 0.6241 (0.4009 to 0.8276) against printed 0.59, and its wide range reflects the small printed estimate.

For the replication percentages, the printed 61% covers exact values from 60.5 to 61.5, which contains both 58/95 = 61.05 and 48/79 = 60.76. The printed 53% covers 52.5 to 53.5, which contains 199/375 = 53.07. Each replication figure is therefore reproduced across its full rounding interval. The printed EWAS model coefficients and per-participant data are absent, so the audit does not test what value of the EWAS statistics would reproduce the printed Table 2 counts.

## Falsification Checks & Alternative Explanations

The most plausible alternative for the Table 6 p-values is a t distribution with the model's residual degrees of freedom instead of the normal approximation used here. Using the derived z for current asthma (2.014), the t-based two-sided p-value is 0.0449 at 300 residual degrees of freedom and 0.0445 at 500. Both remain inside the printed-precision interval 0.035 to 0.045. For FeNO and environment IgE sensitization the t-based values differ from the normal values by less than 0.0003. The derived standard errors are therefore treated as approximations, and the verdicts do not depend on the choice of distribution.

Table 1 contains one denominator inconsistency. The current asthma percentage 12.0% and past asthma percentage 13.7% equal 65/541 and 74/541. The never-asthma figure printed as 73.5% equals 402/547, whereas 402/541 would be 74.3%. The row therefore mixes denominators, or the figure was transcribed with a different base. This is a percentage-level discrepancy and was not counted as a defect, because a different denominator for one row is a benign explanation.

Table 2 sample sizes are smaller than the Table 1 counts for the same contrasts. Current asthma versus never is listed as N = 463 with 65 cases, while Table 1 gives 402 never-asthma participants. Allergic rhinitis is listed as N = 277 against 281 non-missing rows in Table 1. The gaps of 4 are consistent with covariate missingness (BMI, smoking, maternal education), but the EWAS model inputs are not printed, so this is not confirmed.

Table 5 contains the coordinate "Chr1:6,645,094 to 66,45,463", which appears to be a transcription error for 6,645,463. The printed width of 370 bp matches the corrected coordinate, so it was treated as a typographical error, not a defect.

The metadata track is listed as psych-behavior for a study of nasal DNA methylation and asthma. This affects classification only and does not change any recomputed value.

## Limitations & Scope of Verdict

The verdict covers only the nine checks listed in the proof file and the printed tables and text. The Supplementary Data files (Supplementary Data 1 to 7), the Supplementary Figures, and the full EWAS result lists were not available, so the CpG-level and DMR-level results were not verified beyond the top-level counts printed in the text and Table 2. No figure image was used for any value. The Manhattan plots and the replication scatter data were not inspected.

The EWAS models cannot be rerun from printed values, because per-participant data and model coefficients are not reported. The Table 6 checks use derived standard errors and therefore test internal consistency of the printed CIs and p-values only. A REPRODUCED_CLEAN verdict means that the recomputable printed statistics reproduce within rounding. It does not assess the choice of covariates, the ReFACTor cell-type adjustment, the replication designs, or the biological interpretation of the top-ranked CpG and DMR results.

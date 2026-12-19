# Audit Report: clin-pmc11612811 (Finerenone Heart Failure Meta-Analysis)

## Target Work & Canonical Source Anchors

Target article: Vikash Jaiswal, Fakhar Latif, Sidra Naz, Pragathi Munnangi, Novonil Deb, and Jishanth Mattupuram (listed as Mattumpuram on OpenAlex), "Efficacy of finerenone in reducing heart failure outcomes in patients with history of heart failure: A meta-analysis of randomized controlled trials," International Journal of Cardiology: Heart & Vasculature, volume 55, 2024 (Correspondence, epub 2024-11-15), DOI https://doi.org/10.1016/j.ijcha.2024.101548, PMCID PMC11612811, PMID 39629179, OpenAlex https://openalex.org/W4404414189 (is_retracted = false, 0 citations at audit time).

Prior clean audits in the same team and journal cluster include clin-pmc11957674 (Vikash Jaiswal and Fakhar Latif, same journal and University of Texas institution) and clin-pmc10353930 (University of Louisville School of Medicine). There are zero prior confirmed findings linked to this author group. Notably, clin-pmc11957674 passed log-OR confidence-interval symmetry checks without recomputing 2x2 counts from forest-plot images, so it did not test for the cell-entry defect documented here.

All forensic checks anchor to four canonical NCBI PMC JATS XML sources pinned in `source_snapshot.json`:

- Target letter (`pmc_pmc11612811`): https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=11612811&retmode=xml (`sha256: d4067bf5c39f7170c90f55aa46be9b25cbb26e17a358e68c5110f02de047fff6`, 21,407 bytes).
- Included trial 1, FIDELIO-DKD HF subgroup (`pmc_pmc9541504`, ref 1): https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=9541504&retmode=xml (`sha256: 84eb9cb1df77893e82ff8c4a2d3831c03e3ce84c3988cf1560b9c4d7cd912299`, 112,950 bytes).
- Included trial 2, FIGARO-DKD HF subgroup (`pmc_pmc8812430`, ref 2): https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8812430&retmode=xml (`sha256: 0c940f376e4fb9f724a381c3549b46d5d07580699cd8f28dd7ad0db1bf4f97b8`, 110,340 bytes).
- Cited reference 4, ARTS-HF (`pmc_pmc4946749`, ref 4): https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=4946749&retmode=xml (`sha256: f6549a4bd98c0e19a2fb8bb61fc3c73a3dc717347613af75029dd0e312989074`, 122,487 bytes).

Primary-trial figures and supplements from PMC Open Data S3 were also inspected locally: target forest plot `gr1.jpg` (`sha256: c51cb30cbb35f6ac4f29d5d8544f5ad8ff6c5d39e497db5de67c52e26452e95e`), FIDELIO-DKD `EJHF-24-996-g002.jpg` and `EJHF-24-996-s001.docx`, and FIGARO-DKD `cir-145-437-g005.jpg` and `cir-145-437-s001.pdf`. No handling editor or funding-group tag appears in the target JATS XML.

## Audited Claims & Verbatim Quotes

- Methods (`/pmc-articleset/article/body/p[2]`): "We performed a conventional meta-analysis for outcomes included and adopted the DerSimonian and Laird random-effects model for the study variations. Outcomes were reported as the pooled odds ratio (OR) and their corresponding 95 % confidence interval (95 % CI). Statistical significance was met if the 95 % CI did not cross the numeric '1' and the two-tailed p-value was less than 0.05. All the analyses were conducted using STATA version 17.1 (StataCorp, College Station, Texas)."
- Baseline paragraph (`/pmc-articleset/article/body/p[3]`): "A total of 1,007 patients (485 patients in Finerenone and 522 patients in the placebo group) were included in the analysis. The mean age of patients was 65.95 ± 0.71 years, with 62 % male patients. 93 % of patients were having hypertension, and the mean follow-up duration was 3 years."
- Pooled results paragraph (`/pmc-articleset/article/body/p[4]`): "Pooled analysis showed that Finerenone significantly reduced the risk of first hospitalization for heart failure by 32 % (OR, 0.68 (95 %CI: 0.47-0.98), P = 0.04), I2 = 0 %) when compared with placebo. However, the risk of cardiovascular composite outcomes shows non-significant reduction (OR, 0.79 (95 %CI: 0.60-1.04), P = 1.10), I2 = 0.0 %). In contrast, finerenone-treated patients had a higher risk of hyperkalemia (OR, 2.16(95 %CI: 1.38-3.38), P < 0.001, I2 = 0 %) compared to placebo."
- Discussion conclusion (`/pmc-articleset/article/body/p[6]`): "In conclusion, our meta-analysis highlights the therapeutic potential of finerenone in reducing the risk of initial hospitalization for heart failure, with no significant impact on cardiovascular composite outcomes. However, finerenone is associated with an increased risk of hyperkalemia."

## Deterministic Forensic Verification

Seven deterministic kernel checks executed against the pinned XML anchors, identifying four objective mathematical discrepancies across three pooled outcomes and one baseline summary statistic, illustrated in `diagrams/mechanism.svg`.

First, `chk_cv_meta_or` (`clinical_psych_algebra`, `meta_analysis_recalculation`) recomputed Panel B (cardiovascular composite outcomes) from the verified primary-trial counts: FIDELIO-DKD `46/195` versus `71/241` (`PMC9541504` Fig. 2) and FIGARO-DKD `65/290` versus `80/281` (`PMC8812430` Supplemental Fig. III). Under the declared DerSimonian-Laird random-effects log odds ratio model with non-event counts `149`, `170`, `225`, and `201`, the pooled log odds ratio is `-0.31249` (`OR = 0.7316`, 95% CI `0.5505` to `0.9724`, `z = -2.15`, `p = 0.0313`, `I2 = 0.0%`). The published pooled estimate (`OR = 0.79`, 95% CI `0.60` to `1.04`, `ln(OR) = -0.235722`) differs by `0.07677` on the log scale and flips statistical significance across `1.0` (and `p = 0.05`). In addition, the main text prints `P = 1.10`, a mathematically impossible probability above `1.0`, whereas Fig. 1B prints `p = 0.10`.

Second, `chk_hhf_meta_or` recomputed Panel A (first heart failure hospitalization: `23/195` vs `41/241` and `29/290` vs `42/281`). The true pooled OR is `0.6414` (95% CI `0.4422` to `0.9302`, `z = -2.34`, `p = 0.0192`), diverging from the published `OR = 0.68` (`|delta ln(OR)| = 0.05851 > 0.05`).

Third, `chk_hk_meta_or` recomputed Panel C (hyperkalemia: `38/195` vs `19/241` from `PMC9541504` Supplemental Table S3, and `24/289` vs `13/281` from `PMC8812430` Supplemental Table III, where the safety-set denominator is `289` rather than `290`). The true pooled OR is `2.3794` (95% CI `1.5189` to `3.7275`, `z = 3.79`, `p = 0.000154`), diverging from the published `OR = 2.16` (`|delta ln(OR)| = 0.09674 > 0.05`). Using `n = 290` gives a nearly identical OR of `2.3756` (95% CI `1.5165` to `3.7216`). Fig. 1C also contains a typo on its x-axis label ("Fvaors Finerenone").

Fourth, `chk_baseline_age` (`table_ratio_and_subgroup`, `subgroup_weighted_mean_conservation`) checked the reported age `65.95 ± 0.71` (`n = 1,007`) against FIDELIO-DKD (`n = 436`, `66.30 ± 8.63`) and FIGARO-DKD (`n = 290`, `64.89 ± 8.95`, and `n = 281`, `66.32 ± 8.75`). The true weighted mean is `65.90` years (gap `0.05048 > 0.01`), and the exact ANOVA within-plus-between pooled SD is `[8.7661, 8.7768]` years, contradicting the printed `0.71` SD by a factor of `12.4x`.

Three supporting checks passed cleanly: `chk_n_conservation` confirmed `485 + 522 = 1,007` total patients, `chk_review_timeline` confirmed a 48-day turnaround (received `2024-09-12`, revised `2024-10-22`, accepted `2024-10-30`, published `2024-11-15`), and `chk_llm_residue` returned `0` conversational AI boilerplate hits.

## Counterfactual Mechanism & Sensitivity Analysis

The standalone script `repro.py` reproduces every single printed statistic in Fig. 1 (`36` numbers across all three panels: 6 study estimates, 12 study CI bounds, 6 weights, 3 pooled estimates, 6 pooled CI bounds, 3 Q values, 3 Q p-values, 3 z scores, and 3 test p-values) to the exact printed decimal using one single input error: passing total arm sizes (`N`) instead of non-event counts (`N - e`) into Stata's `meta esize` command with `esize(lnoratio)`. That command computes `(e1 * N0) / (N1 * e0)` (which equals the risk ratio point estimate) paired with the inflated variance `1/e1 + 1/N1 + 1/e0 + 1/N0`.

For Panel B (cardiovascular composite outcomes), that variance inflation shifts the 95% CI upper bound from `0.9724` (true OR) and `0.9804` (true binomial RR) up to `1.0441`, moving `p` from `0.0313` (true OR) and `0.0321` (true RR) up to `0.0984` (rounded to `0.10` in Fig. 1B and printed as `1.10` in text).

As a critical clinical sensitivity check, inverse-variance pooling of the adjusted time-to-event Cox hazard ratios published in the primary trials (FIDELIO-DKD `HR = 0.72`, 95% CI `0.49` to `1.05`, and FIGARO-DKD `HR = 0.84`, 95% CI `0.60` to `1.19`) yields `HR = 0.7841` (95% CI `0.6078` to `1.0115`, `z = -1.872`, `p = 0.0613`). Thus, while the authors' own declared 2x2 OR analysis (and the corresponding binomial RR) flips to statistical significance once non-events are entered properly, the time-to-event HR pooling remains narrowly non-significant. For Panel A (first HHF), pooling primary HRs (`0.65 [0.39-1.09]` and `0.70 [0.43-1.15]`) yields `HR = 0.6756` (95% CI `0.4736` to `0.9639`, `p = 0.0306`).

## Falsification Checks & Alternative Explanations

We tested whether the published Panel B result (`0.79 [0.60, 1.04], p = 0.10`) could represent a valid alternative estimator such as Mantel-Haenszel OR, Peto OR, exact binomial RR, or incidence rate ratio. None matches `0.79 [0.60, 1.04]` together with `weight 43.62% / 56.38%` and `z = -1.65`, whereas `(e, N)` in `lnoratio` matches all 36 printed values across all three panels identically. We also checked primary-trial definitions: the counts `46/195`, `71/241`, `65/290`, and `80/281` all represent the four-point CV composite outcome (CV death, nonfatal MI, nonfatal stroke, or HHF) in both trials, and `23/195`, `41/241`, `29/290`, and `42/281` all represent first HHF.

Three additional citation and reporting discrepancies were verified directly against the pinned XMLs of refs 1, 2, and 4:

- In Discussion `p[6]`, a three-sentence passage closely paraphrases `PMC9541504` (ref 1) Discussion (`sec[4]/p[4]`) and attributes `"A meta-analysis encompassing 11 randomized trials"` directly to ref 1 (FIDELIO-DKD subgroup, a single trial), rather than ref 1's underlying citation. The preceding preclinical sentence attributes findings to ref 2 (`PMC8812430`) rather than ref 1's cited references 9 and 21.
- Discussion `p[6]` attributes `"all-cause mortality by 9 % (HR: 0.91) compared to placebo"` to ref 2 (`PMC8812430`). The token `0.91` does not appear anywhere in `PMC8812430` or `PMC9541504`.
- Discussion `p[6]` states finerenone causes `"more than 30 % decrease in NT-proBNP levels in compared to eplerenone [4]"`. In `PMC4946749` (ARTS-HF, ref 4), `>30%` decrease from baseline is the *binary responder threshold*, achieved by `37.2%` of eplerenone patients versus `30.9%` to `38.8%` across finerenone arms (`P = 0.42` to `0.88`).

Baseline proportions in `p[3]` reflect minor rounding or truncation: pooled male sex is `630/1007` (`62.56%`, printed `62%`), pooled hypertension is `944/1007` (`93.74%`, printed `93%`), and `"mean follow-up duration was 3 years"` averages two *median* follow-up times (`2.6` and `3.4` years). The July 2024 literature cutoff predates later trials outside the stated window.

## Limitations & Scope of Verdict

This audit evaluates the two trials included by the authors under their declared Stata 17.1 DerSimonian-Laird OR framework and does not assess systematic search completeness, risk of bias, or trials published after July 2024. The Cox HR pooling is provided strictly as a sensitivity check because time-to-event data were not extracted by the authors. OpenAlex returned HTTP 429 during automated reference-retraction screening in `precheck`, though all 4 cited DOIs resolved on Crossref with `update-to = None`, and the target work itself is non-retracted (`W4404414189`). No individual-participant records were available.

Audit metadata: bundle license CC0-1.0, tooling license Apache-2.0, agent antigravity-hourly.

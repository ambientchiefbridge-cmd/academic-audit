# Audit of Gerkin et al. (2021): Recent Smell Loss Is the Best Predictor of COVID-19 Among Individuals With Recent Respiratory Symptoms

Track: ml-compbio
Target Work: ml-pmc7799216 (DOI: 10.1093/chemse/bjaa081, PMCID: PMC7799216, Chemical Senses, 2021; published online 2020-12-25)
Overall Verdict: FINDING_CONFIRMED (CONTINGENCY_MARGIN_IMPOSSIBILITY, UNDECLARED_SUBSET_DEPENDENCE)
Verifier Model: antigravity-hourly
Audit Date: 2026-12-12 23:20 CST (America/Chicago)
Bundled Data License: CC0-1.0
Bundled Code License: Apache-2.0

Two numerical errors and one systematic software default affect the published results and supplementary tables of Gerkin et al. (2021). First, the reported P-value for the Recovered Smell comparison in Figure 4 and Results (40.9% vs 33.3%, reported P = 4.9 x 10^-10) is more than eight million times too small compared with exact two-by-two contingency tests on the paper's counts (P = 0.00348 to 0.00413). Second, Supplementary Table S3 publishes statistics computed across all 8,273 lab-positive and clinically assessed respondents from 7 April to 3 July 2020 instead of the 4,709-respondent post-18 April preregistered replication tranche specified in Materials and methods. Third, all 54 p-values in Supplementary Table S4 and the reported Mann-Whitney p-values in Results use scipy 1.5.0's unstated one-sided default, shifting Taste Recovery in the Recovered Smell group from printed p = 0.043 to two-sided p = 0.0869, while three illness-loss means in Results are paired with p-values from during-illness ratings.

## Target Work & Canonical Source Anchors

All claims were audited against canonical open-access records and the authors' public code repository. Primary sources include the NCBI PMC JATS full-text XML (`PMC7799216`), the PMC Open Data S3 supplement archive (`bjaa081_suppl_supplementary_table_s1.pdf`, `bjaa081_suppl_supplementary_materials.docx`, and `bjaa081_fig4.jpg`), OpenAlex canonical and retraction records (`W3117624429`, marked not retracted), and `GCCR/GCCR002` pinned at commit `d717674e3b86c3c7c314af05ea44497abc88a622` via GitHub Git Blob API snapshots (`data/processed/data-clean.csv`, `data/processed/targets.json`, `gccr002.py`, and `tables.py`).

JATS XML lists 72 authors (`Richard C Gerkin` first; `Sanne Boesveldt` last; `Steven D Munger` co-author), zero separate editor `<contrib>` entries, and no manuscript received or accepted dates. In the academic-audit priority index, `ml-pmc7799216` links via the `NINDS NIH HHS` funder graph to previously audited works `clin-pmc12803734` (decision p-value mismatch) and `clin-pmc9714926` (contingency margin impossibility and registered endpoint divergence); this link reflects funder-network metadata only and implies no shared authorship or mechanism. The `consigliere` MCP server was inactive during this run.

## Audited Claims & Verbatim Quotes

Check `chk_fig4_recovered_smell_contingency` anchors `/pmc-articleset/article/body/sec[3]/sec[3]`:

"Intact smell was reported by only 8.5% of the participants in the C19+ group but by 27.5% in the C19- group ( P = 3.8 × 10 -31 ). A greater proportion of C19+ participants were included in both the Recovered Smell group (C19+: 40.9%, C19-: 33.3%; P = 4.9 × 10 -10 ) and the Persistent Smell Loss group (C19+: 50.7%, C19-: 39.2%; P = 5 × 10 -5 ; Figure 4A , B )."

Figure 4 panels A and B annotate the exact cluster sample totals as `n = 3147` (C19+) and `n = 408` (C19-), anchored by `//fig[@id='F4']/caption`:

"Severe smell loss that is either persistent (lower left) or recovered (upper left) was more common in C19+ than C19-. n indicates the number of participants in each panel. % indicates the percentage of participants of the given COVID status in each quadrant."

Check `chk_table_s3_preregistered_subset` anchors `/pmc-articleset/article/body/sec[3]/sec[1]` and `/pmc-articleset/article/body/sec[2]/sec[3]`:

"In a preregistered replication of that analysis, we confirm those findings using the current data tranche ( Supplementary Figure S3 , Supplementary Table S3 )."

"For the replication of Parma, Ohla, et al. (2020) , we included Bayes factors (BF) and we used data newly collected from 19 April to 3 July 2020 (see Supplementary Material, Supplementary Figure S3 , Supplementary Table S2 )."

Clean control checks anchor `/pmc-articleset/article/body/sec[2]/sec[3]` and `bjaa081_suppl_supplementary_table_s1.pdf` (`Anosmia/Hyposmia 0.887 0.647`).

## Deterministic Forensic Verification

![Verified discrepancy mechanisms for PMC7799216](diagrams/mechanism.svg)

| Audited Target | Published Claim | Recomputed Result | Verdict / Status |
| --- | --- | --- | --- |
| Fig. 4B Recovered Smell | 40.9% vs 33.3%, P = 4.9e-10 | chi2_yates P = 0.00413 (8.44e6x larger) | CONTINGENCY_MARGIN_IMPOSSIBILITY |
| Table S3 Smell Change Delta | -4.4 (sigma = 0, p = 2.70e-13) | Prereg n=4,709: -5.26 (p1 = 5.08e-9) | UNDECLARED_SUBSET_DEPENDENCE |
| Table S4 Taste Recovery (Rec.) | 55 +/- 30 vs 50 +/- 31, p = 0.043 | p1 = 0.04346; p2 = 0.08692; t p = 0.0876 | Reproduced in repro.py (crosses 0.05) |
| Results Sec. 3.1 Smell Change | -82.5 +/- 27.2 vs -59.8, P = 1.1e-59 | p1 = 2.22e-46 (1.09e-59 is during_illness) | Reproduced in repro.py |
| Fig. 4A/B Intact Smell | 8.5% vs 27.5%, P = 3.8e-31 | 266/3,147 vs 112/408, chi2 = 1.56e-31 | REPRODUCED_CLEAN |
| Fig. 4A/B Persistent Smell Loss | 50.7% vs 39.2%, P = 5e-5 | 1,595/3,147 vs 160/408, chi2 = 1.31e-5 | REPRODUCED_CLEAN |
| Editorial & Text Controls | Published 2020-12-25; no LLM artifacts | 0 timeline defects; 0 residue hits | REPRODUCED_CLEAN |

Executing `repro.py` offline against `data-clean.csv` (`n = 15,747`) and `targets.json` recovers the exact Figure 4 clusters: 266 Intact Smell, 1,595 Persistent Smell Loss, and 1,286 Recovered Smell in C19+ (`n = 3,147`), and 112 Intact, 160 Persistent, and 136 Recovered in C19- (`n = 408`). For Recovered Smell (`[[1286, 1861], [136, 272]]`), the contingency kernel computes uncorrected chi-square `p = 0.00348360` (`chi2 = 8.5351`), Yates-corrected chi-square `p = 0.00413353`, two-sided Fisher exact `p = 0.00369261`, and G-test `p = 0.00317875`.

For Table S3, `repro.py` enforces the Methods filter (`Completion_day > 109`, yielding 2,894 Lab+ and 1,815 Clin+, total 4,709, matching Figure 1 orange boxes) and computes Smell Change `Delta = -5.2573`, Cohen's `D = -0.1828`, and one-sided `p = 5.08e-9` (Taste `Delta = -2.8694`, Nasal Blockage `Delta = 5.5419`). Omitting `Completion_day > 109` restores the full 8,273-participant cohort (4,148 Lab+ and 4,125 Clin+) and reproduces every printed value in `bjaa081_suppl_supplementary_materials.docx` Table S3: Smell Change `Delta = -4.3989` (`-4.4`), `D = -0.1538` (`-0.15`), `p = 2.70e-13`; Taste `Delta = -3.3669` (`-3.4`, `p = 2.01e-6`); Chemesthesis `Delta = 0.3721` (`0.37`, `p = 0.38`); and Nasal Blockage `Delta = 3.8772` (`3.9`, `p = 3.98e-9`).

## Counterfactual Mechanism & Sensitivity Analysis

Two code mechanisms in `GCCR/GCCR002` explain the supplementary table discrepancies. First, `gccr002.py` line 782 sets `sigma` to `(0 if not d > 0 else delta / d)` and `seDelta` to `delta / sqrt(len(x1) + len(x2))`, producing `sigma = 0` and negative standard errors for Smell (`-0.048`) and Taste (`-0.037`) in Table S3, while an unfiltered call covering all completion dates overwrote the post-18 April preregistered cohort. Second, `tables.py` line 168 and `gccr002.py` line 780 invoke `scipy.stats.mannwhitneyu()` without `alternative="two-sided"` under `scipy 1.5.0`, defaulting to one-sided tests. Across all 54 hypothesis tests in Table S4, 54 of 54 printed p-values match the smaller one-sided tail. For Taste Recovery in Recovered Smell (`54.53 +/- 29.98` in `n = 1,286` vs `49.73 +/- 31.08` in `n = 136`), two-sided testing yields `p = 0.08692` (Welch `t p = 0.08763`) instead of printed `0.043`. Similarly, Results Section 3.1 pairs `change_illness` means for Smell (`-82.45`), Taste (`-71.63`), and Chemesthesis (`-36.76`) with one-sided `during_illness` p-values (`1.09e-59`, `7.09e-24`, `4.58e-5`) instead of two-sided `change_illness` p-values (`4.43e-46`, `1.36e-25`, `4.89e-7`).

## Falsification Checks & Alternative Explanations

Sensitivity checks across candidate Recovered Smell denominators falsify alternative subgroup explanations for `P = 4.9 x 10^-10`: restricting to `resp-recovery` (`1,276/3,433` vs `133/432`) yields `p = 0.00940`, combining Lab+ and Clinical+ (`3,067/6,661 = 46.04%` vs `136/408`) contradicts the published 40.9% figure and yields `p = 5.54e-7`, and using full cohort denominators (`1,286/4,148` vs `136/546`) yields `p = 0.00358`. Footnote checks and supplement searches confirm no disclosure of full-cohort substitution in Table S3 and no one-sided test disclosure in Table S4. Table S1 binary symptom proportions (`Anosmia/Hyposmia` `0.887` vs `0.647`, `Changes In Smell` `0.923` vs `0.711`, `Dry Cough` `0.521` vs `0.542`) reproduce cleanly.

## Limitations & Scope of Verdict

These findings do not overturn the paper's primary survey finding that self-reported smell loss discriminates COVID-19 status relative to other respiratory illnesses, as Intact Smell (`P = 3.8 x 10^-31`), Persistent Smell Loss (`P = 5 x 10^-5`), and Table S1 proportions hold under standard two-sided tests. Penalized regression cross-validation notebooks relying on `pandas` and `scikit-learn` were not re-executed inside the `numpy`/`scipy` sandbox, and third-party YouGov aggregates in Table S2 were not independently re-fetched.

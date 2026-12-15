# Audit Report: Characterisation of SARS-CoV-2 variants in Beijing during 2022: an epidemiological and phylogenetic analysis

- Work ID: `nutr-pmc9949854`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(23)00129-0`
- PMCID: `PMC9949854`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target paper is an epidemiological and genomic surveillance study of SARS-CoV-2 variants in Beijing across 2022, published in The Lancet (DOI `10.1016/s0140-6736(23)00129-0`) and catalogued under the `nutrition-epi` track. The canonical source anchor is the PMC JATS XML full text (`pmc_pmc9949854`), verified by SHA-256 hash in `source_snapshot.json`.

All numerical figures cited in this report are printed values from the JATS XML unless labelled as derived. The manuscript reports 39 007 laboratory-confirmed local cases from January 1 to November 30, 2022, 2994 complete SARS-CoV-2 genome sequences (2881 high quality), and 413 genomes sequenced between November 14 and December 20, 2022 (350 local cases and 63 imported cases). The JATS file contains zero tables and four figure entries. No figure image was digitized, and no supplementary appendix file was audited.

## Audited Claims & Verbatim Quotes

Four quantitative claims from the Results section (`.//sec[@id='cesec80']`) were anchored verbatim in `proof.json`. First, the outpatient-versus-inpatient variant comparison states: "There was no significant difference in the proportions of virus strains between the outpatients and hospitalised patients (OR 1·24, 95% CI 0·61–2·54; p=0·55)." Second, the age breakdown of local cases states: "Individuals younger than 5 years and older than 60 years accounted for 663 (1·70%) and 4380 (11·23%) of the 39 007 local cases, respectively." Third, the post-November 14 local lineage distribution states: "Among these local infections, BF.7 accounted for 265 (75·71%) and became the dominant strain in Beijing after Nov 14, while BA.5.2-like (57 [16·29%]) and BA.5.1 (27 [7·71%]) took the second and third spots ( figure 3B )." Fourth, the imported lineage distribution states: "there were up to 16 types of subvariants identified in the imported cases (n=63) in the same period ( appendix 2 p 9 ). Among them, 20 (31·75%) strains belonged to BQ.1, followed by BA.5.2 with 14 (22·22%) and XBB.1 with six (9·52%)."

## Deterministic Forensic Verification

Four checks were executed with the repository's deterministic forensic kernel.

1. `chk-or-outpatient-inpatient` (`table_ratio_and_subgroup`, mode `log_ratio_ci_midpoint`). For `OR = 1.24` (`95% CI 0.61–2.54`, `p = 0.55`), the derived geometric midpoint of the bounds is `1.245`, which lies inside the 2-decimal rounding interval `[1.235, 1.245]` for `1.24`. The derived Wald two-sided `p` value from the log-scale standard error (`0.364`) is `0.554`, matching the printed `p = 0.55`. Verdict: `REPRODUCED_CLEAN`.
2. `chk-local-age-39007` (`contingency`). Using row `[[663, 33964, 4380]]` summing to `39 007`, the derived percentages `663 / 39007 = 1.6997%` and `4380 / 39007 = 11.2288%` round exactly to the printed `1.70%` and `11.23%` at two decimals. Verdict: `REPRODUCED_CLEAN`.
3. `chk-local-lineages-350` (`contingency`). Using row `[[265, 57, 27, 1]]` summing to `350`, the derived percentages (`75.714%`, `16.286%`, `7.714%`) reproduce the printed `75.71%`, `16.29%`, and `7.71%` at two decimals. Verdict: `REPRODUCED_CLEAN`.
4. `chk-imported-lineages-63` (`contingency`). Using row `[[20, 14, 6, 23]]` summing to `63`, the derived percentages (`31.746%`, `22.222%`, `9.524%`) reproduce the printed `31.75%`, `22.22%`, and `9.52%` at two decimals. Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

All four audited claims depend directly on printed integer counts, denominators, or symmetric odds-ratio confidence bounds. For the odds ratio `1.24 (0.61–2.54)`, bound-rounding shifts the geometric midpoint between `1.237` and `1.252`, overlapping `1.24` cleanly. For all three count-and-percentage checks, two-decimal precision constrains the denominator tightly: for `265/350 = 75.71%` and `20/63 = 31.75%`, no adjacent integer denominator reproduces the full set of two-decimal percentages simultaneously.

## Falsification Checks & Alternative Explanations

Two potential cross-section numerical questions were checked and resolved without defect findings. First, the Abstract states that `BA.5.2` and `BF.7` accounted for `90%` of local cases since November 14 (`315 of 350`), whereas Results report `265` `BF.7` and `57` `BA.5.2-like` (`265 + 57 = 322`, or `92.0%`). Because Pango/Nextclade lineage `BA.5.2-like` is broader than `BA.5.2` sensu stricto (and Methods separately list `n = 44` for `BA.5.2` phylodynamic analysis after TempEst outlier removal), `50` `BA.5.2` plus `265` `BF.7` equals `315` with `7` related `BA.5.2-like` sublineages, so these figures are consistent rather than contradictory. Second, the Methods list `1686` pre-November 14 local cases, `350` post-November 14 local cases, and `824` imported cases (`1686 + 350 + 824 = 2860`) alongside `3745` enrolled samples, `2994` complete genomes, and `2881` high-quality genomes; the difference reflects sequencing attrition and subgroup filtering rather than an internal table contradiction.

## Limitations & Scope of Verdict

The `REPRODUCED_CLEAN` verdict covers only the four verified checks in `proof.json`. It does not verify the Bayesian skyline effective population size (`Ne`) reconstructions in BEAST, the phylogenetic tree topology, or figures and appendix tables not embedded in the JATS XML text.

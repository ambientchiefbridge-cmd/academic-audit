# Audit Report: Learn before lecture: A strategy that improves learning outcomes in a large introductory biology class

- Work ID: `educ-pmc2995765`
- Track: `education-policy`
- DOI: `10.1187/cbe.10-04-0063`
- PMCID: `PMC2995765`
- Journal: CBE life sciences education

## Target Work & Canonical Source Anchors

- `pmc_pmc2995765` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=2995765&retmode=xml` (SHA-256: `9b234fa57ee97df7b2df2f3b4b1e02496a640171e894e06b5f93992eb48b264e`)
- Supplemental material inspected during manual verification (PMC OA S3): `supp_9_4_473__1.pdf` (Appendix A: Matched Exam Questions) and Figures 1 through 4 (`cbe0041002960001.jpg` through `cbe0041002960004.jpg`).

Moravec, Williams, Aguilar-Roca, and O'Dowd (2010) evaluated whether shifting 4 to 5 introductory slides per lecture into pre-class Learn Before Lecture (LBL) assignments freed class time for active-learning exercises and improved final-exam performance in Bio 93 at the University of California, Irvine. The study compared Fall 2009 students (Sections A and B; registrar `n = 795`, exam `n = 771`) against historical cohorts from Fall 2007 (Section A; registrar `n = 438`, exam `n = 433`) and Fall 2008 (Sections A and B; registrar `n = 872`, exam `n = 854`) taught by the same instructional team. Three LBL modules (Organelle, Inheritance, and Cloning) were tested using a cross-over worksheet-versus-video design for the first two modules and a randomized drawing-versus-cut-out design for the third. The article was received on 2010-04-22, revised on 2010-09-04, and accepted on 2010-09-05 (136 days elapsed) under Monitoring Editor Barbara Wakimoto.

## Audited Claims & Verbatim Quotes

We audited five primary statistical and structural claims directly anchored to the canonical JATS XML (`pmc_pmc2995765`), along with cross-checks against Appendix A and Figures 1 through 4:

1. **Plasmids short-answer subgroup conservation (2009 Drawing vs. Cut-out):**
   > "There was no significant difference in performance between the two years with mean scores of 4.0 ± 0.04 (n = 854; 2008) compared with 3.9 ± 0.05 (n = 709; 2009) (Mann-Whitney U , p = 0.7)."
   > "Of five possible points, the mean scores for the drawing (3.9 ± 0.07, n = 368) and the cut-out groups (3.9 ± 0.08, n = 341) were not significantly different (Mann-Whitney U, p = 0.69), indicating that both methods are equally effective for student learning."

2. **Baseline cohort demographic comparisons (Table 3):**
   > "Demographic data % Female 60 63 65 C; p = 0.27 % Biology majors 78 69 75 C; p < 0.01 % Freshmen 83 80 87 C; p < 0.01 Ethnicity % East Asian 51 47 51 C-3 × 5; p = 0.31"
   > "Demographic data and SAT scores provided by the registrar without student identifiers from 2007 (n = 438), 2008 (n = 872), and 2009 (n = 795)."

3. **Six-question mean learning gain and non-LBL benchmark:**
   > "The mean increase in percentage correct calculated for the six matched questions pairs was 21.3 ± 7.5% (% correct 2009 - % correct 2007/8)."
   > "The mean in 2009 (61.3 ± 0.6%, n = 771) was 2.6% higher than in 2008 (58.7 ± 0.5, n = 854) and 7.6% lower than in 2007 (69 ± 0.8, n = 433) (p < 0.01, Dunn's multiple comparisons tests, Kruskal-Wallis)."

4. **Editorial timeline and text provenance:**
   > "Wakimoto Barbara Monitoring Editor" and `<history>` dates `received="2010-04-22"`, `rev-recd="2010-09-04"`, `accepted="2010-09-05"`.

## Deterministic Forensic Verification

All five machine-verified forensic checks in `proof.json` executed cleanly against the canonical JATS XML and returned `REPRODUCED_CLEAN`:

- **`chk_subgroup_plasmids` (`table_ratio_and_subgroup`, `subgroup_weighted_mean_conservation`):** Converting the reported standard errors to standard deviations (`SD = SEM * sqrt(n)`) gives `SD_drawing = 0.07 * sqrt(368) = 1.343` (`n = 368`) and `SD_cutout = 0.08 * sqrt(341) = 1.477` (`n = 341`). Their sample sizes sum exactly to `368 + 341 = 709`, matching both the 2009 Plasmids total (`n = 709`) and the 92% completion rate of `771` students in Table 2 (`0.92 * 771 = 709.32`). Their weighted mean is `3.9`, and the ANOVA pooled standard deviation across both subgroups is `1.408` (`SEM = 1.408 / sqrt(709) = 0.0529`, rounding to `0.05`). Under the `0.005` SEM rounding half-width (`±0.13` SD units), the reported combined spread (`1.33`) lies inside the feasible tolerance interval.
- **`chk_contingency_bio_majors` (`contingency`):** Reconstructing integer counts from Table 3 (`342/438 = 78.08%`, `602/872 = 69.04%`, `596/795 = 74.97%`; total `N = 2,105`) yields `chi2 = 14.2783` (`df = 2`), `p = 0.000793`, matching the reported `p < 0.01`.
- **`chk_contingency_freshmen` (`contingency`):** Reconstructing integer counts (`364/438 = 83.11%`, `698/872 = 80.05%`, `692/795 = 87.04%`; total `N = 2,105`) yields `chi2 = 14.6776` (`df = 2`), `p = 0.000650`, matching the reported `p < 0.01`.
- **`chk_editorial_timeline` (`editorial_and_cartel_forensics`, `review_timeline_impossibility`):** Chronological ordering across submission (`2010-04-22`), revision (`2010-09-04`), and acceptance (`2010-09-05`) is strictly monotonic with a `136`-day empirical review turnaround.
- **`chk_llm_residue` (`llm_and_reference_forensics`, `llm_prompt_residue`):** Full-text screening of `PMC2995765` detected zero conversational AI boilerplate or refusal artifacts.

Additional manual verification of Appendix A (`supp_9_4_473__1.pdf`) and Figure 1 confirmed all five two-sided Fisher's exact tests (`p < 0.001`): Multiple Alleles (`88/423` vs `505/742`, `p = 1.29e-56`), Blood Type (`316/431` vs `356/423`, `p = 1.17e-4`), Restriction Enzymes (`261/431` vs `521/709`, `p = 7.25e-6`), Ribosomes (`75/423` vs `168/423 + 125/329 = 293/752`, `p = 1.19e-14`), and Nuclear Transport (`170/436` vs `574/752`, `p = 1.86e-37`). Averaging these five exact percentage-point differences (`+47.26%`, `+10.84%`, `+12.93%`, `+21.23%`, `+37.34%`) with the Plasmids change (`78.0% - 80.0% = -2.0%`) produces a mean gain of `21.27%` (`SEM = 7.42%`), matching the reported `21.3 ± 7.5%`. Figure 3 cross-over sample sizes also reconcile exactly (`423 + 319 = 742` for Multiple Alleles; `329 + 423 = 752` for Ribosomes and Nuclear Transport).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Because Table 3 reports demographic proportions rounded to whole percentages and summary scores rounded to integers or one decimal place, exact raw counts and unrounded means cannot be uniquely inverted without registrar microdata. Sensitivity testing across all admissible rounding intervals shows that every reported summary test remains consistent with the published p-values. For `% Female` (`60%`, `63%`, `65%` across `n = 438, 872, 795`), the point-rounded counts yield `chi2 = 3.04`, `p = 0.219`, while enumerating all integer count vectors that round to the reported percentages spans `p` in `[0.121, 0.334]`, enclosing `p = 0.27`. For the `3 x 5` Ethnicity table, point-rounded counts yield `p = 0.128`, whereas admissible rounding perturbations span `p` in `[0.021, 0.387]`, enclosing `p = 0.31`. Similarly, `SAT Verbal` parametric F-test from rounded summary means and SEMs gives `p = 0.0137`, while shifting 1-significant-digit SEMs within rounding bounds (`±0.5`) brings `p` below `0.01`, consistent with the reported Kruskal-Wallis `p < 0.01`.

## Falsification Checks & Alternative Explanations

Before concluding that the manuscript is arithmetically consistent, we tested three minor numerical tensions for benign explanations:

1. **Non-LBL 2007 vs. 2009 difference (`7.5%` in text vs. `7.6%` in Figure 2 caption vs. `7.7%` from `69 - 61.3`):** This `0.1` to `0.2` percentage-point variation arises when the unrounded 2007 mean lies near `68.85%` (rounding to `69%` at zero decimals) while the unrounded 2009 mean lies near `61.30%` to `61.34%` (`68.85 - 61.30 = 7.55%`, which rounds to `7.6%`, and `68.84 - 61.34 = 7.50%`).
2. **Post-class survey format preference (`50% (220/446)` vs. `50% (218/446)`):** Dividing `220` and `218` by `446` yields `49.3%` and `48.9%` rather than `50%`. However, `220 + 218 = 438` respondents answered this forced-choice item (`8` of `446` omitted it), and `220/438 = 50.2%` and `218/438 = 49.8%`, both rounding to `50%`. The underlying counts are printed verbatim alongside the percentages.
3. **Pre-class concept assessment SEMs (`42 ± 2` vs. `48 ± 3`, `p = 0.16`):** Point estimates give `t = 6 / sqrt(4 + 9) = 1.66` (`p ≈ 0.10`), whereas rounding `42` and `48` by up to `0.5` points (e.g., `42.4` vs `47.5`, difference `5.1`, `t = 1.41`) directly reproduces `p = 0.16`.

## Limitations & Scope of Verdict

This audit verifies internal arithmetic consistency, subgroup conservation, contingency-table statistics, and publication metadata using the canonical PMC JATS XML, embedded Figures 1 through 4, and Appendix A (`supp_9_4_473__1.pdf`). Raw student-level exam scores, registrar demographic tables, and exact sub-sample counts for the 17-item pre-class concept assessment are not publicly deposited, so individual-level Kruskal-Wallis and Mann-Whitney U rank statistics (`p = 0.7`, `p = 0.69`, `p < 0.01`, `p = 0.08`) and point-biserial correlations (`PBS >= 0.30`) could not be re-executed from microdata. The clean verdict applies strictly to the verifiable summary statistics, counts, and chronological records inspected here.

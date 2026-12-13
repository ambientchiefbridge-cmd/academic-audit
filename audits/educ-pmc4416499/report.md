# Audit Report: Case study teaching method improves student performance and perceptions of learning gains

- Work ID: `educ-pmc4416499`
- Track: `education-policy`
- DOI: `10.1128/jmbe.v16i1.846`
- PMCID: `PMC4416499`
- Journal: Journal of Microbiology & Biology Education (2015)

## Target Work & Canonical Source Anchors

- `pmc_pmc4416499` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=4416499&retmode=xml` (SHA-256: `44ab1148670d1df8547df117243825437581c2bb8b0c563d8f9fbf22da1eee0c`)

Bonney (2015) evaluated whether case study instruction improves examination performance and student perceptions of learning gains relative to textbook readings and classroom discussions in an introductory biology course for biology majors at Kingsborough Community College (CUNY) across the spring, winter, and summer 2014 semesters. Out of 63 students who completed the course, 56 consented to data inclusion (23 male, 41%; 33 female, 59%; 40 freshmen, 71%; 16 sophomores, 29%). Within the same student cohort, four topics were taught using case studies—two authored by the course instructor (chemical bonds, `n = 54`; osmosis and diffusion, `n = 54`) and two authored by unaffiliated instructors from the National Center for Case Study Teaching in Science (mitosis and meiosis, `n = 51`; DNA structure and replication, `n = 50`)—and paired on course examinations with difficulty-matched control questions covering macromolecules, photosynthesis, genetic inheritance, and translation. The JATS XML records a publication date of `2015-05-01` (`pp. 21-28`, `JMBE-16-21-s001.pdf` supplement), with no received or accepted peer-review dates populated in the XML header.

## Audited Claims & Verbatim Quotes

In the Results section, Bonney (2015) reports the mean examination scores for each of the four case study topics and their paired control topics:

> "Each of the four case studies resulted in an increase in examination performance compared with control questions that was statistically significant, with an average difference of 18% (Fig. 1). The mean score on case study-related questions was 73% for the chemical bonds case study, 79% for osmosis and diffusion, 76% for mitosis and meiosis, and 70% for DNA structure and replication (Fig. 1). The mean score for non-case study-related control questions was 60%, 54%, 60%, and 52%, respectively (Fig. 1)."

The Figure 1 caption supplies the exact per-topic sample sizes:

> "Chemical bonds, n = 54; Osmosis and diffusion, n = 54; Mitosis and meiosis, n = 51; DNA structure and replication, n = 50. Error bars represent the standard error of the mean (SEM). Asterisk indicates p < 0.05."

In the Discussion section, the paper compares the two instructor-produced case studies against the two case studies written by unaffiliated authors:

> "The average difference between the two instructor-produced case studies and the two case studies published by unaffiliated instructors was only 3% in terms of both the average score on examination questions (76% compared with 73%) and the average increase in score compared with paired control items (14% compared with 17%) (Fig. 1)."

Additional demographic and Table 1 claims were anchored against the canonical XML (`63` completers, `56` consenting students, and `87%` vs `85%` combined "good" or "great" SALG ratings across author groups).

## Deterministic Forensic Verification

Five deterministic checks were executed against `pmc_pmc4416499` and the published Figure 1 raster (`jmbe-16-21f1.jpg`).

1. **Instructor-produced subgroup paired-gain conservation (`chk-1`, `table_ratio_and_subgroup` / `subgroup_weighted_mean_conservation`) — `RATIO_CI_OR_SUBGROUP_ARITHMETIC_IMPOSSIBILITY`**: For the two instructor-produced case studies, the paired score increases over control items reported in Results are `73% - 60% = 13%` for chemical bonds (`n = 54`) and `79% - 54% = 25%` for osmosis and diffusion (`n = 54`). Both the unweighted average and the sample-size-weighted average (`n = 108`) equal `(54 * 13 + 54 * 25) / 108 = 19.0%`. The Discussion instead reports `14%`, a 5.0-percentage-point discrepancy that exceeds the maximum +-1.0-percentage-point integer rounding bound (`[18.0%, 20.0%]`).
2. **Unaffiliated subgroup paired-gain conservation (`chk-2`, `table_ratio_and_subgroup` / `subgroup_weighted_mean_conservation`) — `REPRODUCED_CLEAN`**: For the two unaffiliated case studies, the paired increases are `76% - 60% = 16%` for mitosis and meiosis (`n = 51`) and `70% - 52% = 18%` for DNA structure and replication (`n = 50`). The weighted mean (`(51 * 16 + 50 * 18) / 101 = 16.99%`) and unweighted mean (`17.0%`) both match the `17%` reported in the Discussion.
3. **All-four-topic overall paired-gain conservation (`chk-3`, `table_ratio_and_subgroup` / `subgroup_weighted_mean_conservation`) — `REPRODUCED_CLEAN`**: Pooling all four paired differences (`n = 209`) gives a weighted mean of `18.029%` and an unweighted mean of `18.0%`, matching the `18%` average difference reported in Results.
4. **Figure 1 bar-length pixel geometry (`chk-4`, `plot_geometry` / `bar_label_pixel_ratio`) — `REPRODUCED_CLEAN`**: Calibrating `jmbe-16-21f1.jpg` (`367 x 650` px) between the `0%` tick (`y = 310` px) and `100%` tick (`y = 5` px; `3.05` px per percentage point) yields bar-implied means of `60.00%`, `72.79%`, `53.77%`, `79.02%`, `60.33%`, `76.72%`, `52.46%`, and `69.84%`. Every bar agrees with the integer percentages in Results within `0.72` percentage points (~2.2 px).
5. **Text integrity screening (`chk-5`, `llm_and_reference_forensics` / `llm_prompt_residue`) — `REPRODUCED_CLEAN`**: Full-text screening of `pmc_pmc4416499` confirmed zero conversational assistant prompt or refusal residue.

Beyond the formal kernel checks, independent checks of the case-study-only averages in the Discussion (`(73% + 79%) / 2 = 76%` and `(76% + 70%) / 2 = 73%`), the demographic counts (`23 + 33 = 56`, `40 + 16 = 56`), the Table 1 row sums (`100%` across all four rows), and Figure 3's coefficient of determination (`R^2 = 0.809463` on `(13, 37), (16, 52), (18, 55), (25, 62)`, matching `0.80946` and `0.81`) all reproduced cleanly.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The discrepancy in `chk-1` creates two cascading contradictions in the Discussion comparison. First, the paper's overall average difference across all four case studies is `18%` (`(13 + 25 + 16 + 18) / 4 = 18%`). Because the two unaffiliated case studies average `17%`, algebraic conservation requires the two instructor-produced case studies to average `2 * 18% - 17% = 19%`. Under the Discussion's `14%` figure, the pooled average across the two groups would drop to `(14% + 17%) / 2 = 15.5%` (or `15.45%` weighted by `n = 108` and `n = 101`), contradicting the `18%` headline figure in Results.

Second, the Discussion pairs `14%` against `17%` to state that the difference between instructor-produced and unaffiliated case studies was `only 3%` in both mean exam score (`76%` vs `73%`) and paired gain (`14%` vs `17%`). Under the true paired-gain mean of `19%`, the between-group gap in paired gains is `19% - 17% = 2%`, and its direction reverses: instructor-produced case studies yielded a slightly larger average gain over paired controls (`+19%`) than unaffiliated case studies (`+17%`), rather than a 3-percentage-point smaller gain (`14%` vs `17%`). That direction matches the case-study-only score difference (`76%` vs `73%`, `+3%` in favor of instructor-produced cases). Note that the paper's substantive conclusion—that unaffiliated published case studies performed comparably to instructor-authored case studies without a statistically significant difference—is unaffected and arguably strengthened by the narrower `2%` gain gap.

## Falsification Checks & Alternative Explanations

Several benign explanations were tested and excluded before classifying `chk-1` as an arithmetic conservation defect:

1. **Could Figure 1 show different numbers from the Results text?** Pixel measurement of `jmbe-16-21f1.jpg` (`chk-4`) verified all eight bars match `60%, 73%, 54%, 79%, 60%, 76%, 52%, 70%` within `<= 0.72` percentage points, giving pixel-derived paired gains of `12.79%` and `25.25%` (mean `19.02%`), not `14%`.
2. **Could sample-size weighting or missing observations explain `14%`?** Figure 1 reports `n = 54` for both chemical bonds and osmosis and diffusion, so weighted and unweighted averages are identical (`19.0%`). Even if missingness were hypothesized, neither individual topic gain (`13%` and `25%`) is below `14%` except chemical bonds (`13%`), meaning no weighted combination with non-negative weights where osmosis and diffusion receives at least `1/12` weight could average `14%`.
3. **Could `14%` reflect relative percentage gain, geometric mean, or a different subset?** Relative percentage gains are `+21.67%` (`13/60`) and `+46.30%` (`25/54`), averaging `+33.98%`. The geometric mean of `13%` and `25%` is `18.03%`. The mean of the three non-osmosis differences (`13%`, `16%`, `18%`) is `15.67%`. The arithmetic explanation consistent with the surrounding sentence (`"only 3% in terms of both ... (76% compared with 73%) and ... (14% compared with 17%)"`) is a single transcription or calculation slip in that subgroup mean (for instance, miscomputing `(13 + 25) / 2` or reusing an intermediate value that happened to yield `17 - 14 = 3%`).
4. **Could integer rounding explain `14%`?** Even taking extreme rounding bounds of `+-0.5` percentage points on each of the four underlying bar means, the chemical bonds difference lies in `[12.0%, 14.0%]` and the osmosis difference lies in `[24.0%, 26.0%]`, restricting their mean strictly to `[18.0%, 20.0%]`.

## Limitations & Scope of Verdict

This audit verified internal arithmetic conservation, Figure 1 bar geometry, and text integrity using the canonical JATS XML, Figure 1–3 JPEGs, and the four-page supplemental PDF (`JMBE-16-21-s001.pdf`, which contains example assessment questions and the 16-item SALG questionnaire). Raw student-level exam scores, item-level standard deviations, and individual Likert response counts were not deposited, preventing independent recomputation of the Kruskal-Wallis test statistics, SEM error bars in Figure 1, or exact Kruskal-Wallis `p`-values (`0.051` and `0.054`) in Figure 2. All verified values outside the `14%` Discussion figure—including the `18%` overall gain, the `17%` unaffiliated subgroup gain, the `76%` vs `73%` mean case-study scores, Table 1 percentages, Figure 1 bar heights, and Figure 3's `R^2 = 0.80946`—reproduced cleanly.

# Audit Report: A course-based research experience: how benefits change with increased investment in instructional time

- Work ID: `educ-pmc3940452`
- Track: `education-policy`
- DOI: `10.1187/cbe-13-08-0152`
- PMCID: `PMC3940452`
- Journal: CBE life sciences education (2014)

## Target Work & Canonical Source Anchors

- `pmc_pmc3940452` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=3940452&retmode=xml` (SHA-256: `67869209dc8ad2a33a3619bc7af4345f73c6f61d91960c79ea1553a30aea646a`)

Shaffer et al. (2014) evaluated undergraduate learning and attitudinal outcomes across the Genomics Education Partnership (GEP), a consortium of approximately 100 institutions where students annotate *Drosophila* genomic regions in academic-year courses. During 2010–2011 and 2011–2012, roughly 2,000 students at 57 participating institutions were eligible for assessment. The authors collected 751 postcourse learning surveys modeled on the Survey of Undergraduate Research Experiences (SURE), 1,026 precourse knowledge quizzes, 748 postcourse knowledge quizzes, 394 matched pre/post quiz pairs, and 473 alumni survey responses (out of 1,645 eligible alumni from 41 institutions). According to the JATS editorial metadata, the manuscript was received on 2013-08-21, revised on 2013-10-21, accepted on 2013-10-30 (a 70-day turnaround), and published in 2014 under handling editor Diane K. O'Dowd. All primary claims audited here derive directly from the canonical PMC JATS XML source (`pmc_pmc3940452`), supplemented by inspection of the published supplemental PDF (`CombinedSupMats1.pdf`) and figure images for falsification checks.

## Audited Claims & Verbatim Quotes

Five deterministic checks were anchored to verbatim text in `pmc_pmc3940452`:

1. **Figure 3 GEP Knowledge Quiz Observations & Independent-Groups *t*-Test (`gep_quiz_independent_t_df_mismatch`)**:
   > "students who participated in annotation and by a comparison group over 2010-2011 and 2011-2012. The GEP pretest data include 1026 observations; the GEP posttest data include 748 observations. The increase in scores was evaluated in two"
   > "include 748 observations. The increase in scores was evaluated in two ways: first, with an independent-groups t test ( t = 26.1, df = 1836, p <0.05), and second, with a paired t test for matched data ( t = 21.9,"
   Methods corroborates the identical sample counts:
   > "of ∼2000 students eligible to participate, 751 postcourse learning surveys were collected; 1026 students took the precourse knowledge quizzes, and 748 took the postcourse knowledge quizzes. Students from 57 schools contributed to this"

2. **Figure 3 Matched Paired *t*-Test (`gep_quiz_paired_t_clean`)**:
   > "first, with an independent-groups t test ( t = 26.1, df = 1836, p <0.05), and second, with a paired t test for matched data ( t = 21.9, df = 393, p <0.05). The comparison pretest data include 133 observations, while"
   > "pretest, the posttest, or using faulty or no identification yielded a matched data set of 394 sets of quizzes. To avoid the possibility that any improvement from pre- to postcourse scores was due to student"

3. **Figure 7 Instructional-Time Quartile One-Way ANOVA (`sure_quartile_anova_clean`)**:
   > "There was a significant difference in average learning gains across quartile groups ( F = 11.9, df = 3, 374, p < 0.05). Pairwise contrasts indicate a significant difference between Q2 and"
   > "each quartile group are shown above. The number of student respondents in each quartile is: Q1: 58; Q2: 139; Q3: 65; Q4: 116. (Respondents tallied here are only those who answered all 20 questions"

4. **Knowledge Quiz Internal Consistency (`quiz_cronbach_alpha_clean`)**:
   > "from non-GEP students. The error bars represent two SEM. Cronbach's alpha statistic averaged 0.84 for these quizzes in 2011-2012. Figure 4. Self-reported student learning gains using the SURE"
   > "We assessed knowledge gains of GEP students involved in annotation using a quiz composed of 20 multiple-choice questions. Quiz questions, written by the GEP faculty, were designed to test both conceptual knowledge"

5. **Full-Text Conversational LLM Residue Check (`llm_prompt_residue_clean`)**:
   Anchored to the canonical JATS XML abstract and full body text (`pmc_pmc3940452`).

## Deterministic Forensic Verification

- **`gep_quiz_independent_t_df_mismatch` (`nhst` -> `DF_SAMPLE_SIZE_MISMATCH`)**:
  Under a two-group independent-samples Student's *t*-test comparing `n1 = 1,026` GEP pretest observations and `n2 = 748` GEP posttest observations, the combined sample is `N = 1,026 + 748 = 1,774`. Expected degrees of freedom equal `N - 2 = 1,772`. The caption reports `t = 26.1, df = 1836, p < 0.05`. Reported `df = 1,836` implies `N = 1,838`, an excess of 64 observations (`implied_undeclared_df_delta = -64.0`). Recomputed two-tailed `p` is effectively zero (`< 1e-120`) at both `df = 1,836` and `df = 1,772`, so the `< 0.05` decision threshold is preserved.

- **`gep_quiz_paired_t_clean` (`nhst` -> `REPRODUCED_CLEAN`)**:
  For the `394` matched pre/post quiz pairs reported in Data Collection and Analysis, expected degrees of freedom are `394 - 1 = 393`, matching `df = 393` exactly. At `t = 21.9`, the exact two-tailed *p*-value is below `1e-69`, consistent with `p < 0.05`.

- **`sure_quartile_anova_clean` (`nhst` -> `REPRODUCED_CLEAN`)**:
  Summing respondents across the four instructional-time quartiles (`58 + 139 + 65 + 116`) yields `N = 378`. For `k = 4` groups, expected degrees of freedom are `df1 = 4 - 1 = 3` and `df2 = 378 - 4 = 374`, matching `df = 3, 374` exactly. Recomputed `p` for `F(3, 374) = 11.9` is `1.8e-7`, consistent with `p < 0.05`.

- **`quiz_cronbach_alpha_clean` (`clinical_psych_algebra` -> `REPRODUCED_CLEAN`)**:
  For a `k = 20`-item knowledge quiz, the reported average Cronbach's alpha of `0.84` satisfies `alpha <= 1.0` and implies an average inter-item correlation of `0.208` via the Spearman-Brown relation.

- **`llm_prompt_residue_clean` (`llm_and_reference_forensics` -> `REPRODUCED_CLEAN`)**:
  Scanning the full JATS XML body returned zero unquoted conversational LLM assistant prompt or refusal artifacts.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

To reproduce the reported `df = 1,836` in an independent-groups Student's *t*-test (`df = N - 2`), the underlying pooled sample would require `1,838` quiz observations rather than the `1,774` observations reported in both Methods and Figure 3 (`1,026 + 748`). Conversely, if the test analyzed exactly the stated `1,774` GEP observations, the degrees of freedom would be `1,772` under equal-variance Student's *t*, or strictly at most `1,772` under Welch-Satterthwaite unequal-variance adjustment (which satisfies `min(n1 - 1, n2 - 1) <= df_welch <= n1 + n2 - 2`, i.e., `747 <= df_welch <= 1,772`).

Sensitivity analysis confirms that the substantive conclusion of Figure 3 does not depend on the 64-observation discrepancy. At `t = 26.1`, the two-tailed *p*-value is `1.1e-128` at `df = 1,836` and `1.4e-127` at `df = 1,772` (and `3.9e-106` even at the Welch lower bound `df = 747`). Separately, we verified the Table S2 alumni summary averages cited in Section 14 (`4.02, 3.62, 3.30, 3.03`): unweighted arithmetic means of all 15 rows in Table S2 equal `4.0153`, `3.6153`, `3.2987`, and `3.0300`, reproducing all four reported averages to two decimals.

## Falsification Checks & Alternative Explanations

Several benign explanations for `df = 1,836` were tested and excluded:

1. **Welch-Satterthwaite unequal-variance adjustment**: Because Welch's approximation only lowers effective degrees of freedom relative to `n1 + n2 - 2`, it cannot turn `1,772` into `1,836`.
2. **Inclusion of the non-GEP comparison group**: Figure 3 reports `133` comparison pretest and `87` comparison posttest observations. Adding `133`, `87`, or `220` to `1,774` produces total counts of `1,907` (`df = 1,905`), `1,861` (`df = 1,859`), or `1,994` (`df = 1,992`), none matching `1,836`.
3. **Undeclared exclusions or extra observations in the supplement**: Supplemental Figure S1 repeats the exact same `1,026` pretest count and splits the posttest into `87` ("AnnoFinish") and `661` ("No Finishing"), which sums to `748`. Neither the main text nor the 82-page supplemental PDF identifies an additional `64` quiz records.
4. **Clerical or transcription error**: A single-digit typographical or transcription error when transferring SPSS output (such as `1736` vs. `1836` or `1772` vs. `1836`) remains a plausible benign origin for the `1,836` figure, though `1736` would itself imply `36` fewer observations than `1,774`. Because the audit relies solely on published text, a clerical transcription error cannot be distinguished from `64` undeclared records without raw quiz spreadsheets.

## Limitations & Scope of Verdict

This audit evaluates internal mathematical and structural consistency across the published JATS XML article (`PMC3940452`), its embedded tables and figure captions, and the public supplemental PDF (`CombinedSupMats1.pdf`). Raw student-level quiz responses, learning survey microdata, SPSS analysis scripts, and per-item standard deviations were not deposited with the article. Consequently, subgroup sample sizes for Table S2, item-level quiz variances, and exact error-bar calculations in Figure 3 could not be re-executed from primary data. Automated reference DOI integrity screening in precheck was also rate-limited (`HTTP 429`) and not part of the sealed check array. The confirmed finding is narrowly scoped to the 64-observation discrepancy between `df = 1,836` and the stated `1,026` pretest plus `748` posttest observations in Figure 3; all other tested NHST statistics, psychometric bounds, and text checks reproduced cleanly, and the substantive *p* < 0.05 conclusion of the knowledge quiz comparison is unchanged.

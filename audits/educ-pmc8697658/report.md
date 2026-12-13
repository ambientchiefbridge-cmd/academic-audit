# Audit Report: Fear of Negative Evaluation and Student Anxiety in Community College Active-Learning Science Courses

- Work ID: `educ-pmc8697658`
- Track: `education-policy`
- DOI: `10.1187/cbe.19-09-0186`
- PMCID: `PMC8697658`
- Journal: CBE life sciences education

## Target Work & Canonical Source Anchors

- `pmc_pmc8697658` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8697658&retmode=xml` (SHA-256: `2c8c7ed81dbfa60e9e3858e2895a6f716240e4d84562d6a926f6651cb8a4492c`)

Downing et al. (2020) conducted a qualitative semi-structured interview study of 29 community college students enrolled in active-learning biology courses across nine community colleges in a southwestern U.S. district during Spring 2019. Six instructors responded to department-chair recruitment emails and invited students in their courses for extra credit; one researcher (V.R.D.) interviewed all 29 volunteers over Skype (mean duration 35 minutes, range 20 to 45 minutes). Prior to the interview, participants completed a demographic questionnaire and the seven-item Generalized Anxiety Disorder scale (GAD-7) to contextualize baseline trait anxiety. Four authors reviewed transcripts, two authors (K.M.C. and V.R.D.) independently coded all 29 interviews after reaching thematic saturation at the 17th interview, and disagreements were resolved to consensus. The study was approved by the Maricopa Community Colleges IRB (#2018-10-661) and the Arizona State University IRB (#8980), received funding from an NSF Graduate Research Fellowship (DGE-1311230) and a Howard Hughes Medical Institute Inclusive Excellence grant, and underwent peer review from September 25, 2019 through acceptance on March 30, 2020 (187 days) under Monitoring Editor John Coley. In addition to the JATS XML source, the PMC S3 supplement (`cbe-19-ar20-s001.pdf`, SHA-256: `a4c81a01c725058ff507d89536c287264c95c86dcc02a01c310d43f05f18aa22`) was retrieved into the local cache to cross-verify individual participant rows (Table S1) and college attendance shares (Table S2).

## Audited Claims & Verbatim Quotes

All core demographic, clinical-screening, editorial, and text claims were anchored directly against `pmc_pmc8697658`:

> "All students who wished to participate in the study signed up for an interview time, and we conducted interviews with 29 students who had attended community college classes at nine different institutions." (Methods)

> "Categorizing students’ day-to-day anxiety levels using the GAD-7 scale ( Spitzer et al. , 2006 ), we found that 38% of students identified with experiencing minimal anxiety (GAD-7 score <5), 34% identified with experiencing mild anxiety (GAD-7 score 5–9), and 28% reported experiencing moderate anxiety (GAD-7 score 10–14)." (Results and Discussion)

> "TABLE 1. Summary of community college student participant demographics Demographics All students n = 29, %( n ) Gender Female 76 (22) Male 24 (7) Decline to state 0 (0) Race/ethnicity American Indian or Alaska Native 3 (1) Asian/Pacific Islander 7 (2) Black/African American 7 (2) Hispanic/Latinx 31 (9) White/Caucasian 45 (13) Multiple races 3 (1) Decline to state 3 (1) ... Hours worked per week Do not work 31 (9) 1-20 hours 21 (6) 21-40 hours 31 (9) 40+ hours 17 (5) Decline to state 0 (0) ... GAD-7 score Minimal (GAD-7 score of <5) 38 (11) Mild (GAD-7 score of 6-9) 34 (10) Moderate (GAD-7 score of 10-14) 28 (8)" (Table 1)

> "Coley John Monitoring Editor" and "25 9 2019 10 2 2020 30 3 2020 01 06 2020" (Article Front Matter)

## Deterministic Forensic Verification

Six deterministic kernel checks were executed against the canonical JATS XML record, and all six passed with zero discrepancies:

1. `check_1` (`supplement_conservation`, mode `denominator_conservation`): Tested the Table 1 GAD-7 severity partition `[11, 10, 8]` against `main_text_n = 29` and `declared_missing_or_excluded = 0`. Recomputed sum = `29`, unexplained gap = `0`. Exact percentages are `11/29 = 37.93%` (reported `38%`), `10/29 = 34.48%` (reported `34%`), and `8/29 = 27.59%` (reported `28%`).
2. `check_2` (`supplement_conservation`, mode `denominator_conservation`): Tested the Table 1 race/ethnicity partition `[1, 2, 2, 9, 13, 1, 1]` against `main_text_n = 29`. Recomputed sum = `29`, unexplained gap = `0`.
3. `check_3` (`supplement_conservation`, mode `denominator_conservation`): Tested the Table 1 weekly work-hours partition `[9, 6, 9, 5, 0]` against `main_text_n = 29`. Recomputed sum = `29`, unexplained gap = `0`, and the subgroup working more than 20 hours per week (`9 + 5 = 14`, `14/29 = 48.28%`) matches the `48%` reported in the Results prose.
4. `check_4` (`editorial_and_cartel_forensics`, mode `review_timeline_impossibility`): Verified monotonic chronological order across `received_date = 2019-09-25`, `revised_date = 2020-02-10`, `accepted_date = 2020-03-30`, and `published_date = 2020-06-01`, yielding a `187`-day review turnaround with zero anomalies.
5. `check_5` (`editorial_and_cartel_forensics`, mode `editor_or_reviewer_citation_stuffing`): Screened all `122` parsed entries in `<ref-list>` against Monitoring Editor `John Coley`. Zero references (`0/122`, `0.0%`) included Coley as an author.
6. `check_6` (`llm_and_reference_forensics`, mode `llm_prompt_residue`): Scanned the full JATS XML text outside quotation marks for conversational AI assistant boilerplate or refusal patterns. Returned `0` pattern matches.

Supplemental manual cross-checks outside the base kernel also corroborated internal consistency: all 29 individual rows in Supplemental Table S1 match the Table 1 category counts (Female `22`, Male `7`; White `13`, Hispanic/Latino `9`, Asian/Pacific Islander `2`, Black/African American `2`, American Indian/Alaskan Native `1`, Biracial `1`, Decline to state `1`; First-generation `12`, Non-first-generation `16`, Decline to state `1`; Minimal `11`, Mild `10`, Moderate `8`), all 17 student pseudonyms quoted in the body text appear in Table S1, all five non-zero percentages in Table S2 (`44.8%`, `3.4%`, `6.9%`, `17.2%`, `13.8%`) match exact `k/29` ratios, and all `40` explicit reference DOIs resolved cleanly in OpenAlex with `0` retractions.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Because this study is a qualitative interview investigation without inferential hypothesis tests, correlation matrices, or continuous subgroup means and standard deviations, the primary quantitative integrity surface is sample-size conservation across demographic tables, text percentages, and supplemental participant listings. For `n = 29`, every single-digit or two-digit rounded percentage obeys a strict `1/29 = 3.448%` quantum. Under nearest-integer rounding, Table 1 race/ethnicity percentages sum to `3 + 7 + 7 + 31 + 45 + 3 + 3 = 99%` rather than `100%` because four counts (`1, 1, 1, 13`) round downward from `.45%` or `.83%`, while only three counts (`2, 2, 9`) round upward or nearly unchanged. Similarly, college-generation percentages sum to `41 + 55 + 3 = 99%` because all three exact percentages (`41.38%`, `55.17%`, `3.45%`) round downward. Sensitivity checks confirm that changing any single participant count by `±1` would alter the subgroup sum away from `29` and shift the rounded percentage by `3` or `4` percentage points, immediately violating conservation.

## Falsification Checks & Alternative Explanations

Three minor presentation details in Table 1 and the supplement were evaluated as candidate discrepancies and ruled out as benign formatting or rounding artifacts:

1. **Table 1 GAD-7 Mild score range (`6–9` vs. `5–9`)**: Table 1 prints `Mild (GAD-7 score of 6-9)` whereas the Results text (`GAD-7 score 5–9`) and Supplemental Material page 5 (`5–9: Mild generalized anxiety`) give the standard Spitzer et al. (2006) cutoff. Inspection of the 29 individual participant scores in Table S1 shows that the lowest Mild score in the cohort was `6` (no student scored `5`), while the highest Minimal score was `4`. Thus, the Table 1 label reflects the observed sample range rather than misclassified participants, leaving `11`, `10`, and `8` unchanged.
2. **Blank "Decline to state" cell under Intention to transfer**: Table 1 omits `0 (0)` in the `Decline to state` cell for `Intention to transfer`. Because `Yes = 23` and `No = 6` already sum to `29`, the blank cell represents zero respondents rather than missing data.
3. **Table S2 institution attendance counts summing to `32` across `29` students**: Table S2 percentages (`44.8%`, `3.4%`, `6.9%`, `17.2%`, `13.8%`) sum to `110.2%` (`32` total enrollments across nine colleges), which is explicitly explained by the Table S2 footnote noting that students attended more than one community college.

## Limitations & Scope of Verdict

This audit establishes full numerical conservation, timeline plausibility, reference integrity, and absence of AI boilerplate across the published JATS XML (`pmc_pmc8697658`) and cached supplemental tables (`cbe-19-ar20-s001.pdf`). Because raw interview audio transcripts, anonymized interview text, and IRB correspondence files are not publicly deposited, qualitative coding reliability and transcript-to-quote fidelity beyond pseudonym cross-referencing cannot be independently re-executed. Within the verifiable public record, all audited claims and counts reproduce cleanly with zero confirmed defects.

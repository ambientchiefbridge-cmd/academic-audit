# Audit Report: Artificial intelligence (AI) -integrated educational applications and college students' creativity and academic emotions: students and teachers' perceptions and attitudes

- Work ID: `educ-pmc11403842`
- Track: `education-policy`
- DOI: `10.1186/s40359-024-01979-0`
- PMCID: `PMC11403842`
- Journal: BMC psychology

## Target Work & Canonical Source Anchors

- `pmc_pmc11403842` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=11403842&retmode=xml` (SHA-256: `ff8f8cc99b0a90add73ed32b02d5cc165ee5045f2071219210bb288bbbba1757`)

The target article by Haozhuo Lin and Qiu Chen (*BMC Psychology*, 2024; 12:487) reports a two-phase mixed-methods investigation conducted at Wenzhou University examining student and faculty perceptions of AI-integrated educational applications. Publisher JATS metadata records receipt on 2024-05-20, acceptance on 2024-09-03, and electronic publication on 2024-09-16 (106 days from submission to acceptance). In the qualitative phase, the authors report semi-structured interviews with 23 informants (15 students and 8 teachers) selected via theoretical sampling until data saturation (`Par38`). In the quantitative phase, the authors administered a 14-item, two-factor Likert survey (scale 1 to 5, seven Constraints items and seven Merits items) and summarized category percentages separately for teachers in Table 1 and students in Table 2 (`Par47`–`Par50`, `Par96`–`Par106`). No inferential test statistics (`t`, `F`, `chi2`), raw counts, means, or standard deviations appear in the published article or its electronic supplementary file (`40359_2024_1979_MOESM1_ESM.docx`).

## Audited Claims & Verbatim Quotes

All kernel checks anchor verbatim to the canonical JATS XML (`pmc_pmc11403842`):

1. **Quantitative sample definition (`Par47`, `.//sec[@id='Sec5']`)**:
   > "teachers’ and students’ attitudes towards AI applications in education. The sample consisted of 120 undergraduate students and 30 teachers. Participants were selected using a convenience sampling method, ensuring a diverse representation"
2. **Abstract quantitative sample statement (`Par3`, `.//abstract`)**:
   > "comprehensive insights into their experiences and perceptions. A scale was developed, validated, and administered to 120 students and faculty in the quantitative phase. Descriptive statistics was used to analyze the data. Findings The"
3. **Percentage summary definition (`Par96`, `.//sec[@id='Sec31']`)**:
   > "education, we used descriptive statistics to summarize their responses to the statements provided. Tables 1 and 2 include the percentage of respondents in each category of agreement (Strongly Disagree, Disagree, Neutral, Agree,"
4. **Table 1 teacher percentages, Constraints items (`.//table-wrap[@id='Tab1']`)**:
   > "Disagree (%) Neutral (%) Agree (%) Strongly Agree (%) Creativity Constraints 10 20 30 25 15 Emotional Disengagement 5 15 25 35 20 Performance Anxiety 15 25 20 25 15 Technical Frustration 10 20 30 25 15 Over-reliance"
5. **Table 1 teacher percentages, Merits items (`.//table-wrap[@id='Tab1']`)**:
   > "Engagement 10 15 25 30 20 Personalized Feedback 5 10 20 35 30 Emotional Support 15 20 25 25 15 Collaborative Creativity 5 10 25 35 25 Accessible Learning Resources 5 10 20 35 30 Enhanced Academic Emotions 10 15 25 30 20"
6. **Table 2 student percentages (`.//table-wrap[@id='Tab2']`)**:
   > "Disagree (%) Neutral (%) Agree (%) Strongly Agree (%) Creativity Constraints 15 25 20 25 15 Emotional Disengagement 10 20 20 35 15 Performance Anxiety 20 25 15 20 20 Technical Frustration 15 20 25 25 15 Over-reliance"
7. **Qualitative participant count (`Par38`, `.//sec[@id='Sec5']`) vs. quoted informant ID (`Par66`, `.//sec[@id='Sec12']`)**:
   > "pertinent to the research questions. A total of 23 participants were included in the study, comprising 15 students and eight teachers."
   > "Teacher 9: “There’s a danger that students may become too dependent on AI, which can hinder their ability"
8. **Scale reliability (`Par48`, `.//sec[@id='Sec5']`)**:
   > "construct validity. The reliability of the scale was estimated using Cronbach’s alpha. The internal consistency of the factors of the scale were 0.85 and 0.89, respectively, and the reliability of the total scale was"
9. **Limitations contradiction (`Par125`, `.//sec[@id='Sec33']`)**:
   > "merits and rich data, this study has some limitations which need to be mentioned. Firstly, the exclusive use of interviews for data collection limits the breadth of perspectives gathered."

## Deterministic Forensic Verification

Six deterministic checks were executed against `pmc_pmc11403842`:

1. **`chk_tab1_teachers_challenges_n30_impossibility` (`contingency` -> `CONTINGENCY_MARGIN_IMPOSSIBILITY`)**: Under the stated teacher sample size `N = 30`, one respondent represents `3.3333%`. All integer counts `k` in `{0, ..., 30}` round to percentages in `{0, 3, 7, 10, 13, 17, 20, 23, 27, 30, 33, 37, 40, ...}` under half-up, half-even, floor, and ceiling rounding. In Table 1 Row 2 (*Emotional Disengagement*: `5%, 15%, 25%, 35%, 20%`), four of five cells require half-integer counts (`1.5`, `4.5`, `7.5`, and `10.5` out of `30`). Testing both bracketing integer counts `(1, 2)` against `5%`, `(4, 5)` against `15%`, `(7, 8)` against `25%`, and `(10, 11)` against `35%` at `denominator = 30` and `decimals = 0` yields eight `percentage_mismatch` failures (`3.33%`, `6.67%`, `13.33%`, `16.67%`, `23.33%`, `26.67%`, `33.33%`, `36.67%`).
2. **`chk_tab1_teachers_merits_n30_impossibility` (`contingency` -> `CONTINGENCY_MARGIN_IMPOSSIBILITY`)**: Testing the Merits half of Table 1 (*Collaborative Creativity*: `5%, 10%, 25%, 35%, 25%`) against `N = 30` yields six `percentage_mismatch` failures across bracketing integers `(1, 2)`, `(7, 8)`, and `(10, 11)`. Across all 14 rows (70 cells) of Table 1, **37 of 70 cells** spanning **13 of 14 items** take values (`5%, 15%, 25%, 35%`) that cannot arise from any integer count out of `30`.
3. **`chk_tab2_students_n120_clean` (`contingency` -> `REPRODUCED_CLEAN`)**: For the stated student sample `N = 120`, `5%` equals `6` respondents exactly. Rows 1 and 2 of Table 2 (`[15, 25, 20, 25, 15]` and `[10, 20, 20, 35, 15]`) correspond to integer counts `[18, 30, 24, 30, 18]` and `[12, 24, 24, 42, 18]`, each summing to `120` with zero rounding residual.
4. **`chk_cronbach_alpha_bounds` (`clinical_psych_algebra` -> `REPRODUCED_CLEAN`)**: The stated 14-item total Cronbach's alpha (`0.90` in `Par48`) satisfies the mathematical upper bound `alpha <= 1.0`.
5. **`chk_review_timeline` (`editorial_and_cartel_forensics` -> `REPRODUCED_CLEAN`)**: The 106-day submission-to-acceptance span (`2024-05-20` to `2024-09-03`, published `2024-09-16`) exhibits no inverted dates or 0–2 day acceptance flags.
6. **`chk_llm_residue` (`llm_and_reference_forensics` -> `REPRODUCED_CLEAN`)**: Full-text JATS XML screening detected zero unedited conversational AI prompt or refusal boilerplate strings outside quotation marks.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Every percentage across all 140 cells of Tables 1 and 2 is an exact multiple of `5%`, and every row sums to `100%`. At `N = 30`, the closest integer partition for *Emotional Disengagement* `[2, 4, 7, 11, 6]` produces `[7%, 13%, 23%, 37%, 20%]` rather than `[5%, 15%, 25%, 35%, 20%]` (minimum absolute cell deviation `1.67` percentage points per impossible cell). Exhaustively testing every integer denominator `n` in `{1, ..., 30}` shows that `n = 20` is the unique denominator `<= 30` capable of generating all 13 non-trivial rows in Table 1 (`1/20 = 5%`, `3/20 = 15%`, `5/20 = 25%`, `7/20 = 35%`). Yet `n = 20` requires an undocumented `33.3%` loss from the `30` teachers stated in `Par47`. Notably, if the Abstract's `"120 students and faculty"` (`Par3`) meant `120` total participants rather than `120 + 30 = 150`, a `100 + 20` split would align with a `5%` grid but contradicts `Par47` (`"120 undergraduate students and 30 teachers"`). Meanwhile, in Table 2 at `N = 120`, exact multiples of `5%` require every single one of the 70 student cells across 14 items to be an exact multiple of `6`. Four pairs of Table 1 rows are also identical cell-for-cell: *Creativity Constraints* and *Technical Frustration* (`[10, 20, 30, 25, 15]`), *Emotional Disengagement* and *Over-reliance on AI* (`[5, 15, 25, 35, 20]`), *Increased Engagement* and *Enhanced Academic Emotions* (`[10, 15, 25, 30, 20]`), and *Personalized Feedback* and *Accessible Learning Resources* (`[5, 10, 20, 35, 30]`), while *Emotional Support* and *Enhanced Academic Emotions* in Table 2 share `[10, 15, 25, 30, 20]`.

## Falsification Checks & Alternative Explanations

Several benign explanations were tested before confirming the Table 1 impossibility:

- **Alternative 1 (Non-standard rounding to 5% increments)**: Rounding `N = 30` percentages to the nearest multiple of `5%` can map `2/30 = 6.67%` to `5%`, `4/30 = 13.33%` to `15%`, `7/30 = 23.33%` to `25%`, and `11/30 = 36.67%` to `35%`, summing to `30`. However, Methods (`Par47`–`Par50`) and Results (`Par96`–`Par106`) contain zero disclosure of 5-percentage-point binning, and standard scientific tables report exact integers or decimals.
- **Alternative 2 (Missing data or item non-response)**: Table 1 and Table 2 carry no table footnotes and report zero item-level missingness (`N_eff < 30`). Even if `10` teachers skipped every item (`N_eff = 20`), an undocumented one-third attrition rate contradicts the stated sample of `30` teachers (`Par47`).
- **Alternative 3 (Simple typographical error in one cell)**: Because `37` of `70` cells across `13` of `14` rows fail `N = 30` integer rounding, a single isolated typo cannot account for the discrepancy.
- **Secondary textual contradictions**: Qualitative Methods states `15` students and `8` teachers (`23` total, saturation at `"the 8th teacher"`, `Par38`), yet Results quotes `"Teacher 9"` twice (`Par66`, `Par88`). Limitations (`Par125`) claims `"the exclusive use of interviews"` despite the quantitative survey. In addition, `Par48` reports factor Cronbach's alphas of `0.85` and `0.89`, whereas Supplementary Material 1 (`40359_2024_1979_MOESM1_ESM.docx`, Table 2) reports `0.91` and `0.89` for the same two 7-item factors (`Constraints` and `Merits`). Finally, several in-text citations do not match the reference titles printed in `<ref-list>`, such as citing Thelwall et al. (`[44]`, *"Sentiment in Twitter events"*) for a 4-year study of screen time in over 400 children (`Par33`), Ali & Choi (`[33]`, smart grids) for educational AI (`Par11`, `Par22`), and Koçak et al. (`[29]`, COVID-19 fear) for automated grading (`Par22`).

## Limitations & Scope of Verdict

This audit evaluates internal arithmetic and structural consistency within the canonical PMC JATS XML (`pmc_pmc11403842`) alongside inspection of the publisher-hosted supplementary `.docx` file (`40359_2024_1979_MOESM1_ESM.docx`). Respondent-level survey microdata and interview transcripts were not deposited; therefore, this audit cannot distinguish among undocumented 5-percentage-point rounding, an undisclosed `n = 20` teacher analytic subsample, or synthetic tabular construction, and it makes no inference regarding authorial intent. The confirmed verdict reflects the deterministic arithmetic impossibility of producing `5%`, `15%`, `25%`, and `35%` cells across `13` of `14` items in Table 1 from integer counts out of the stated `N = 30` teachers under standard integer rounding.

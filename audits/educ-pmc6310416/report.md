# Audit Report: The influence of active learning practices on student anxiety in large-enrollment college science classrooms

- Work ID: `educ-pmc6310416`
- Track: `education-policy`
- DOI: `10.1186/s40594-018-0123-6`
- PMCID: `PMC6310416`
- Journal: International journal of STEM education

## Target Work & Canonical Source Anchors

- `pmc_pmc6310416` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6310416&retmode=xml` (SHA-256: `45a4d89e48eb16337cf0424fcad3032a8d9a41bd64aeb2ad6f79f53523182bf0`)

Cooper, Downing, and Brownell (2018) conducted an exploratory semi-structured interview study of 52 undergraduate students recruited from large-enrollment active-learning biology courses (Introductory Biology and Upper-level Physiology) at a research-intensive university in the southwestern United States. From 1,086 students who expressed interest on a demographic survey, 52 students completed 30-to-60-minute interviews (mean length 45 minutes) and completed the Generalized Anxiety Disorder 7-item (GAD-7) scale, with one student declining the GAD-7. The manuscript was received on 2018-02-23, accepted on 2018-05-23, and published on 2018-06-12 in the International Journal of STEM Education. Its canonical full-text JATS XML contains three tables (Table 1 student-level profiles and response codes; Tables 2 and 3 qualitative factor summaries) and zero figures.

## Audited Claims & Verbatim Quotes

All numerical claims in the study appear as participant counts, GAD-7 classifications, and percentages summarizing Table 1 (`xpath: .//table-wrap[@id='Tab1']`) rather than inferential null-hypothesis significance tests.

- `Sec6` (sample size): "Fifty-two students signed up for and came to their interview. The researchers chose to analyze all 52 student interviews and, upon data analysis, were"
- `Sec6` (coding threshold): "The two researchers identified three practices—clicker questions, group work, and cold call/random call—that were mentioned by at least 50%"
- `Sec11` / `Sec12` (demographics): "Of the students interviewed, 76.9% identified as female, 21.2% identified as male and one student identified as non-binary. The majority of students (53.8%) identified as White, 28.8% identified as Hispanic, Latino/a, or Spanish, 9.6% identified as Black or African American, and 7.7% identified as Asian or as a Pacific Islander. Seventy-three percent of students identified as a continuing generation college student, and 26.9% of students identified as a first-generation college student."
- `Sec11` (GAD-7 tiers): "Seventeen percent of students reported minimal generalized anxiety (GAD-7 score < 5), 30.8% of students reported mild generalized anxiety (GAD-7 score 5-9), 28.8% of students reported moderate generalized anxiety (GAD-7 score 10-14), 21.2% reported severe generalized anxiety (GAD-7 score ≥ 15), and one student was unwilling to complete the Generalized Anxiety Disorder Scale."
- `Sec11` (clicker questions): "During the interviews, 26 students (50.0%) indicated that clickers influenced their anxiety in some way."
- `Sec11` (group work): "Of the students whom were interviewed, 36 students (69.2%) indicated that group work affected their anxiety in some way."
- `Sec11` (cold call / random call): "Thirty-two students (61.5%) mentioned cold call during their interview. Thirty-one students (59.6%) reported that cold call or random call increased their anxiety and one student (1.9%) said it did not affect their anxiety."

## Deterministic Forensic Verification

Three deterministic `contingency` checks in `proof.json` independently verified every row count, margin total, and reported percentage in Table 1 against the prose in `Sec11` and `Sec12`.

- `chk_table1_demographics` (`REPRODUCED_CLEAN`): Cross-tabulating the 52 student rows of Table 1 by gender and course level produces `[18, 22]` for female, `[0, 11]` for male, and `[0, 1]` for non-binary (`Other`), yielding exact row totals `[40, 11, 1]`, column totals `[18, 34]`, and subject count `N = 52`. All eight reported demographic percentages match `N = 52` under standard rounding: 40/52 = 76.92% (76.9%), 11/52 = 21.15% (21.2%), 28/52 = 53.85% (53.8%), 15/52 = 28.85% (28.8%), 5/52 = 9.62% (9.6%), 4/52 = 7.69% (7.7%), 38/52 = 73.08% (73%), and 14/52 = 26.92% (26.9%).
- `chk_table1_gad7_tiers` (`REPRODUCED_CLEAN`): Grouping Table 1 rows by GAD-7 tier and course level gives `[3, 6]` (Minimal = 9), `[5, 11]` (Mild = 16), `[5, 10]` (Moderate = 15), `[5, 6]` (Severe = 11), and `[0, 1]` (NA = 1, Owen). All margins sum to 52, and all four reported percentages match: 9/52 = 17.31% (17%), 16/52 = 30.77% (30.8%), 15/52 = 28.85% (28.8%), and 11/52 = 21.15% (21.2%).
- `chk_table1_active_learning_responses` (`REPRODUCED_CLEAN`): Counting the five response codes (`↑`, `↓`, `↑ ↓`, `X`, `–`) across all 52 rows yields `[15, 6, 5, 7, 19]` for clicker questions, `[16, 15, 5, 6, 10]` for group work, and `[31, 0, 0, 1, 20]` for cold call/random call, each summing to 52. Combining `↑`, `↓`, and `↑ ↓` reproduces 26/52 = 50.0% for clickers and 36/52 = 69.23% (69.2%) for group work; for cold call, `31 + 1 = 32` mentions gives 32/52 = 61.54% (61.5%), 31/52 = 59.62% (59.6%), and 1/52 = 1.92% (1.9%).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Because every summary percentage in Cooper et al. (2018) is derived from an explicit denominator of `N = 52`, each single-student shift changes a reported percentage by `100 / 52 = 1.923` percentage points, far exceeding the `0.05` percentage-point half-ULP tolerance of one-decimal reporting (or `0.5` percentage points for whole-number percentages). Under counterfactual sensitivity testing, removing the single non-responding GAD-7 participant (`Owen`, `N = 51` denominator) would shift Minimal to `9/51 = 17.6%`, Mild to `16/51 = 31.4%`, Moderate to `15/51 = 29.4%`, and Severe to `11/51 = 21.6%`, none of which match the published values (`17%`, `30.8%`, `28.8%`, `21.2%`). Thus the published text consistently uses the full `N = 52` cohort denominator across all demographic, GAD-7, and active-learning percentages.

## Falsification Checks & Alternative Explanations

We tested four potential sources of ambiguity or error before finalizing the clean verdict:

1. Ethnic label formatting in Table 1: Fourteen rows list `Hispanic/Latino/a` and one row (`Felicia`) lists `Hispanic/Latino`. Summing both labels yields `15/52 = 28.85%`, matching the prose `28.8%` (`Hispanic, Latino/a, or Spanish`); omitting `Felicia` would give `14/52 = 26.9%`, confirming the two strings belong to a single category.
2. Whole-number vs. one-decimal rounding: Two prose percentages (`17%` for Minimal GAD-7 and `73%` for continuing-generation students) omit a decimal place because they begin sentences as spelled-out numbers (`Seventeen percent`, `Seventy-three percent`), whereas `9/52 = 17.31%` and `38/52 = 73.08%` both round cleanly to `17` and `73` at zero decimals.
3. Affected vs. mentioned denominators in active-learning counts: For clicker questions (`26 affected + 7 no-effect X = 33 mentioned`) and group work (`36 affected + 6 no-effect X = 42 mentioned`), the text explicitly reports affected students (`50.0%` and `69.2%`) rather than total mentions (`63.5%` and `80.8%`), while for cold call it separately specifies total mentions (`32 = 61.5%`), increased anxiety (`31 = 59.6%`), and no effect (`1 = 1.9%`). Every count reconciles exactly with Table 1.
4. Individual GAD-7 rubric mapping: Every numeric GAD-7 score across all 51 respondents in Table 1 (`2` through `21`) was verified programmatically against Spitzer et al. (2006) cutoffs (`< 5` Minimal, `5–9` Mild, `10–14` Moderate, `>= 15` Severe) with zero misclassifications.

## Limitations & Scope of Verdict

This audit verified internal arithmetic conservation, percentage denominators, GAD-7 tier assignments, and Table 1-to-prose consistency within the canonical JATS XML of `PMC6310416`. Because the underlying interview transcripts are not publicly deposited due to participant confidentiality restrictions noted in the Availability of data and materials section, and because the study reports no inferential hypothesis tests (`nhst_scanned = 0`), regression models, or statistical figures (`figure_count = 0`), this clean verdict covers published tabular counts and descriptive percentages only and does not re-evaluate qualitative coding from raw audio or transcripts.

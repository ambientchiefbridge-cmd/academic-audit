# Audit Report: Combining peer discussion with instructor explanation increases student learning from in-class concept questions

- Work ID: `educ-pmc3046888`
- Track: `education-policy`
- DOI: `10.1187/cbe.10-08-0101`
- PMCID: `PMC3046888`
- Journal: CBE life sciences education

## Target Work & Canonical Source Anchors

This audit examines the 2011 article by Michelle K. Smith, William B. Wood, Kenneth Krauter, and Jennifer K. Knight in *CBE—Life Sciences Education* (Vol. 10, Issue 1, pp. 55–63), archived on PubMed Central as `PMC3046888`. The canonical source snapshot used here is the JATS full-text XML record retrieved from NCBI E-utilities:

- `pmc_pmc3046888` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=3046888&retmode=xml` (SHA-256: `93726ee65c474eb7fbcae179117c1ef903b3837511b05e3bd2c0a1b6119f737e`)

The study evaluates three clicker-question protocols across two undergraduate genetics courses at the University of Colorado, Boulder: a majors course in Fall 2008 (`N = 150` students completing at least one matched-pair set in each mode) and a nonmajors course in Fall 2009 (`N = 62` students). After answering an initial concept question (`Q1`) individually, students completed peer discussion with a revote (`Q1_ad`), instructor explanation, or peer discussion followed by instructor explanation (combination mode), and then answered a matched question (`Q2`) individually. Learning gain between `Q1` and `Q2` was quantified per student via normalized change `<c>` (Marx and Cummings, 2007). Five question pairs were removed for non-identical conceptual content (three majors, two nonmajors) alongside six questions exceeding 80% correct on `Q1`, leaving 32 question pairs (64 questions) analyzed in Table 4.

## Audited Claims & Verbatim Quotes

All checked claims were anchored directly against `pmc_pmc3046888` using `tools/desk.py quote`:

1. **Sample sizes (Methods, `.//body`)**: "raters concluded that Q2 was at a higher level than Q1. The data set included responses from 150 students in the majors class and 62 students in the nonmajors class. These students answered at least one complete set of questions in each of the different modes."
2. **Mean question counts per mode (Table 4, `.//table-wrap[@id='T4']`)**: "questions answered for each protocol mode Mode of discussing Q1 Majors Nonmajors Peer discussion 5.8 out of 7 N/A a Instructor explanation 5.3 out of 6 4.0 out of 5 Combination 4.0 out of 5 7.1 out of 9"
3. **End-of-course survey agreement (Discussion, `.//body`)**: "On end-of-course surveys in both courses ( n = 122 major respondents, n = 45 nonmajor respondents), students were asked to indicate agreement or disagreement with the following statement:" and "“Having a discussion with my neighbors prepares me to listen to the instructor's explanation.” Sixty-four percent of the majors and 84% of the nonmajors agreed, and when asked to explain why, several students described how peer discussion helps prepare"
4. **Peer-review dates and handling editor (`<article-meta>`)**: "80309; † Science Education Initiative, University of Colorado at Boulder, Boulder, CO 80309 Ebert-May Diane Monitoring Editor Address correspondence to: Michelle K. Smith ( micsmith@u.washington.edu" and "18 8 2010 01 12 2010 09 12 2010 01 03 2011 02 03 2011 30 10 2014".
5. **Introduction text for language-model screening (`.//body`)**: "INTRODUCTION Active-learning activities can significantly increase student learning in biology courses (Udovic et al. , 2002 ; Kitchen et al. , 2003 ; Knight and Wood, 2005 ;".

## Deterministic Forensic Verification

Six deterministic checks in `proof.json` were executed against the canonical XML record and passed with `REPRODUCED_CLEAN`:

1. **`chk-grim-majors-peer-questions` (`grim`)**: Tested the Table 4 majors peer-discussion mean of `5.8` questions answered out of `7` across `N = 150` students (`scale_min = 1`, `scale_max = 7`, `decimals = 1`). An integer sum of `870` produces `870 / 150 = 5.8000` with `min_abs_delta = 0.0`.
2. **`chk-grim-nonmajors-combo-questions` (`grim`)**: Tested the Table 4 nonmajors combination-mode mean of `7.1` questions answered out of `9` across `N = 62` students (`scale_min = 1`, `scale_max = 9`, `decimals = 1`). An integer sum of `440` produces `440 / 62 = 7.0968`, rounding to `7.1` (`min_abs_delta = 0.003226`).
3. **`chk-contingency-end-of-course-survey` (`contingency`)**: Verified the end-of-course survey margin counts and percentages (`n = 122` majors with `64%` agreement, `n = 45` nonmajors with `84%` agreement). Reconstructed integer counts `[[78, 44], [38, 7]]` yield `78 / 122 = 63.93%` (`64%`) and `38 / 45 = 84.44%` (`84%`) with exact row conservation.
4. **`chk-editorial-review-timeline` (`editorial_and_cartel_forensics`, `review_timeline_impossibility`)**: Checked JATS history dates (`received = 2010-08-18`, `revised = 2010-12-01`, `accepted = 2010-12-09`, `published = 2011-03-01`). All dates follow strict chronological order with a 113-day submission-to-acceptance interval.
5. **`chk-editorial-citation-concentration` (`editorial_and_cartel_forensics`, `editor_or_reviewer_citation_stuffing`)**: Checked all 23 bibliography entries (`B1`–`B23`) against handling editor Diane Ebert-May (`Ebert-May`). Zero references (`0.0%`) list the handling editor as an author.
6. **`chk-llm-prompt-residue` (`llm_and_reference_forensics`, `llm_prompt_residue`)**: Screened all extracted XML text nodes of `PMC3046888_fullText.xml`. Zero conversational language-model residue patterns appeared (`total_pattern_hits = 0`).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Beyond the six kernel checks in `proof.json`, manual cross-checks tested internal arithmetic across all six tables, text statistics, and figures:

- **Table 4 and question-pair conservation**: Remaining question-pair counts in Table 4 sum to `7 + 6 + 5 = 18` in the majors course and `5 + 9 = 14` in the nonmajors course, totaling `32` pairs (`64` individual questions), matching the Methods narrative (`32 question pairs`, `64 questions`). The remaining three Table 4 means (`5.3` of `6` and `4.0` of `5` for majors; `4.0` of `5` for nonmajors) equal exact integer sums `795 / 150`, `600 / 150`, and `248 / 62`.
- **Table 2 and Table 6 distributions**: Course grading weights in Table 2 sum to `100%` for both majors (`71 + 17 + 10 + 2`) and nonmajors (`61 + 11 + 12 + 5 + 11`). In Table 6, majors clicker-ability group shares (`18%`, `63%`, `19%`) correspond to integer counts `27`, `94`, and `29` out of `150`. For nonmajors (`N = 62`), counts `(12, 35, 15)` yield `(19.35%, 56.45%, 24.19%)`; under standard half-up rounding this gives `(19%, 56%, 24%)` (sum `99%`), whereas largest-remainder rounding to `100%` assigns the extra percentage point to the largest remainder (`0.45`), yielding the printed `(19%, 57%, 24%)`.
- **Bloom's taxonomy and figure consistency**: Rater match rates of `87%` and `81%` across `32` pairs correspond to `28 / 32 = 87.5%` (truncated to `87%`) and `26 / 32 = 81.25%` (`81%`), leaving `4 + 6 = 10` non-matching pair ratings, of which `60%` (`6 / 10`) rated `Q2` higher than `Q1`. Pixel measurement of Figure 4 bars (`40.9%` peer, `36.4%` instructor, `74.2%` combination for majors; `22.2%` instructor and `48.0%` combination for nonmajors) matches the Table 6-weighted subgroup averages visible in Figure 5 (`41.0%`, `36.7%`, `74.0%` for majors; `48.1%` nonmajors combination). All 10 DOI-bearing citations resolved in OpenAlex with matching authors and titles and zero retractions.

## Falsification Checks & Alternative Explanations

Before finalizing each clean verdict, alternative explanations were tested:

1. **Question-count denominator boundaries**: Every student in the dataset answered at least one complete pair in each mode, bounding per-student counts to `[1, K]` where `K` is the mode's total pairs in Table 4 (`5` to `9`). Adjacent integer sums (`869`/`871` around `870` for majors peer discussion; `439`/`441` around `440` for nonmajors combination) produce values separated from the reported means by at least `0.0067` and `0.0129`, confirming exact integer feasibility.
2. **Nonmajors Table 1 and Table 6 rounding**: Nonmajors grade percentages in Table 1 (`37% + 36% + 23% + 3% + 0% = 99%`) and Table 6 (`19%, 57%, 24%`) reflect routine integer percentage rounding on `N ~ 62` (or full class enrollment for demographics) rather than data errors.
3. **Missing test-statistic scalars**: The Results section reports `p > 0.05` (repeated-measures ANOVA and paired *t*-test on `Q1` baselines) and `p < 0.05` (dependent *t*-tests for `Q1` vs `Q1_ad` and `Q1` vs `Q2`) without printing exact `F`, `t`, or `df` scalars. Consequently, `nhst` recalculation is not applicable, and this absence is a reporting granularity limit rather than a numerical discrepancy.

## Limitations & Scope of Verdict

This audit verified internal arithmetic consistency, figure-to-text agreement, bibliography integrity, peer-review chronology, and text integrity using the canonical PMC JATS XML and PMC S3 figure files. Student-level clicker logs, per-question raw score sheets, and exact `F` and `t` test statistics were not archived with the article, so primary statistical tests (`repeated measures ANOVA` and `dependent t-tests`) and individual normalized change `<c>` distributions could not be independently recomputed from raw participant records. Within the scope of all observable published numbers, figures, and metadata, the record reproduces cleanly with zero confirmed discrepancies.

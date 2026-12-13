# Audit Report: Teaching the process of science: faculty perceptions and an effective methodology

- Work ID: `educ-pmc2995770`
- Track: `education-policy`
- DOI: `10.1187/cbe.10-01-0005`
- PMCID: `PMC2995770`
- Journal: CBE life sciences education (2010)

## Target Work & Canonical Source Anchors

Coil, Wenderoth, Cunningham, and Dirks (2010) report an online survey of 159 life science educators (154 faculty and 5 postdoctoral fellows; mean teaching experience 14 years) on teaching undergraduate science process skills, paired with pre-post assessments and satisfaction surveys from the Biology Fellows Program (BFP) at the University of Washington. Peer-review metadata in the JATS XML record lists receipt on 2010-01-22, revision and acceptance on 2010-07-14 (173-day turnaround), and handling editor Martha Grossel. Funding came from Howard Hughes Medical Institute Grant 52003841, with IRB approval from The Evergreen State College.

Canonical source anchors:

- `pmc_pmc2995770` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=2995770&retmode=xml` (SHA-256: `89694ec18504ce5522813cd7391ea49a232176b466a3a93fc19b339b8c676df8`).
- Companion PMC S3 media inspected locally in cache: Figure 1 (`cbe0041002860001.jpg`), Figure 2 (`cbe0041002860002.jpg`), Figure 4 (`cbe0041002860004.jpg`), Figure 5 (`cbe0041002860005.jpg`), Figure 8 (`cbe0041002860008.jpg`), Figure 9 (`cbe0041002860009.jpg`), and Supplemental Material A (`supp_9_4_524__1.pdf`, Faculty Survey).

## Audited Claims & Verbatim Quotes

Section 1 reports the faculty survey sample size, institutional breakdown, overall insufficient-time proportion, and institution-level comparisons:

> "We had 159 respondents, comprising 154 faculty and 5 postdoctoral fellows with teaching experience (all respondents will be referred to as faculty). On average, the respondents had been teaching for 14 years. Although half of respondents (51%) were from research 1 (R1) universities, others institutions were also represented: non-R1 (11%), liberal arts colleges (23%), and community colleges (14%)."

> "While the respondents overwhelmingly agreed it is important that undergraduate life science majors acquire science process skills throughout their education, 67% felt that they did not spend a sufficient amount of time teaching these skills (Figure 4)."

> "Whereas 50% of faculty from liberal arts colleges feel they spend enough time teaching science process skills and devote, on average, 43% of their time to teaching the process of science, only 23% of the community college faculty feel they spend enough time teaching skills and devote on average only 24% of their class time to development of science skills."

> "Figure 4. Percent faculty (N = 156) at different institutions who felt that the amount of time they spent teaching science process skills was NOT sufficient."

Supplemental Material A (`supp_9_4_524__1.pdf`, pages 5-6) preserves the survey instrument. Question 6 asks: "Do you feel that the amount of time you spend teaching science process skills is sufficient (Y/N)?" with two radio buttons ("Yes" and "No") marked "Required." Question 8 asks: "At what type of institution do you teach? (please choose the closest type)" with five required choices: R1 University, Non-R1 University, 4-Year Liberal Arts College, 2-Year Community College, and Research Institute.

Control claims audited from Sections 6 and 7:

> "Survey data across multiple deliveries of SI were averaged to create a composite score for each student (N = 39) at each of the four time points during their instruction. ... Understanding scores averaged 2.6 ± 0.1 (SEM) for students before answering the pretest questions."

> "The overwhelming majority (94%) perceived that they learned skills that will help them succeed in subsequent science classes (N = 104). Even more telling is the fact that 98% of BFP students would recommend this program to other incoming freshmen (N = 98)."

## Deterministic Forensic Verification

Two confirmed discrepancies and four clean controls were verified deterministically:

1. Subgroup weighted-mean conservation (`RATIO_CI_OR_SUBGROUP_ARITHMETIC_IMPOSSIBILITY`): The four institution shares in Section 1 (51%, 11%, 23%, and 14%) resolve to exact integer subgroup counts out of `N = 159`: `n_R1 = 81` (50.94%), `n_NonR1 = 17` (10.69%), `n_LAC = 36` (22.64%), and `n_CC = 22` (13.84%), summing to `156` (matching `N = 156` in Figures 1, 2, 4, and 5, with 3 respondents selecting Research Institute). Calibrating Figure 4 (`cbe0041002860004.jpg`, 0% tick at 112.5 px, 70% tick at 438.5 px, 4.65714 px per percentage point) yields bars at 429 px (67.96%, `55/81 = 67.90%`) for R1, 409 px (63.67%, `14/22 = 63.64%`) for Community College, 359 px (52.93%, `9/17 = 52.94%`) for Non-R1, and 346 px (50.14%, `18/36 = 50.00%`) for Liberal Arts. The pooled proportion saying time was not sufficient is `96 / 156 = 61.54%`, which is 5.46 percentage points below the reported `67%` (maximum rounding tolerance +-1.0 percentage point).

2. Figure 4 bar-geometry complement mismatch (`PLOT_GEOMETRY_STAT_MISMATCH`): Because Question 6 is a required binary Yes/No item, `%(NOT sufficient) = 100% - %(sufficient)`. For Liberal Arts College (`n = 36`), 50% sufficient implies 50% not sufficient, matching Figure 4 at 346.0 px (50.14%, delta 0.14 percentage points / 0.7 px, positive control). For Community College (`n = 22`), the prose claim that 23% felt time was sufficient implies 77.0% not sufficient (471.1 px, outside the 0-70% axis), contradicting Figure 4 at 409.0 px (63.67%, leaving 36.33% sufficient) by 13.33 percentage points (62.1 px vs. 4.0 px tolerance).

3. Clean controls (`REPRODUCED_CLEAN`): For Supplemental Instruction understanding scores (`N = 39`, 1-5 scale averaged across 7-8 topics), `mean = 2.6` and implied `SD = 0.62` (from `SEM = 0.1`) satisfy Bhatia-Davis bounds and yield an exact MILP witness (`sprite_milp`). Student satisfaction percentages of 94% (`98/104 = 94.23%`) and 98% (`96/98 = 97.96%`) conserve exact integer counts (`contingency`). JATS review chronology (received 2010-01-22, revised and accepted 2010-07-14, 173 days) shows no inversions (`editorial_and_cartel_forensics`). Full-text screening finds zero conversational AI residue (`llm_and_reference_forensics`), and all 14 cited DOIs resolve to non-retracted works in OpenAlex.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Integer subgroup sizes (`81, 17, 36, 22`) are overdetermined across Figures 1, 2, and 4: all 28 plotted bars align with integer numerators over those exact denominators within 0.3 percentage points (~1 px). Under those denominators, `96 / 156 = 61.54%` would require `105 / 156` (9 additional respondents) to reach 67%. Including the 3 omitted Research Institute respondents (`N = 159`) raises the theoretical ceiling only to `99 / 159 = 62.26%` if all three answered No. On the Community College item (`n = 22`), `14 / 22 = 63.64%` answering No requires `8 / 22 = 36.36%` answering Yes; reaching `23%` (`5 / 22`) would require `17 / 22 = 77.27%` answering No.

## Falsification Checks & Alternative Explanations

Four alternative explanations were tested and ruled out:

- Omitted Research Institute respondents: Adding `n = 3` back to `N = 156` bounds the `N = 159` insufficient-time rate between `96 / 159 = 60.38%` and `99 / 159 = 62.26%`, leaving at least a 4.74 percentage-point gap below `67%`.
- Non-response or neutral category on Question 6: Supplemental Material A shows Question 6 has only two choices ("Yes" and "No") and is marked "Required.", ruling out a neutral option or partial item skipping.
- Axis miscalibration in Figure 4: Independent tick spacing on `cbe0041002860004.jpg` is uniform at 46.5-47.0 px per 10 percentage points, and the Liberal Arts bar (`50.14%`) reproduces the text `50%` within 0.7 px.
- Weighted versus unweighted averaging: The unweighted mean of the four Figure 4 bars is `58.62%`, even further from `67%` than the sample-weighted `61.54%`.

## Limitations & Scope of Verdict

This audit relies on the canonical PMC JATS XML, companion figure images (`cbe0041002860001.jpg` through `0009.jpg`), Supplemental Material A (`supp_9_4_524__1.pdf`), and Supplemental Material B (`supp_9_4_524__2.pdf`). Raw respondent-level microdata from the 2010 faculty survey and raw student score files for Figures 8 and 9 were not deposited, so paired t-tests in Figures 8 and 9 could not be recomputed directly from individual scores, and Table 1 Likert means (`N = 159`, 1 decimal place) lack sufficient granularity for GRIM falsification. These findings document internal arithmetic and figure-to-text inconsistencies in Section 1 and Figure 4 without implying any cause beyond reporting or transcription discrepancy.

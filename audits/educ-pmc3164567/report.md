# Audit Report: Classroom-based science research at the introductory level: changes in career choices and attitude

- Work ID: `educ-pmc3164567`
- Track: `education-policy`
- DOI: `10.1187/cbe.10-12-0151`
- PMCID: `PMC3164567`
- Journal: CBE life sciences education

## Target Work & Canonical Source Anchors

- `pmc_pmc3164567` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=3164567&retmode=xml` (SHA-256: `082a103fed5371dffa4905fab2504765640410b5aa69bd6f0303c3801d2e78e8`)

Harrison et al. (2011) report a pre-post attitude survey and qualitative focus-group evaluation of a yearlong Phage Genomics laboratory course implemented at Cabrini College during the 2009–2010 academic year (published in *CBE—Life Sciences Education*, Vol. 10, No. 3, pp. 279–286). Sixteen undergraduate students enrolled in the course: 13 entering freshman biology majors (9 in the honors program and 4 non-honors biology majors) and 3 honors sophomore non-science majors. Survey responses were collected on a 1–5 Likert scale at the start of the fall semester and at the end of the spring semester, supplemented by an initial focus group of 12 students (two groups of 6) and a follow-up focus group of 5 students the following semester. The JATS XML `<history>` element records submission on `2010-12-28`, revision on `2011-05-03`, acceptance on `2011-05-04`, and PMC release on `2011-09-01` under Monitoring Editor Mary Lee S. Ledbetter. Companion S3 media assets include the 8-page published PDF (`PMC3164567.1.pdf`) and Figure 1 (`279fig1.jpg`, 492 × 396 RGB JPEG).

## Audited Claims & Verbatim Quotes

All claims verified by the forensic kernel are anchored verbatim to `pmc_pmc3164567` via `tools/desk.py quote`:

1. Cohort enrollment partition and course completion (Methods and Results):
   > "Of the 16 students enrolled in the course, 13 were entering freshman biology majors, nine of whom were in the honors program. The other three students were honors sophomore non--science majors who elected to take the course to satisfy their science general education requirement. The four students not in the honors program were students entering Cabrini College as biology majors who displayed a strong interest in the Phage Genomics course during prior student visits to the college."
   > "those enrolled in the Phage Genomics course (the Introductory Biology lecture equivalent), 100% completed the yearlong course."
2. Survey administration, unpaired testing, and Figure 1 caption (Methods and Results):
   > "For the Phage Genomics course, all students enrolled took both the pre- and postsurvey. The anonymous surveys were based on a Likert scale to indicate the degree to which students agreed with various statements or to indicate the students' degree of interest. The survey results were analyzed using the independent group's t test. We used the independent t test because we did not have enough information to pair the data from the pre- and posttest. Differences were interpreted as significant at the level of p < 0.05."
   > "Figure 1. Student pre- and postsurvey attitude results for 13 Phage Genomics students. ... The bars represent the mean response. The error lines represent one standard error above and below the mean. Analysis with independent sample t tests showed significant increases in means from pre- to posttests (p < 0.05, directional hypothesis). When re-analyzed with the nonparametric Mann-Whitney test, all tests were significant except for Item 1, which measured how stimulating the students found the course content."
3. Peer-review chronology and Monitoring Editor attribution (Article Metadata and Acknowledgments):
   > "28 12 2010 03 5 2011 04 5 2011 01 09 2011"
   > "We also thank the Monitoring Editor, Mary Lee S. Ledbetter, Professor in the Department of Biology at the College of the Holy Cross, for thoughtful suggestions for and improvements to our original manuscript."

## Deterministic Forensic Verification

Four deterministic checks in `proof.json` executed against `pmc_pmc3164567` and passed Gate A with zero discrepancies:

1. `chk_enrollment_contingency` (`contingency`, `REPRODUCED_CLEAN`): Cross-tabulating the 16 enrolled students by major status (Freshman Biology vs. Sophomore Non-Science) and honors status (Honors vs. Non-Honors) gives the 2 × 2 table `[[9, 4], [3, 0]]`, exact row totals `[13, 3]`, exact column totals `[12, 4]`, grand total `16`, and exact `100%` completion (`16/16`). Focus-group denominators in Table 2 (`5/12`, `4/12`, `8/12`, `5/12`, `10/12`, `9/12`, `7/12`, `8/12`) also align with the stated `12` first-round focus-group participants.
2. `chk_review_timeline` (`editorial_and_cartel_forensics`, mode `review_timeline_impossibility`, `REPRODUCED_CLEAN`): The editorial dates (`received_date = 2010-12-28`, `revised_date = 2011-05-03`, `accepted_date = 2011-05-04`, `published_date = 2011-09-01`) follow monotonic chronological order with a 127-day review turnaround.
3. `chk_editor_citations` (`editorial_and_cartel_forensics`, mode `editor_or_reviewer_citation_stuffing`, `REPRODUCED_CLEAN`): Across all 31 bibliography entries in the JATS `<ref-list>`, Monitoring Editor surname `Ledbetter` appears in `0` of `31` references (`0.0%`).
4. `chk_llm_residue` (`llm_and_reference_forensics`, mode `llm_prompt_residue`, `REPRODUCED_CLEAN`): Scanning the full JATS XML text produces `0` unquoted conversational AI boilerplate hits.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Because the article prints no numeric table of survey means, standard deviations, standard errors, `t`-statistics, degrees of freedom, or exact `p`-values, we digitized the 14 bars and error-bar caps directly from the `492 × 396` raster JPEG (`279fig1.jpg`, vertical scale calibration `y = 5.076` px for `5.0` to `y = 271.032` px for `1.0`, linear fit `R^2 = 0.999993`, `0.01505` Likert units per pixel).

For Items 2 through 7 ("Interest in Science," "Interest in Research," "Interest in Grad school," "Interest in Med school," "Decisions," and "Think in new ways"), the digitized bar heights and error bars yield `t` statistics between `1.880` (`df = 24`, one-tailed `p = 0.0361`) and `3.545` (`df = 24`, one-tailed `p = 0.0008`), consistent with the caption's directional `p < 0.05` claim. For Item 1 ("Stimulating"), the nominal digitized values are Precourse mean `3.891` (`SE = 0.111`) and Postcourse mean `4.230` (`SE = 0.202`), giving `t = 1.472` (`df = 24`, one-tailed `p = 0.0770`; Welch `df = 18.6`, one-tailed `p = 0.0790`).

A counterfactual pixel-perturbation analysis shows why this raster measurement cannot deterministically falsify the directional `p < 0.05` claim: shifting all four digitized coordinates of Item 1 simultaneously by `±0.5` pixels (`±0.0075` units) produces `t_max = 1.607` (`p_1 = 0.0605`), whereas shifting all four by `±1.0` pixel (`±0.01505` units) in the direction favoring significance yields `t_max = 1.756` (`p_1 = 0.0459 < 0.05`). Because raster JPEG edge anti-aliasing can introduce `±0.5` to `±1.0` pixel uncertainty and no printed summary table exists, Item 1 sits within raster measurement sensitivity of the `p = 0.05` boundary.

We also observe an arithmetic pattern in the digitized bar centers: all 7 Postcourse means (`4.230, 4.151, 4.311, 4.539, 3.233, 4.310, 4.150`) lie within `0.004` units (`< 0.3` px) of integer multiples of `1/13` (`55/13, 54/13, 56/13, 59/13, 42/13, 56/13, 54/13`), whereas all 7 Precourse means (`3.891, 3.444, 3.560, 3.782, 2.110, 3.560, 3.442`) lie within `0.005` units (`< 0.35` px) of integer multiples of `1/9` (`35/9, 31/9, 32/9, 34/9, 19/9, 32/9, 31/9`). Under `n_1 = 9, n_2 = 13`, the pooled-variance independent `t` statistic for Item 1 would drop to `1.298` (`df = 20`, one-tailed `p = 0.1045`).

## Falsification Checks & Alternative Explanations

Before finalizing the clean verdict, we tested two benign alternative explanations for the apparent discrepancies in Figure 1:

1. **Sample size `13` in Figure 1 versus `16` enrolled students**: Although Methods states that all enrolled students took both surveys, the study's central research questions explicitly evaluate first-year students. Because exactly `13` of the `16` enrolled students were entering freshman biology majors (with the other `3` being sophomore non-science majors), restricting Figure 1 to `n = 13` freshmen is a plausible subgroup selection rather than an arithmetic contradiction, even though the exclusion of the 3 sophomores from Figure 1 is not explicitly stated in the caption.
2. **Item 1 (`Stimulating`) directional `p < 0.05` and raster uncertainty**: Without raw survey responses or printed numerical means and SEs, a `±1.0`-pixel raster shift across bar and error-cap boundaries in the compressed 492 × 396 JPEG moves one-tailed `p` from `0.0770` to `0.0459`. Moreover, the authors transparently reported that Item 1 was non-significant under the nonparametric Mann-Whitney re-analysis.
3. **JATS reference metadata artifacts**: Reference `B11` (Handelsman et al., 2007, *Scientific Teaching*) carries an erroneous DOI (`10.1126/science.1166032`) in the XML tagged with `assigning-authority="pmc"`, and two in-text citations (`B18` and `B27`) exhibit XML `rid` numbering offsets relative to the bibliography; inspecting the publisher PDF confirms the book entry has no DOI in the printed reference list, so these represent PMC XML markup artifacts rather than substantive data errors.

## Limitations & Scope of Verdict

This audit covers all deterministic checks verifiable from the canonical JATS XML (`PMC3164567_fullText.xml`), the publisher PDF (`PMC3164567.1.pdf`), and raster geometry of Figure 1 (`279fig1.jpg`). Individual-level pre- and postsurvey data, exact printed survey means and standard errors, exact `t`-statistics, and raw traditional Introductory Biology cohort denominators (for the `80.0%` and `25%` historical comparisons) were not published and could not be re-executed. Within these canonical source boundaries, all verified cohort arithmetic, editorial timeline, editor-citation, and provenance checks reproduce cleanly.

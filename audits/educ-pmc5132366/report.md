# Audit Report: Collaborative Learning in Higher Education: Evoking Positive Interdependence

- Work ID: `educ-pmc5132366`
- Track: `education-policy`
- DOI: `10.1187/cbe.16-07-0219`
- PMCID: `PMC5132366`
- Journal: CBE life sciences education

## Target Work & Canonical Source Anchors

- `pmc_pmc5132366` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=5132366&retmode=xml` (SHA-256: `ce9560d5686b7dde7835958a5a0d82cb394765ef42c74da9cf8a6c259201f1a7`)

Scager et al. (2016) conducted a retrospective qualitative focus-group study across five upper-division undergraduate life sciences courses at Utrecht University (Courses A through E, each enrolling 15 to 35 students). Across these five courses, 49 student volunteers participated in nine semistructured focus group interviews lasting approximately 60 minutes each, with group sizes ranging from 2 to 10 participants. Transcripts were coded in NVivo version 10 using open, axial, and selective coding, retaining only factors discussed in more than half of the focus groups. Twenty percent of the coded data were independently evaluated by two secondary raters (10% each), yielding an intercoder kappa of 0.85. The JATS XML front matter records manuscript receipt on July 14, 2016, revision receipt on August 23, 2016, acceptance on September 13, 2016, and Winter 2016 publication (cover date December 1, 2016), handled by Monitoring Editor Jennifer Knight.

## Audited Claims & Verbatim Quotes

All audited numerical, structural, and editorial claims were anchored verbatim against `pmc_pmc5132366`:

1. **Abstract interview total** (`.//abstract`): "Nine focus group interviews were conducted and analyzed."
2. **Methods group-size bounds** (`.//body`): "Between two and 10 students participated in each of the nine focus group interviews (see Table 1 )."
3. **Table 1 course-by-course partition** (`.//table-wrap[@id='T1']`): "A. Biology honors book project 3 2; 6; 6 B. Immunology 2 5; 5 C. Advanced cell biology 1 10 D. Molecular cell biology 1 3 E. Quality Studies in Pharmacy 2 6; 6"
4. **Table 2 source-count definition** (`.//table-wrap[@id='T2']`): "“Source” refers to how many of the nine interviews the topic was discussed in; “reference” refers to the total number of times the topic was discussed."
5. **Intercoder reliability** (`.//body`): "The equivalence of coding was addressed by selecting 20% of the data and comparing the coding of two secondary raters (10% each) for consistency, which yielded a kappa coefficient of 0.85."
6. **Editorial review history** (`.//history`): "14 7 2016 23 8 2016 13 9 2016" and handling editor (`.//contrib-group[2]/contrib`): "Knight Jennifer Monitoring Editor".

## Deterministic Forensic Verification

Five deterministic checks in `proof.json` were executed against `pmc_pmc5132366`:

- **Focus-group denominator conservation (`supplement_conservation`, `denominator_conservation`)**: Summing the per-course interview counts reported in Table 1 (`3 + 2 + 1 + 1 + 2`) equals `9`, matching the nine focus group interviews stated in the Abstract and Methods with zero discrepancy (`min_unexplained_gap = 0`). The participant counts per interview (`2, 6, 6, 5, 5, 10, 3, 6, 6`) sum to 49 students and span `[2, 10]`, matching the stated range of 2 to 10 students.
- **Cross-table interview-unit conservation (`economics_forensics`, `cross_table_sample_conservation`)**: Table 1 reports `9` total focus-group interviews and Table 2 reports a maximum of `9` interview sources across coded themes (reached by Autonomy, Team and task regulation, Needing one another's efforts, Complementing one another, and Promotive interaction), yielding a relative difference of `0.0`. Every retained theme in Table 2 has between 5 and 9 sources, matching the Methods rule keeping only factors raised in more than half of the nine interviews (`> 4.5`, hence `>= 5`).
- **Editorial review timeline (`editorial_and_cartel_forensics`, `review_timeline_impossibility`)**: JATS dates advance monotonically (`2016-07-14` received, `2016-08-23` revised, `2016-09-13` accepted, `2016-12-01` cover date) over a 61-day review turnaround, with zero inversions or rapid-acceptance flags.
- **Handling-editor citation concentration (`editorial_and_cartel_forensics`, `editor_or_reviewer_citation_stuffing`)**: Screening all 70 bibliography entries (`B1`–`B70`) against handling editor surname `Knight` (disjoint from authors Scager, Boonstra, Peeters, Vulperhorst, and Wiegant) finds 1 surname match (`B16`, `A. Bauman Knight`, fraction `0.0143`), well below thresholds (`min_stuffed_refs = 6`, `min_stuffed_fraction = 0.25`) and attributable to a distinct author.
- **Full-text boilerplate scan (`llm_and_reference_forensics`, `llm_prompt_residue`)**: Scanning the complete JATS XML body outside quotation marks finds `0` conversational AI assistant prompt or refusal patterns.

Additional manual checks confirmed course grading weights sum properly (`40% + 60% = 100%` in Course D; `50% + 20% = 70%` group share in Course E) and all 10 bibliography DOIs resolve in OpenAlex metadata to matching titles, authors, and non-retracted statuses.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Because this study reports qualitative thematic coding counts rather than inferential test statistics (`t`, `F`, `chi2`, `r`) or continuous sample means and standard deviations, sensitivity analysis centers on denominator conservation, coding-threshold consistency, and metadata integrity. Any omitted or miscounted focus group in Table 1 would shift the course sum away from `9` (producing a non-zero integer gap) or violate the `[2, 10]` interview-size bounds; similarly, retaining any theme with `<= 4` sources in Table 2 would contradict the stated majority-of-interviews inclusion rule. Under the editorial timeline model, an inversion or a `<= 2`-day turnaround would trigger an editorial anomaly, whereas the observed 40-day revision and 21-day post-revision intervals reflect standard multi-stage peer review.

## Falsification Checks & Alternative Explanations

Before classifying all five checks as clean, potential alternative explanations and edge cases were examined:

- **Course-level enrollment vs. volunteer participation**: Methods states each course enrolled 15 to 35 students while Table 1 lists 3 to 14 focus-group interviewees per course; Methods explicitly discloses that participation was voluntary and not all enrolled students could attend scheduled sessions, so the lower interviewee counts reflect voluntary sampling rather than undisclosed attrition.
- **Course year composition**: Discussion notes that four of the five courses were third-year courses; Methods specifies second-year students for Course A, mostly third-year for Course B, and third-year for Course E, while leaving Courses C and D unspecified by year, which remains consistent with Courses C and D being third-year offerings.
- **Handling-editor surname collision**: The single `Knight` surname hit in `B16` refers to Ann Bauman Knight in Michaelsen et al. (2004), not Monitoring Editor Jennifer Knight, ruling out editor citation concentration.
- **Missing DOI metadata**: Sixty of the 70 references lack explicit DOI tags in the 2016 JATS XML (primarily books, chapters, and pre-DOI education articles); all 10 tagged DOIs resolved cleanly to their cited authors and titles in OpenAlex.

## Limitations & Scope of Verdict

This audit evaluates the canonical published JATS XML (`PMC5132366`) and its internal quantitative, structural, bibliographic, and editorial claims. Because the study is a qualitative focus-group investigation without inferential hypothesis tests, continuous summary tables, or publicly deposited raw interview transcripts or NVivo coding files, test-statistic recomputation, GRIM/GRIMMER checks, and primary-transcript re-execution could not be performed. Verification of the 60 DOI-less bibliography entries was limited to publication-year plausibility and surname matching rather than full-text cross-database retrieval. Within these boundaries, all five deterministic kernel checks and manual arithmetic checks passed with zero discrepancies.

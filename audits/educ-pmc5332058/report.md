# Audit Report: Fidelity of Implementation: An Overlooked Yet Critical Construct to Establish Effectiveness of Evidence-Based Instructional Practices

- Work ID: `educ-pmc5332058`
- Track: `education-policy`
- DOI: `10.1187/cbe.16-03-0113`
- PMCID: `PMC5332058`
- Journal: CBE life sciences education

## Target Work & Canonical Source Anchors

- `pmc_pmc5332058` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=5332058&retmode=xml` (SHA-256: `922cdf0f8558658f4c4b0e63bad59ee7d0e3baf54103a621db5558931407dda4`)

The target work is a Research Methods essay by Marilyne Stains and Trisha Vickrey (Department of Chemistry, University of Nebraska-Lincoln) published in *CBE—Life Sciences Education*, Vol. 16, No. 1, Article `rm1`, Spring 2017 (`PMC5332058`, PMID `28213585`). The JATS XML front-matter `<history>` records manuscript receipt on `2016-03-07`, revision receipt on `2016-12-14`, acceptance on `2016-12-20` (a 288-day total review turnaround), and PMC release on `2017-03-01`. Deborah Allen is listed as Monitoring Editor.

Rather than reporting an experimental trial or quantitative hypothesis test, the essay synthesizes the fidelity of implementation (FOI) literature to propose a four-subcategory framework (structural-procedural, structural-educative, instructional-pedagogical, and instructional-student engagement) and applies it to peer instruction (PI). The manuscript contains four qualitative/taxonomic tables (Tables 1-4), two conceptual workflow diagrams (Figures 1-2), 66 bibliography entries, qualitative reflection artifacts from two cohorts of STEM faculty (`N = 24`) in a semester-long PI professional development workshop (Fall 2014 and Fall 2015, eight 1.5-hour sessions), and a quantitative subgroup breakdown cited from Turpen et al. (2016) covering `N = 35` interviewed PI users.

## Audited Claims & Verbatim Quotes

All verified claims below are anchored directly to the SHA-256-verified JATS XML source (`pmc_pmc5332058`):

1. **Cited PI fidelity subgroup proportions (`contingency`, Section "Identification of Moderating Variables"):**
   > "conducted by physics education researchers ( Turpen et al. , 2016 ). In this study, the authors interviewed self-reported users of PI ( N = 35), who were exposed to PI in a variety of contexts, about their perceptions of barriers"
   > "out of the instructors using seven or more key features of PI (high fidelity; N = 7), 71% perceived that PI improved student participation (an affordance of PI), compared with only 11% of instructors using one to six key features"
   > "perceived that PI improved student participation (an affordance of PI), compared with only 11% of instructors using one to six key features (mixed fidelity; N = 18), and 0% of nonusers ( N = 10). The affordances and barriers"

2. **Editorial review timeline (`editorial_and_cartel_forensics`, front-matter `<history>` and `<pub-history>`):**
   > "*Address correspondence to: Marilyne Stains ( mstains2@unl.edu ). Spring 2017 16 1 288635 rm1 07 3 2016 14 12 2016 20 12 2016 01 03 2017 14 03 2017 15 03 2017 © 2017 M. Stains and T. Vickrey. CBE—Life"

3. **Handling editor attribution (`editorial_and_cartel_forensics`, front-matter `<contrib-group>`):**
   > "Vickrey Trisha Department of Chemistry, University of Nebraska-Lincoln, Lincoln, NE 68588 Allen Deborah Monitoring Editor *Address correspondence to: Marilyne Stains ( mstains2@unl.edu ). Spring"

4. **Manuscript body text and funding acknowledgment (`llm_and_reference_forensics`, body text & `<ack>`):**
   > "2014 ) Survey of Climate for Instructional Improvement (SCII; Walter et al ., 2014 ) SUMMARY In this Essay , we argue for the need to measure FOI when characterizing the impact of EBIPs. This characterization is critical to provide validity"
   > "This material is based on work supported by the National Science Foundation (grant nos. DUE-1256003 and DUE-1347814)."

## Deterministic Forensic Verification

Four deterministic checks from the `academic-audit` forensic kernel were executed against `pmc_pmc5332058`:

1. **`chk_turpen_contingency` (`contingency` -> `REPRODUCED_CLEAN`):**
   Reconstructing the binary outcome ("perceived that PI improved student participation" vs. "did not") across the three fidelity groups yields integer counts `[[5, 2], [2, 16], [0, 10]]`. Row totals equal `[7, 18, 10]`, column totals equal `[7, 28]`, and the grand total equals `35`, matching `stated_subject_n = 35` exactly. Exact fractions are `5/7 = 71.43%` (rounds to `71%`), `2/18 = 11.11%` (rounds to `11%`), and `0/10 = 0.00%` (reported `0%`), with uncorrected Pearson chi-square `14.9603` (`p = 0.00056417`). Zero margin or percentage anomalies were detected.
2. **`chk_editorial_timeline` (`editorial_and_cartel_forensics`, mode `review_timeline_impossibility` -> `REPRODUCED_CLEAN`):**
   Evaluating `received_date = 2016-03-07`, `revised_date = 2016-12-14`, `accepted_date = 2016-12-20`, and `published_date = 2017-03-01` yields a strictly monotonic sequence: `282` days from receipt to revision, `6` days from revision to acceptance, and `288` total turnaround days. No chronology inversions or 0-2 day acceptance anomalies are present.
3. **`chk_editor_citation_stuffing` (`editorial_and_cartel_forensics`, mode `editor_or_reviewer_citation_stuffing` -> `REPRODUCED_CLEAN`):**
   All `66` bibliography entries (`B1`-`B66`) extracted from `<ref-list>` were screened against disjoint handling-editor surname `Allen` (Monitoring Editor Deborah Allen). Exactly `0` of `66` references (`0.0%`) cite Allen, well below the `>= 6` references and `>= 25%` concentration thresholds.
4. **`chk_llm_prompt_residue` (`llm_and_reference_forensics`, mode `llm_prompt_residue` -> `REPRODUCED_CLEAN`):**
   Scanning the full JATS XML text outside quotation spans detected `0` unquoted conversational AI assistant prompt or refusal artifacts (`llm_study_guard_triggered = false`, `total_pattern_hits = 0`).

Outside the JSON kernel, all `17` bibliography entries carrying explicit DOIs (`B5`, `B6`, `B10`, `B14`, `B16`, `B18`, `B20`, `B24`, `B34`, `B35`, `B46`, `B53`, `B55`, `B56`, `B60`, `B61`, `B62`) were queried against the OpenAlex Works API: all `17` resolve to matching titles and years with `is_retracted = false`. Both acknowledged NSF grants (`DUE-1256003` to PI Marilyne Stains at UNL and `DUE-1347814` to PI Lance Perez at UNL WIDER) also resolve in the NSF Awards API.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the subgroup breakdown in Section "Identification of Moderating Variables," integer rounding sensitivity leaves a unique integer count pair for every subgroup: at `N = 7`, only `k = 5` yields `71%` (`4/7 = 57.1%`, `6/7 = 85.7%`); at `N = 18`, only `k = 2` yields `11%` (`1/18 = 5.6%`, `3/18 = 16.7%`); and at `N = 10`, only `k = 0` yields `0%`. Thus, no rounding ambiguity exists in reconstructing `[[5, 2], [2, 16], [0, 10]]`. A discrepancy would have required either non-integer subgroup totals not summing to `35` or reported percentages falling outside `[k/n - 0.5%, k/n + 0.5%]`.

For the editorial checks, the 288-day interval (`2016-03-07` to `2016-12-20`) exceeds the 0-2 day rapid-acceptance boundary by 286 days and remains monotonic across the `2016-12-14` revision milestone. Under the citation-concentration screen, at least `17` of `66` references (`>= 25%` and `>= 6`) would have needed to cite Deborah Allen to cross the threshold, compared with the observed `0` of `66`.

## Falsification Checks & Alternative Explanations

Every check was evaluated against benign alternative explanations before assigning `REPRODUCED_CLEAN`:
- **Contingency rounding and missingness:** Checked whether Turpen et al. (2016) could have excluded non-respondents from subgroup denominators; the text explicitly pairs `N = 35` interviewees with `N = 7`, `N = 18`, and `N = 10` (`7 + 18 + 10 = 35`), ruling out undisclosed attrition.
- **Editorial timeline and article type:** Verified JATS `<subj-group>` (`Research Methods`) and `<article>` attributes alongside `<history>` dates; regardless of whether the article is treated as a review/methods essay or an empirical paper, `288` days and monotonic dates pass cleanly.
- **Editor surname matching:** Checked all `66` `<ref>` elements including institutional `<collab>` authors so no reference with Deborah Allen could be missed by parser filtering.
- **Bibliography DOI formatting:** Two CBE references (`B53` `10.1187/cbe-13-09-0190` and `B56` `10.1187/cbe-13-07-0136`) use hyphens after `cbe` rather than dots (`cbe.`); Crossref and OpenAlex both confirmed these hyphenated strings are the genuine registered DOIs for Seidel & Tanner (2013) and Theobald & Freeman (2014), not malformed DOIs.

## Limitations & Scope of Verdict

This audit is bounded to deterministic verification of the published JATS XML (`pmc_pmc5332058`) and public bibliographic/grant metadata. Because the work is a conceptual Research Methods essay, it contains no primary experimental datasets, p-values, test statistics, correlation matrices, regression parameter tables, or sample means with standard deviations; consequently, `nhst`, `grim`, `grimmer`, `sprite_milp`, `regression_consistency`, and `correlation_matrix_forensics` do not apply. Individual-level qualitative reflection texts from the `N = 24` Fall 2014/2015 faculty workshop cohorts are not deposited in the PMC archive, and raw interview transcripts from Turpen et al. (2016) lie outside the single-source JATS XML anchor. All claims verifiable within the canonical source reproduce cleanly with zero confirmed discrepancies.

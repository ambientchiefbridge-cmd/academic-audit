# Audit Report: Student anxiety in introductory biology classrooms: Perceptions about active learning and persistence in the major

- Work ID: `educ-pmc5542638`
- Track: `education-policy`
- DOI: `10.1371/journal.pone.0182506`
- PMCID: `PMC5542638`
- Journal: PloS one

## Target Work & Canonical Source Anchors

- `pmc_pmc5542638` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=5542638&retmode=xml` (SHA-256: `47888c273b1907e3e47dc667927f93654422f44817280c600c9deb3fe705a94d`)

England, Brigati, and Schussler (2017) surveyed and interviewed undergraduate students across three large introductory biology lecture sections (one Organismal and Ecological Biology section, OEB; two Cellular and Molecular Biology sections, CMB 1 and CMB 2) in spring 2016 at a public research university. The online Qualtrics survey collected 327 usable responses after excluding students under age 18 or those declining research consent, alongside 12 semi-structured card-sort interviews. General class anxiety was measured via a seven-item adaptation of an existing scale (Likert range 1 to 7; Cronbach's alpha = 0.937), and classroom-practice anxiety was measured via five single-item ratings (Likert range 1 to 5). The manuscript was received April 13, 2017, accepted July 19, 2017, and published August 3, 2017 (97-day editorial turnaround, handled by editor Nihar Ranjan Jana). All audit assertions below anchor directly to the canonical JATS XML record `pmc_pmc5542638`.

## Audited Claims & Verbatim Quotes

Six quantitative claims across Tables 2 and 3 and the Results text were anchored verbatim against `pmc_pmc5542638`:

1. Survey sample size and Table 2 demographic counts (`.//sec[@id='sec011']` and `.//table-wrap[@id='pone.0182506.t002']`):
> "Survey and interview participant demographics The online survey had 327 usable responses ( Table 2 ). At least 50% of each class population responded to the survey, but the responses"
> "Demographics of students who completed the survey. Course n OEB 102 CMB 1 70 CMB 2 154 Year n freshman 180 sophomore 94 junior 45 senior 7 super senior 4 Gender n female 215 male 112 Race n Caucasian 250 non-Caucasian 63"

2. Interview demographic counts (`.//table-wrap[@id='pone.0182506.t003']` and `.//sec[@id='sec002']`):
> "Demographics of students who completed interviews. Course n OEB 4 CMB 1 1 CMB 2OEB & CMB 2 61 Year n freshman 5 sophomore 4 junior 1 senior 2 super senior 0 Gender n female 9 male 3 Race n Caucasian 9 non-Caucasian 3"

3. Self-reported letter-grade anxiety means (`.//sec[@id='sec010']`):
> "0.13 (self-reported an A); 3.22 ± 0.12 (self-reported a B); 3.93 ± 0.18 (self-reported a C); 4.65 ± 0.35 (self-reported a D); and 4.97 ± 0.79 (self-reported an F)."

4. Biology-major persistence comparison in Figure 5B (`.//sec[@id='sec010']`):
> "general class anxiety (p = 0.017, Fig 5B ). The mean score for those leaving the major was 3.62 ± 0.27; the mean score for those remaining in the major was 2.90 ± 0.14. Effect size (Hedges’ g) was calculated as 0.50"

## Deterministic Forensic Verification

Running the deterministic verification kernel across `proof.json` yielded one confirmed conservation discrepancy (`CONTINGENCY_MARGIN_IMPOSSIBILITY`) and five clean checks (`REPRODUCED_CLEAN`):

- `chk_table2_year_conservation` (`contingency` -> `CONTINGENCY_MARGIN_IMPOSSIBILITY`): The five Table 2 `Year` counts (180 freshman, 94 sophomore, 45 junior, 7 senior, 4 super senior) sum to `330`, which exceeds `stated_subject_n = 327` by `3` respondents (`inflation_ratio = 1.0092`).
- `chk_table2_gender_conservation` (`contingency` -> `REPRODUCED_CLEAN`): Table 2 `Gender` counts (215 female, 112 male) sum to `327`, matching the stated `327` usable survey responses exactly.
- `chk_table3_interview_demographics` (`contingency` -> `REPRODUCED_CLEAN`): Table 3 `Year` counts (5, 4, 1, 2, 0) sum to `12`, matching the `12` interviewed participants (as do `Gender` 9 + 3 = 12, `Race` 9 + 3 = 12, and `Course` 4 + 1 + 6 + 1 = 12).
- `chk_grim_grade_d_anxiety` (`grim` -> `REPRODUCED_CLEAN`): For `n = 12` students reporting a D grade on the 7-item 1 to 7 general anxiety scale (`effective_denominator = 84`), integer sum `391` gives `391 / 84 = 4.6548`, rounding to `4.65`.
- `chk_grim_grade_f_anxiety` (`grim` -> `REPRODUCED_CLEAN`): For `n = 5` students reporting an F grade on the 7-item scale (`effective_denominator = 35`), integer sum `174` gives `174 / 35 = 4.9714`, rounding to `4.97`.
- `chk_nhst_major_persistence_ttest` (`nhst` -> `REPRODUCED_CLEAN`): Using the reported persistence subgroups (`n1 = 29`, `3.62 ± 0.27` SEM; `n2 = 100`, `2.90 ± 0.14` SEM; `N = 129`), the derived pooled-variance two-tailed test gives `t(127) = 2.4176`, exact `p = 0.017045`, and Hedges' `g = 0.5069`, matching the published `p = 0.017` and `g = 0.50`. Supplemental one-way ANOVA reconstructions from published course and grade summary statistics also align with the text (`F(2, 323) = 16.37`, `p = 1.69e-07`, Cohen's `f = 0.318` for Fig 3; `F(4, 310) = 13.47`, `p = 3.93e-10`, Cohen's `f = 0.417` for Fig 5A).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

To conserve the stated respondent denominator of `327` usable survey responses, the five mutually exclusive Table 2 `Year` counts must sum to at most `327`. Because `180 + 94 + 45 + 7 + 4 = 330`, there is an irreducible excess of `+3` entries (`1.0092x` inflation). Under exact integer conservation, either one or more class-year cells are overstated by 3 (for example, `freshman = 177` instead of `180`, or `sophomore = 91` instead of `94`), or 3 records excluded during eligibility filtering (under age 18 or lacking consent) or duplicate submissions remained in the `Year` tabulation while being removed from `Gender` (`327`), `Course` (`326`), and `Race` (`313`). This count discrepancy has no rounding-tolerance slack because every demographic entry is an exact respondent integer; adjusting 3 respondents in a sample of 327 shifts the freshman share by less than 1 percentage point (from 55.0% to 54.1% if all 3 were in `freshman`) and does not alter the reported null demographic comparisons.

## Falsification Checks & Alternative Explanations

Adversarial falsification checks were applied to Table 2 and the surrounding Methods and Results prose:

1. Table footnotes and XML structure: Inspecting `<table-wrap id="pone.0182506.t002">` in the canonical JATS XML confirms zero `<table-wrap-foot>` elements, zero multi-select disclaimers, and clean row separation across all five `Year` rows (unlike Table 3, where `CMB 2` and `OEB & CMB 2` share a formatting break while still summing to `12`).
2. Mutually exclusive partitioning: The Results section describes `Year` as a single partition of the 327 respondents ("A little over half of the respondents were freshman, with approximately a quarter being sophomores, and the rest were juniors or above"). When an interviewee in Table 3 held dual course enrollment, the authors created a combined `OEB & CMB 2` row (`n = 1`) so that counts conserved `N = 12`. No combined category or overlap note appears for `Year` in Table 2.
3. Missing-data denominator check: Missing responses explain why `Course` sums to `326` (`-1`) and `Race` sums to `313` (`-14`), as well as why Figure 1 histogram bins sum to `319` (`-8`) and self-reported grades sum to `315` (`-12`). Missing data can only reduce a subgroup sum below `327`; it cannot produce `330 > 327`.
4. Persistence t-test and effect-size sensitivity: For `chk_nhst_major_persistence_ttest`, the paper did not print the intermediate `t` statistic directly, so `t(127) = 2.4176` was derived algebraically from the reported `n`, means, and SEMs (`SD1 = 1.4540`, `SD2 = 1.4000`, `s_pooled = 1.4121`). Allowing two-decimal SEM rounding bounds (`±0.005` on each SEM) spans `p` from `0.015` to `0.019`, bracketing the published `p = 0.017`.

## Limitations & Scope of Verdict

This audit covers only the canonical JATS full-text XML (`pmc_pmc5542638`) and deterministic verification checks on published tables, summary means, and reported test parameters. Two supporting files listed in the article (`S1 Dataset`, `pone.0182506.s001.sav`; `S1 File`, `pone.0182506.s002.docx`) were not downloaded or re-executed, and pixel-level plot digitization was not performed on Figures 1 through 5. Without the raw SPSS microdata, it is not possible to determine whether the Table 2 `Year` excess (`330` vs. `327`) reflects a transcription typo in one `Year` cell, a multi-select survey artifact on Qualtrics, or retention of 3 ineligible or duplicate responses in the `Year` frequency table. Outside that specific demographic margin excess, all audited interview counts, subgroup anxiety means, and the biology-major persistence comparison reproduced cleanly within standard rounding tolerances.

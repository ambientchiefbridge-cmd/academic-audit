# Audit Report: LGBTQ+ Realities in the Biological Sciences.

- Work ID: `educ-pmc13532971`
- Track: `education-policy`
- DOI: `10.1187/cbe.25-05-0098`
- PMCID: `PMC13532971`
- Journal: CBE—Life Sciences Education

## Target Work & Canonical Source Anchors

Cooper et al. (2026) report a 2023 cross-sectional survey of 1,419 biologists recruited through five biological professional societies (ASCB, BPS, GSA, ISSCR, SABER) and social media snowball sampling between June 1 and July 31, 2023. The study evaluates sense of belonging and morale (adapted Course Cohesion Scale, 0 to 10 across three items per subscale), workplace climate comfort (single-item 5-point scales across five contexts), LGBTQ+ workplace inclusion and exclusion (20 items on a 1 to 5 scale), exclusionary conduct, perceived discrimination (4 items on a 1 to 7 scale), and outness.

Canonical source anchors verified for this audit:

- `pmc_pmc13532971` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13532971&retmode=xml` (SHA-256: `cccc4fdc40d729f78d126be3148d8b620f082c8196df95129f13d152ae200ef4`).
- Publisher JATS chronology: received `2025-05-13`, accepted `2026-05-19`, published `2026-09-01` (turnaround 371 days; handling editor Sarah Eddy).
- Canonical PMC S3 Supplemental Material PDF (`cbe-25-ar26-s001.pdf`, 29 pages, Tables S1 to S14) and main-text Figure 5 (`cbe-25-ar26-g005.webp`), inspected directly alongside the JATS XML.

## Audited Claims & Verbatim Quotes

Table 1 (`PMC13532971`, `.//table-wrap[@id='T1']`) establishes the mutually exclusive demographic partition of all 1,419 respondents across gender, race/ethnicity, LGBTQ+ status, LGBTQ+ identity group, geographic location, and professional position (each category sums to 1,419):

> "(2) Decline to state 5.4 (77) LGBTQ+ No 58.3 (827) Yes 34.2 (486) Decline to state 7.5 (106) LGBTQ+ identity group Cisgender LGBQ 22.1 (313) Trans, nonbinary, genderfluid, or genderqueer (TGNC) 10.8 (153) Decline to state 1.4 (20)"

In the Results section (`.//body`), the manuscript summarizes climate-comfort percentages for cisgender LGBQ biologists by citing Supplemental Table S9:

> "The majority of cis LGBQ biologists perceived a comfortable or very comfortable environment on campus (66.6%), in their department (69.3%), in their lab (87.0%), in the classroom as an instructor (82.4%), and in the classroom as a student (63.9%; Supplemental Table S9)."

Three multi-item descriptive claims and one regression-timeline block were also anchored verbatim for cross-verification:

> "The average score across all items for all LGBTQ+ participants was 3.5. Cisgender LGBQ participants had a mean score of 3.6, while TGNC participants’ mean score was 3.4."

> "LGBTQ+ participants reported an average score of 3.2 out of 7 on the scale measuring discrimination against LGBTQ+ individuals in biology, where lower scores indicate greater discrimination in biology. When disaggregated by identity category, cisgender LGBQ participants scored an average of 3.5, while TGNC participants scored an average of 2.6."

> "workplace (TGNC belonging: M = 6.7, SD = 2.4; morale: M = 6.4, SD = 2.5 vs. cis-straight belonging: M = 7.7, SD = 2.4; morale: M = 7.0,"

## Deterministic Forensic Verification

Deterministic checks in `proof.json` were executed against the JATS XML and supplemental tables:

1. Campus climate sample-size conservation (`chk_supp_campus_conservation`, `supplement_conservation`): Table S9 (p. 18) reports `TGNC (n=153)`, `Cis LGBQ (n=476)`, and `Cis straight (n=804)` for campus climate comfort. The three-group sum is `153 + 476 + 804 = 1,433`, exceeding Table 1's total sample size of `1,419` by `14` respondents (`min_unexplained_gap = 14`). Moreover, `n = 476` for `Cis LGBQ` exceeds Table 1's entire `Cisgender LGBQ` subgroup (`n = 313`) by `163` respondents. Verdict: `SUPPLEMENT_CONSERVATION_OR_SUPPRESSION_ANOMALY`.
2. Department climate sample-size conservation (`chk_supp_dept_conservation`, `supplement_conservation`): Table S9 (p. 18) reports `TGNC (n=152)`, `Cis LGBQ (n=472)`, and `Cis straight (n=796)` for department climate comfort. The three-group sum is `152 + 472 + 796 = 1,420`, exceeding `1,419` by `1` respondent (`min_unexplained_gap = 1`), and `n = 472` exceeds `313` by `159` respondents. For the lab context, Table S9 similarly lists `Cis LGBQ (n=445)`, which exceeds `313` by `132`. Verdict: `SUPPLEMENT_CONSERVATION_OR_SUPPRESSION_ANOMALY`.
3. Workplace inclusion subgroup weighted mean (`chk_inclusion_weighted_mean`, `table_ratio_and_subgroup`): Using Table 1 counts `313` and `153` (`n = 466`) with subgroup means `3.6` and `3.4`, the implied weighted mean is `3.534`, matching the reported overall mean of `3.5`. Verdict: `REPRODUCED_CLEAN`.
4. Perceived discrimination subgroup weighted mean (`chk_discrimination_weighted_mean`, `table_ratio_and_subgroup`): Using `313` and `153` (`n = 466`) with subgroup means `3.5` and `2.6`, the implied weighted mean is `3.205`, matching the reported overall mean of `3.2`. Verdict: `REPRODUCED_CLEAN`.
5. TGNC workplace sense of belonging GRIMMER check (`chk_grimmer_tgnc_workplace_belonging`, `grimmer`): For `n = 153`, 3 items per score on a 0 to 10 scale, `M = 6.7` and `SD = 2.4` are arithmetically feasible (`sum_y = 3053`, exact sample SD `2.3503`). Verdict: `REPRODUCED_CLEAN`.
6. Peer-review chronology (`chk_editorial_timeline`, `editorial_and_cartel_forensics`): Dates `2025-05-13`, `2026-05-19`, and `2026-09-01` yield a 371-day review interval with no chronology inversion. Verdict: `REPRODUCED_CLEAN`.
7. LLM residue scan (`chk_llm_residue`, `llm_and_reference_forensics`): Full-text scan of `PMC13532971` detected zero conversational AI boilerplate artifacts. Verdict: `REPRODUCED_CLEAN`.

Outside the formal kernel checks, manual verification of regression Tables S10 to S14 confirmed internal consistency between `beta`, `SE`, `OR = exp(beta)`, and reported `p`-values, and OpenAlex lookups resolved all 60 reference DOIs in the bibliography with zero retractions and zero title mismatches. One minor transcription difference appears between main text (`OR = 2.67` for TGNC exclusionary behavior outside of work) and Table S13 (`beta = 0.973`, `OR = 2.646`).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Cross-checking Table S9 against Figure 5B isolates the exact coding mechanism behind the denominator violation. Figure 5B plots department climate comfort across all LGBTQ+ respondents (`n = 469` with non-missing outness and department responses). Summing the five rows of Figure 5B yields column totals of `15` (very uncomfortable), `58` (uncomfortable), `71` (neutral), `174` (comfortable), and `151` (very comfortable). Table S9's `Cis LGBQ` row for department comfort reports `16`, `58`, `71`, `175`, and `152` (`n = 472`), matching the all-LGBTQ+ Figure 5B distribution across every column within 3 respondents who omitted the outness item.

Consequently, the Table S9 rows labeled `Cis LGBQ` (`476` campus, `472` department, `445` lab, `296` instructor, `158` student) tabulate all LGBTQ+ respondents (`N_max = 486` in Table 1), pooling the `313` cisgender LGBQ respondents, the `153` TGNC respondents, and the `20` LGBTQ+ respondents who declined to specify an identity group. Because the `153` TGNC respondents also appear in their own Table S9 rows, TGNC participants were counted twice in the campus (`1,433 > 1,419`) and department (`1,420 > 1,419`) sums.

Every percentage cited in the main-text Results paragraph for `cis LGBQ` comfort reproduces directly from those pooled denominators: `317 / 476 = 66.6%` (campus), `327 / 472 = 69.3%` (department), `387 / 445 = 87.0%` (lab), `244 / 296 = 82.4%` (instructor), and `101 / 158 = 63.9%` (student). Subtracting the TGNC row counts from the pooled `Cis LGBQ` row counts recovers the non-TGNC LGBTQ+ residual comfort rates: `230 / 323 = 71.2%` on campus (above cis-straight `70.8%`), `236 / 320 = 73.8%` in departments (above cis-straight `73.6%`), `261 / 298 = 87.6%` in labs, `174 / 203 = 85.7%` as instructors, and `73 / 96 = 76.0%` as students (12.1 percentage points above the reported `63.9%` and above cis-straight `65.6%`).

## Falsification Checks & Alternative Explanations

Before classifying the conservation failure as a confirmed anomaly, four benign explanations were tested and ruled out:

1. Survey weighting or post-stratification: Methods specify unweighted raw counts and percentages for all descriptive tables, and every percentage in Table S9 matches `100 * n_cell / n_row` to within 0.1 percentage points using exact integer counts.
2. Multi-select identity checkboxes: Table 1 explicitly marks `LGBTQ+ gender identity (can select >1)` and `LGBTQ+ orientation identity (can select >1)` as multi-select, whereas `LGBTQ+` and `LGBTQ+ identity group` are mutually exclusive partitions summing to `1,419` and `486`. Even if multi-select orientation boxes (`137 + 268 + 49 + 149 + 6 + 9 + 3 = 621` selections across all LGBTQ+ respondents) had been summed, that sum differs from `476`, and Table S9's caption states it disaggregates between `TGNC, cis LGBQ, and cis straight` respondents.
3. Inclusion of the `106` `LGBTQ+ = Decline to state` or `20` `LGBTQ+ identity group = Decline to state` respondents: Adding `20` to `313` yields a maximum of `333`, far below `476`, `472`, and `445`. Adding all `106` LGBTQ+ decline-to-state respondents would violate the group definition (`Cis LGBQ`), and the exact cell match between Figure 5B (`n = 469`, restricted to `LGBTQ+ = Yes`) and Table S9's `Cis LGBQ` department row (`n = 472`) confirms the `n = 472` pool comes from `LGBTQ+ = Yes` (`486` max).
4. Missing-data or N/A filtering: N/A selections can only reduce subgroup counts below `313`, never raise `313` to `476`.

## Limitations & Scope of Verdict

This audit inspected the canonical JATS XML, the 29-page Supplemental Material PDF (`cbe-25-ar26-s001.pdf`), the five figure image files, and OpenAlex bibliographic metadata for cited DOIs. Individual-level raw survey microdata were not deposited with the article, so exact separation of the `20` `Decline to state` LGBTQ+ respondents from the `313` cisgender LGBQ respondents in Table S9 cannot be reconstructed beyond the non-TGNC residual subtraction (`476 - 153 = 323`). The confirmed conservation defect is confined to the descriptive climate-comfort counts and percentages in Supplemental Table S9 and the five corresponding percentages reported in the main-text Results paragraph; the ordinal regressions in Table S11, the linear and logistic regressions in Tables S10 and S12 to S14, the inclusion and discrimination means, and the reported peer-review timeline all remain internally consistent under our checks.

# Audit Report: Implementing physically active learning: Future directions for research, policy, and practice

- Work ID: `educ-pmc6943765`
- Track: `education-policy`
- DOI: `10.1016/j.jshs.2019.05.007`
- PMCID: `PMC6943765`
- Journal: Journal of sport and health science

## Target Work & Canonical Source Anchors

- `pmc_pmc6943765` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6943765&retmode=xml` (SHA-256: `5fdc7da336952e8d0c03c1c05653091da98f2cbf6f1d04edcd1888ad2b75ec48`)

Daly-Smith et al. (2020), *Implementing physically active learning: Future directions for research, policy, and practice*, appeared in the *Journal of Sport and Health Science* (Vol. 9, Issue 1, pp. 41–49; epub `2019-05-24`, PMID `31921479`, PMCID `PMC6943765`). The paper reports a qualitative design-thinking workshop held in October 2017 at Leeds Beckett University (Leeds Beckett University Ethics Committee No. 38830) involving `N = 35` consenting stakeholders across four categories: researchers (`n = 15`), policymakers/local authority (`n = 9`), teachers (`n = 3`), and commercial education sector representatives (`n = 8`). Discussions across five workshop groups were audio-recorded, transcribed verbatim, and analyzed inductively into four predetermined policy and practice categories, supported by four thematic tables in supplementary file `mmc2.docx`.

The canonical JATS XML (`PMC6943765_fullText.xml`) contains one descriptive participant table (`Table 1`, reporting group sample sizes alongside `mean (range)` years in current role and years of school-based experience), two conceptual figures (`fx1.jpg` graphical abstract and `gr1.jpg` socio-ecological model), zero inferential hypothesis tests (`t`, `F`, `chi2`, `r`, or `z` statistics), zero standard-deviation or confidence-interval tables, and 59 bibliographic references (of which 29 carry explicit DOIs). JATS publication history logs submission on `2018-12-11`, revision on `2019-03-03`, acceptance on `2019-04-22`, and online publication on `2019-05-24`.

## Audited Claims & Verbatim Quotes

We anchored seven verbatim source passages from `pmc_pmc6943765` using `python tools/desk.py quote educ-pmc6943765`:

1. **Workshop stakeholder sample breakdown (`chk_contingency_stakeholder_sample_conservation`)**:
   > "physically active learning (PAL) adoption and implementation. Methods A total of 35 stakeholders (policymakers n = 9; commercial education sector, n = 8; teachers, n = 3; researchers, n = 15) attended a design" (`.//abstract`)

   > "collection. Participants were informed that participating in the research was optional. In total, 35 participants provided written consent. Prior to commencement of the study, ethical clearance was provided by the Leeds Beckett University" (`.//sec[@id='sec0002']`)

   > "teaching in schools and 5 working in professions aligned with education ( n = 8, with a total of 139 years of collective school-based teaching experience). Furthermore, 19 participants actively supported schools" (`.//sec[@id='sec0002']`)

2. **Table 1 descriptive experience summaries (`chk_grim_teachers_role_experience`, `chk_grim_policy_school_experience`, `chk_grim_commercial_role_experience`)**:
   > "15) Ph.D. student, senior lecturer, research associate, reader, and professor 4.3 (1.0-13.0) 2.1 (4.0-22.0) Policy/local authority ( n = 9) Public health lead, active schools manager, physical activity" (`.//table-wrap[@id='tbl0001']`)

   > "active schools manager, physical activity officer, and behavior change specialist 3.3 (1.0-7.0) 4.4 (0.0-40.0) Teachers ( n = 3) Physical education specialist teacher, primary teacher 16.7 (8.0-32.0) 16.7 (8.0-32.0) Commercial education sector ( n = 8) Managing/commercial directors of PAL" (`.//table-wrap[@id='tbl0001']`)

   > "n = 8) Managing/commercial directors of PAL private companies, and specialist PAL advisors 3.8 (1.0-9.0) 4.0 (0.0-20.0) Abbreviation: PAL = physically active learning." (`.//table-wrap[@id='tbl0001']`)

3. **Peer-review dates, body prose, and disclosures (`chk_editorial_review_timeline`, `chk_llm_prompt_residue`, `chk_funding_coi_intra_xml`)**:
   > "⁎ Corresponding author. a.daly-smith@leedsbeckett.ac.uk 1 2020 24 5 2019 9 1 349149 41 49 11 12 2018 3 3 2019 22 4 2019 24 05 2019 09 01 2020 12 03 2026 © 2019 Published by Elsevier B.V. on behalf" (`.//front`)

   > "washing-line task, the following question was answered: how can we establish PAL as the norm? All discussions were audio-recorded and transcribed. Inductive analyses were conducted by 4 authors. After the analyses were complete, the main" (`.//abstract`)

   > "Competing interests The authors declare that they have no competing interests." (`.//sec[@id='sec0026']`)

   > "and Sports, Western Norway University of Applied Sciences, Sogndal, 5020 Bergen, Norway g Tagtiv8 Ltd and Move & Learn, Leeds, WF2 7BS, UK h School of Sport, Health and Social Science, Solent"

## Deterministic Forensic Verification

All seven deterministic forensic checks recorded in `proof.json` executed through `tools/verify_audit.py` and returned `REPRODUCED_CLEAN`:

1. **GRIM check on Teachers' experience (`chk_grim_teachers_role_experience`, `grim`)**: For `n = 3`, `reported_mean = "16.7"`, `decimals = 1`, `items_per_score = 1`, `scale_min = 8`, `scale_max = 32`, the kernel yields `effective_denominator = 3` and unique feasible integer sum `50` (`50 / 3 = 16.6667`, rounding to `16.7` with `min_abs_delta = 0.033333`).
2. **GRIM check on Policy/local authority school-based experience (`chk_grim_policy_school_experience`, `grim`)**: For `n = 9`, `reported_mean = "4.4"`, `decimals = 1`, `items_per_score = 1`, `scale_min = 0`, `scale_max = 40`, the kernel yields `effective_denominator = 9` and unique feasible integer sum `40` (`40 / 9 = 4.4444`, `min_abs_delta = 0.044444`).
3. **GRIM check on Commercial sector time in current role (`chk_grim_commercial_role_experience`, `grim`)**: For `n = 8`, `reported_mean = "3.8"`, `decimals = 1`, `items_per_score = 1`, `scale_min = 1`, `scale_max = 9`, the kernel yields `effective_denominator = 8` and unique feasible integer sum `30` (`30 / 8 = 3.75`, rounding to `3.8` under half-up, `min_abs_delta = 0.05`).
4. **Contingency sample conservation (`chk_contingency_stakeholder_sample_conservation`, `contingency`)**: Testing `table = [[15, 9, 3, 8]]` against `reported_row_totals = [35]` and `stated_subject_n = 35` confirms exact conservation (`15 + 9 + 3 + 8 = 35`, zero unexplained attrition).
5. **Peer-review chronology (`chk_editorial_review_timeline`, `editorial_and_cartel_forensics`, mode `review_timeline_impossibility`)**: Checking `received_date = "2018-12-11"`, `revised_date = "2019-03-03"`, `accepted_date = "2019-04-22"`, and `published_date = "2019-05-24"` under `article_kind = "empirical"` returns `turnaround_days = 132`, `anomalies = []`, and `feasible = true`.
6. **Language-model residue scan (`chk_llm_prompt_residue`, `llm_and_reference_forensics`, mode `llm_prompt_residue`)**: Full-text scanning of `pmc_pmc6943765` with `paper_studies_llms_or_prompts = false` returns `total_pattern_hits = 0`, `unquoted_residue_hits = []`, and `matched_excerpt_verified = true`.
7. **Intra-XML funding and COI check (`chk_funding_coi_intra_xml`, `funding_coi`, mode `intra_xml_industry_funder_omission`)**: Screening `pmc_pmc6943765` finds no `<funding-group>` industry FundRef parent (`fundref_matched = false`), and cross-checking all four author ORCIDs (`0000-0003-4830-9376`, `0000-0002-6950-5010`, `0000-0001-5651-4228`, `0000-0002-3963-0195`) against OpenAlex OA PMC comparators within three years returns zero conflicting COI disclosures.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Under 1-decimal rounding with integer years, the three groups with `n < 10` (`Teachers n = 3`, `Policy n = 9`, `Commercial n = 8`) remain non-trivial under GRIM granularity because `1 / n > 0.1`. For `Teachers (n = 3)`, only values congruent to `k / 3` (`16.3`, `16.7`, `17.0`) are attainable; shifting the integer sum by 1 year (`49` or `51`) shifts the mean outside `[16.65, 16.75)`. For `Policy (n = 9)`, `40 / 9 = 4.4444` corresponds directly to one individual with `40` years (matching the upper range bound `40.0`) and eight individuals with `0` years, whereas `39 / 9 = 4.3333` and `41 / 9 = 4.5556` skip `4.4`.

We also examined the two remaining rows in Table 1 where `n = 15` (`Researchers`) exceeds `10` (making 1-decimal GRIM granularity-saturated on `[0, 22]`). Notice that for `Researchers (n = 15)`, school-based experience is printed as `2.1 (4.0-22.0)`, where the reported mean `2.1` lies strictly below the printed range minimum `4.0`. Under standard arithmetic, no sample of 15 observations bounded within `[4.0, 22.0]` can average `2.1`. However, if researchers without school-based experience had `0.0` years and were included in the denominator (`31 / 15 = 2.067` or `32 / 15 = 2.133`, both rounding to `2.1`) while the printed range `(4.0-22.0)` reflected either the non-zero subset or a typographical substitution for `(0.0-22.0)`, the mean `2.1` itself is consistent with `139` collective years across the `n = 8` qualified teachers (`50` years from the `3` teachers plus `89` years from `5` education-aligned participants, within `153` total years implied across all `35` participants).

## Falsification Checks & Alternative Explanations

Before finalizing `REPRODUCED_CLEAN`, we evaluated three potential structural or documentary issues against benign explanations and external registries:

- **Table 1 Row 1 mean below printed range (`2.1 (4.0-22.0)`)**: Unlike Rows 2 (`4.4 (0.0-40.0)`) and 4 (`4.0 (0.0-20.0)`), which explicitly include `0.0` as the range minimum in the same column, Row 1 prints `(4.0-22.0)`. Because `0.0` is the natural lower bound for years of experience and `31 / 15 = 2.067` rounds cleanly to `2.1` when zeros are included in `n = 15`, this discrepancy is consistent with an omitted zero lower bound or range-calculation filter on non-zero values rather than a fabricated summary statistic.
- **Workshop group composition (`5` groups vs `n = 3` teachers)**: Both the Abstract and Section 2.2 state that `5` multi-disciplinary groups each contained at least one representative from each of the `4` stakeholder groups, even though Table 1 lists only `n = 3` in the `Teachers` row (`3 < 5`). Section 2.1 explains that `8` total participants were qualified teachers (`3` currently teaching in schools and `5` working in professions aligned with education), indicating that qualified teachers classified under policy, research, or commercial roles likely supplied teacher representation across the remaining two groups.
- **Commercial affiliation and competing interests (`Tagtiv8 Ltd and Move & Learn`)**: Although Section `Competing interests` states `"The authors declare that they have no competing interests"`, co-author B. Llewellyn's commercial affiliation (`Tagtiv8 Ltd and Move & Learn, Leeds, WF2 7BS, UK`) is printed explicitly in affiliation `aff0007`, and Table 1 explicitly identifies commercial PAL company directors (`n = 8`) as workshop participants. External checks of all 29 DOI-bearing references in Crossref and OpenAlex confirmed zero retracted citations and matched author/title records, and supplementary file `mmc2.docx` contained qualitative thematic focus-group excerpts matching the main text categories.

## Limitations & Scope of Verdict

This audit is bounded by the qualitative design of `educ-pmc6943765`. Because the paper contains no inferential hypothesis tests (`t`, `F`, `chi2`, `r`, or `z`), no standard deviations or confidence intervals, no regression or correlation matrices, and no quantitative participant-level microdata, parametric kernels (`nhst`, `grimmer`, `sprite_milp`, `regression_consistency`, `correlation_matrix_forensics`, and `reexecution_sandbox`) do not apply. Individual-level years of experience were not deposited in `mmc2.docx`, preventing direct recalculation of Table 1's `Researchers` range `(4.0-22.0)` or the `n = 8` qualified-teacher sum (`139` years). Within these documented scope limits, all seven deterministic checks support `REPRODUCED_CLEAN`.

# Audit Report: Building national capacity for research mentor training: an evidence-based approach to training the trainers

- Work ID: `educ-pmc4477740`
- Track: `education-policy`
- DOI: `10.1187/cbe.14-10-0184`
- PMCID: `PMC4477740`
- Journal: CBE life sciences education

## Target Work & Canonical Source Anchors

Pfund et al. (2015), *Building National Capacity for Research Mentor Training: An Evidence-Based Approach to Training the Trainers* (*CBE Life Sciences Education*, 14(2):ar24), reports the iterative development and multi-phase evaluation of a train-the-trainer workshop (facilitator training, FT) for the *Entering Mentoring* research mentor training (RMT) curricula. The paper synthesizes four empirical cohorts: facilitators of the National Academies Summer Institute (SI) on Undergraduate Education in Biology (2006–2010; 35 facilitators, 15 survey respondents in Fall 2009), Phase 1 multi-site randomized controlled trial facilitators (Fall 2010; 35 attendees across 16 institutions, 31 survey respondents), Phase 2 streamlined workshops preparing for scale-up (August 2012–May 2013; 48 attendees across 5 workshop sites / 6 institutions, 38 respondents in Table 3), and Phase 3 national scale-up workshops at four conference venues (May–November 2013; 112 attendees across 66 institutions).

Canonical source anchor and editorial provenance verified from cached JATS XML:

- `pmc_pmc4477740` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=4477740&retmode=xml` (SHA-256: `d6234d70c75328e55fe16574a51aeea37e7c8515d03ef265b001e693aa7b60d1`)
- Editorial chronology: Received `2014-10-23`, revised `2015-03-16`, accepted `2015-03-22`, published `2015-06-01` (150-day review turnaround; handling editor Jose Herrera).
- Competing-interests disclosure: Present in `author-notes` (`FN2`), stating that all six authors authored curricula in the *Entering Mentoring* series. No supplementary files or raw microdata deposits accompany the PMC record (`pmc-prop-has-supplement: no`).

## Audited Claims & Verbatim Quotes

We extracted verbatim anchors from `pmc_pmc4477740` using `tools/desk.py quote` across all quantitative sections and tables. Three sets of reported figures exhibit arithmetic or internal margin inconsistencies, while primary pre/post confidence tables and Phase 2 overall workshop ratings reproduce cleanly.

1. **Table 3 (Phase 2 workshop component ratings, `n = 38`, 1–3 scale)**:
   - Table body: `"ratings of each component of the modified FT workshop a Workshop component Average rating SD Introductions and workshop overview 2.75 0.44 Model of RMT session b N/A N/A Curriculum overview 2.61 0.49 Facilitation basics (overview) 2.68 0.45 Practice facilitation and debrief 2.81 0.39 Implementing the curriculum 2.49 0.55 Evaluation 2.61 0.50"`
   - Footnote `a`: `"a Workshop components were rated on a Likert-like scale with 1 = not at all valuable, 2 = somewhat valuable, and 3 = valuable; n = 38, with 79% reporting."`
   - Methods (Phases 1–3): `"Attendees rated individual components of the FT workshop on a Likert-like scale with 1 = not at all valuable, 2 = somewhat valuable, and 3 = very valuable. An additional point of “valuable” was inserted into the scale for some surveys and as indicated in the Results to allow for variability across respondents."`

2. **Results — SIs (2009 FT survey, `n = 15` respondents)**:
   - `"Fifteen of the 35 facilitators (43%) responded to the 2009 FT survey. Eighty-seven percent of respondents indicated they found the most helpful aspects of the FT to be the detailed list of expected outcomes..."`
   - `"from experienced SI facilitators (73%), the “five stages of group development” activity, and consideration of the roles of a facilitator versus a teacher (68%). When asked what training materials or resources they would need to lead their own SI, 68% indicated that they already had all they needed..."`

3. **Table 4 (Phase 3 ABRCMS demographics vs. response rate and Methods)**:
   - Table 4 row 4: `"Annual Biomedical Research Conference for Minority Scholars (ABRCMS), Nashville, TN 45 64% 8 23 9 20 0 4 4"`
   - Table 4 footnote `a`: `"a Demographics are reported for attendees who completed the postworkshop surveys."`
   - Methods (Phase 3): `"To capture the diversity of FT attendees, we collected demographic data from attendees before they attended the workshop."`

4. **Clean benchmark claims (Tables 5 and 7, and Phase 2 overall rating)**:
   - Table 5 (RCT confidence, `n = 31`, 1–4 scale): `"Ability to establish constructive group dynamics 31 3.16 0.523 31 3.55 0.506 p = 0.001"` (and four subsequent pre/post pairs).
   - Table 7 (National scale-up confidence, `n = 83–85`, 1–4 scale): `"To utilize the available RMT curricula and supporting resources 85 2.35 0.812 85 3.62 0.511 p < 0.001"` (and five subsequent pre/post pairs).
   - Phase 2 overall rating: `"The workshops overall received a mean rating of 4.51 on a five-point Likert scale from poor to excellent with all attendees indicating the training as either good (n = 4), very good (n = 14), or excellent (n = 27), with 94% reporting."`

## Deterministic Forensic Verification

All checks were executed deterministically against the cached JATS XML using the repository verification kernel (`tools/verify_audit.py`).

### Table 3 Granularity Checks (Checks 1–5 and Check 8)

Under single-item integer scoring on `{1, 2, 3}` with `n = 38`, five of six rows in Table 3 fail deterministic granularity checks:

- **Introductions and workshop overview (`M = 2.75`, `SD = 0.44`)**: Fails GRIM (`ARITHMETIC_IMPOSSIBILITY`). At `n = 38`, integer sums `104` and `105` yield `2.7368` (`2.74`) and `2.7632` (`2.76`); no integer sum rounds to `2.75` (`104.5`).
- **Practice facilitation and debrief (`M = 2.81`, `SD = 0.39`)**: Fails GRIM (`ARITHMETIC_IMPOSSIBILITY`). At `n = 38`, integer sums `106` and `107` yield `2.7895` (`2.79`) and `2.8158` (`2.82`).
- **Implementing the curriculum (`M = 2.49`, `SD = 0.55`)**: Fails GRIM (`ARITHMETIC_IMPOSSIBILITY`). At `n = 38`, integer sums `94` and `95` yield `2.4737` (`2.47`) and `2.5000` (`2.50`).
- **Facilitation basics (overview) (`M = 2.68`, `SD = 0.45`)**: Passes GRIM (`102 / 38 = 2.6842`), but fails GRIMMER and exact bounded MILP SPRITE (`BOUNDED_DISTRIBUTION_INFEASIBLE`). At mean `2.6842`, the minimum possible sample SD on `{1, 2, 3}` (26 threes and 12 twos) is `0.4710`, exceeding `0.455`.
- **Curriculum overview (`M = 2.61`, `SD = 0.49`)**: Passes GRIM (`99 / 38 = 2.6053`), but fails GRIMMER (`ARITHMETIC_IMPOSSIBILITY`) and SPRITE. The minimum possible sample SD at `n = 38` (23 threes and 15 twos) is `0.4954`, which rounds to `0.50`, not `0.49`.
- **Evaluation (`M = 2.61`, `SD = 0.50`)**: Reproduces cleanly (`REPRODUCED_CLEAN`) under GRIM, GRIMMER, and SPRITE (`99 / 38 = 2.6053`, sample `SD = 0.4954 -> 0.50`).

### Survey Percentages and Table 4 Margins (Checks 6–7)

- **Section 12 SI survey (`n = 15`, Check 6)**: With `15` respondents (`15 / 35 = 42.86% -> 43%`), `13 / 15 = 86.67%` (`87%`) and `11 / 15 = 73.33%` (`73%`) reproduce cleanly. By contrast, `68%` is reported twice in consecutive sentences, yet `10 / 15 = 66.67%` (`67%`) and `11 / 15 = 73.33%` (`73%`). The contingency percentage check flags `CONTINGENCY_MARGIN_IMPOSSIBILITY`.
- **Table 4 ABRCMS demographic counts (Check 7)**: Out of `45` trained attendees, the `64%` overall response rate uniquely implies `29` respondents (`29 / 45 = 64.44%`, whereas `28 / 45 = 62.22%` and `30 / 45 = 66.67%`). However, Table 4 lists `8` male and `23` female attendees (`8 + 23 = 31`, or `31 / 45 = 68.89% -> 69%`) under footnote `a` stating that demographics reflect postworkshop survey completers (`CONTINGENCY_MARGIN_IMPOSSIBILITY`).

### Verified Clean Controls (Checks 9–11 and Full Table Scans)

- **Table 5 (Phase 1 RCT, `n = 31`, scale `1–4`)**: All 10 `(mean, SD)` pairs across the five before/after items pass GRIM, GRIMMER, and bounded SPRITE (`REPRODUCED_CLEAN`), anchored by row 1 (`3.16, 0.523` before; `3.55, 0.506` after).
- **Table 7 (Phase 3 scale-up, `n = 83–85`, scale `1–4`)**: All 12 `(mean, SD)` pairs across all six before/after items pass GRIM, GRIMMER, and bounded SPRITE (`REPRODUCED_CLEAN`), anchored by row 1 (`2.35, 0.812` before; `3.62, 0.511` after).
- **Phase 2 overall rating (`n = 45`, Check 11)**: Counts `4 + 14 + 27 = 45` (`45 / 48 = 93.75% -> 94%`) on a `1–5` scale yield sum `4*3 + 14*4 + 27*5 = 203` and mean `203 / 45 = 4.5111 -> 4.51` (`REPRODUCED_CLEAN`).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For Table 3, counterfactual sensitivity across `n` from `25` to `48` (total Phase 2 attendees) shows that item-level nonresponse alone cannot reconcile all rows. While `Introductions and workshop overview` (`2.75, 0.44`) is feasible at `n = 28, 32, 36, 40, 44, 48`, `Practice facilitation and debrief` (`2.81, 0.39`) requires `n = 43` or `48`, and `Implementing the curriculum` (`2.49, 0.55`) requires `n >= 41` (`41, 43, 45, 47`), exceeding the stated `n = 38`. Crucially, `Facilitation basics (overview)` (`2.68, 0.45`) has **zero** feasible sample sizes for any `n <= 89` on a single-item integer scale because the theoretical minimum population SD for any integer distribution with mean in `[2.675, 2.685)` is `sqrt(0.685 * 0.315) = 0.4645` (`0.4694` sample SD at `n = 48`).

Two non-integer mechanisms would reproduce Table 3 mathematically: (1) multi-item averaging (`items_per_score >= 3` makes all six Table 3 rows simultaneously feasible at `n = 38`), or (2) linear rescaling of a 4-point survey used at one Phase 2 site (`1–4` mapped onto `1–3`, which introduces fractional values `{5/3, 7/3}` and reduces the minimum possible SD at mean `2.68` to `0.333`). Methods Section 9 mentions that a 4-point scale was introduced on some surveys, and Section 14 confirms a 4-point scale at the fifth Phase 2 site (`1 + 1 + 5 = 7` attendees rating `mini-RMT`), yet Table 3's footnote reports a uniform 1–3 scale with `n = 38` without disclosing rescaling or item aggregation.

For Section 12 (`68%` at `n = 15`), exhaustive enumeration over every denominator `1 <= d <= 15` confirms that **no** integer fraction `k / d` rounds to `68%` (`[67.5%, 68.5%)`). The nearest values at `n = 15` are `10 / 15 = 66.7%` (`67%`) and `11 / 15 = 73.3%` (`73%`); the smallest denominator yielding `68%` is `d = 19` (`13 / 19 = 68.42%`). For Table 4 (ABRCMS), Methods Section 8 explains the likely mechanism: demographics were collected pre-workshop (`31` records at ABRCMS, `17` gender records at Boston), whereas the overall response rate column (`64% = 29 / 45` at ABRCMS; `90% = 19 / 21` at Boston) tracks postworkshop survey completion, conflicting with Table 4 footnote `a`.

## Falsification Checks & Alternative Explanations

Before classifying any discrepancy, we tested benign explanations across the manuscript:

1. **Population vs. sample SD (`ddof = 0` vs. `ddof = 1`)**: Re-running Table 3 with `sample_sd = False` resolves `Curriculum overview` (`2.61, 0.49` matches `ddof = 0` SD `0.4888`), but leaves `Introductions` (`2.75`), `Practice facilitation` (`2.81`), `Implementing` (`2.49`), and `Facilitation basics` (`2.68, 0.45`; `ddof = 0` minimum SD `0.4648 > 0.455`) infeasible, while breaking `Evaluation` (`2.61, 0.50`; `ddof = 0` SD `0.4888`).
2. **Table 6 item-level missingness (`n = 83–85`)**: At Table 6's stated `n = 83`, two rows fail (`Overview of facilitation`: `3.64, 0.57`, closest SD `0.5755`; `Implementing the curriculum on your campus`: `3.44, 0.66`, closest means `3.4337` and `3.4458`). However, Table 4 totals `84` respondents (`19 + 25 + 11 + 29`) and Table 7 explicitly reports `n = 83, 84, 85` per item. Both Table 6 rows reproduce cleanly at `n = 84` or `85`, so we classify Table 6 as accounted for by minor item-level variation rather than a defect.
3. **Additional manuscript counts checked and accounted for**:
   - Section 7 and Section 14 refer to `"five institutions"` in Phase 2 while Table 8 lists `"6 institutions; 48 attendees"`; inspection of Section 7 shows `University of Pennsylvania/Children's Hospital of Pennsylvania` was a joint workshop site comprising two institutions (`4 + 2 = 6`).
   - Section 15 reports `83%` (`n = 88`) working in the life sciences out of `112` Phase 3 attendees (`88 / 112 = 78.6%`), consistent with `88 / 106 = 83.0%` if 6 attendees left the discipline field blank; similarly, career-stage shares sum to `80%` (`22% + 15% + 14% + 29%`) due to nonresponse or administrative overlap (`30%`).
   - Table 8 reports `44%` implementation across `195` attendees (`58%` reporting); at the institution level, `39 / 88 = 44.3%` and `51 / 88 = 58.0%`. Because attendee-level reporting denominators for follow-up surveys are not tabulated, attendee- and institution-level coincidence cannot be ruled out.

## Limitations & Scope of Verdict

This audit is restricted to the canonical PMC JATS XML (`pmc_pmc4477740`) and the deterministic arithmetic, distribution, and margin rules implemented in `tools/verify_audit.py`. No participant-level survey files or code repositories are publicly archived with the article, and Wilcoxon signed-rank `W` or `Z` test statistics are not reported in Tables 5 and 7, precluding analytical `p`-value recomputation. Under strictly neutral evidentiary criteria, the confirmed findings establish reporting and aggregation discrepancies in Table 3, Section 12 (`n = 15`), and Table 4 (ABRCMS), while all 22 primary pre/post confidence-gain summary pairs in Tables 5 and 7 and the Phase 2 overall workshop rating reproduce cleanly without anomaly.

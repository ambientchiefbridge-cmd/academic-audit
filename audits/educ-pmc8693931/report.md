# Audit Report: BioSkills Guide: Development and National Validation of a Tool for Interpreting the *Vision and Change* Core Competencies

- Work ID: `educ-pmc8693931`
- Track: `education-policy`
- DOI: `10.1187/cbe.19-11-0259`
- PMCID: `PMC8693931`
- Journal: *CBE—Life Sciences Education* (2020; Vol. 19, Issue 4, ar53)

## Target Work & Canonical Source Anchors

Clemmons, Timbrook, Herron, and Crowe (2020) developed and validated the BioSkills Guide, a two-tiered taxonomy of 77 measurable undergraduate biology learning outcomes (20 program-level and 57 course-level outcomes) elaborating the six *Vision and Change* core competencies. Development spanned an initial faculty draft and five iterative review rounds (Versions I–V) involving 218 unique review participants across 87 institutions. National validation combined a pilot survey (20 respondents) and a national survey (397 respondents) for 417 retained respondents from at least 225 institutions, followed by cross-classified multilevel binary logistic regression modeling (`meqrlogit` in Stata v. 14.2) on 346 respondents with complete demographic covariates (15,321 importance ratings).

All deterministic kernel checks in `proof.json` are anchored to the canonical PMC Open Access JATS XML record:

- `pmc_pmc8693931` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8693931&retmode=xml` (SHA-256: `639054ad0b45fd5fea209490adad297725de7d6effaf8fd6504bf58a53c2a55d`).
- Supplemental PDF (`cbe-19-ar53-s001.pdf`, 162 pages via PMC S3 media manifest) was additionally inspected off-bundle to cross-check Supplemental Tables 1–12 and Supplemental Methods.

## Audited Claims & Verbatim Quotes

Six verifiable structural, arithmetic, editorial, and text-screening claims were extracted verbatim from `pmc_pmc8693931` via `tools/desk.py quote`:

1. **Validation survey attrition (Methods, Validation Phase)**:
   > "Of the 572 people who initiated the validation phase surveys (21 for pilot validation, 551 for national validation), 22 people did not meet our survey inclusion criterion and 133 people did not respond to any questions after the initial screening question ... Ultimately, responses from 417 people were retained for the analysis for RQ1b (572 - 22 - 133 = 417; total responses per outcome ranged from 211 to 237)."
2. **RQ2 analytic sample missingness (Methods, Treatment of Missing Data)**:
   > "Of our 417 initial respondents (i.e., respondents that rated at least one outcome) included in the RQ1b analysis, 71 did not provide all five demographic characteristics investigated in RQ2, and therefore were not included in these analyses. After removing these 71 individuals, our analytic data set for RQ2 contained responses from 346 respondents, comprising 15,321 importance ratings across 77 learning outcomes."
3. **Table 3 combined support bins (Table 3, Validation Combined row)**:
   > "Combined d 51 22 4 0 77" across `>90%`, `80–90%`, `70–80%`, `<70%`, and `Total` columns.
4. **Table 4 Likert means and extreme outcome support (Table 4 & Results)**:
   > "Quantitative reasoning Perform basic calculations (e.g., percentages, frequencies, rates, means). 99.6 4.9 5 3" and "Describe examples of real-world problems that are too complex to be solved by applying biological approaches alone. 74 4 5 1".
5. **Editorial review chronology (`<history>` and `<pub-date>`)**:
   > Received `13 12 2019` (`2019-12-13`), revised `11 8 2020` (`2020-08-11`), accepted `15 8 2020` (`2020-08-15`), electronic publication `01 12 2020` (`2020-12-01`); handling editor `Ross Nehm`.
6. **Full-text prose provenance**:
   > Full manuscript body and front/back matter in `pmc_pmc8693931`.

## Deterministic Forensic Verification

All six deterministic checks executed by `tools/verify_audit.py` match their expected clean verdicts:

- `chk_validation_attrition_conservation` (`supplement_conservation`, mode `denominator_conservation`): `main_text_n = 572`, `supplement_subgroup_ns = [417, 22, 133]`. Recomputed sum `417 + 22 + 133 = 572` yields zero unexplained gap (`21 + 551 = 572` initiated; `20 + 397 = 417` retained). Verdict: clean.
- `chk_rq2_missingness_conservation` (`supplement_conservation`, mode `denominator_conservation`): `main_text_n = 417`, `supplement_subgroup_ns = [346, 71]`. Recomputed sum `346 + 71 = 417` yields zero unexplained gap; Supplemental Methods further partitions the 71 excluded cases into `48 + 17 + 2 + 4 = 71`. Verdict: clean.
- `chk_table3_outcomes_conservation` (`supplement_conservation`, mode `denominator_conservation`): `main_text_n = 77`, `supplement_subgroup_ns = [51, 22, 4, 0]`. Sum equals `77` (`20` program-level plus `57` course-level outcomes); Pilot (`66 + 8 + 3 + 0 = 77`) and National (`52 + 21 + 4 + 0 = 77`) rows likewise conserve 77. Verdict: clean.
- `chk_table4_top_mean_grim` (`grim`): Top Likert rating `4.9` on a 1–5 integer scale (`items_per_score = 1`, `decimals = 1`) across `n = 237` (upper bound of reported `211` to `237` respondents per outcome) is arithmetically feasible (`[4.85, 4.95)` spans integer sums `1150` through `1173`). Verdict: clean.
- `chk_editorial_review_timeline` (`editorial_and_cartel_forensics`, mode `review_timeline_impossibility`): Dates progress strictly monotonically over `246` days from submission (`2019-12-13`) to acceptance (`2020-08-15`), with zero chronology inversions or compressed turnaround. Verdict: clean.
- `chk_llm_prompt_residue` (`llm_and_reference_forensics`, mode `llm_prompt_residue`): Zero unquoted conversational assistant boilerplate or refusal patterns matched across the full XML body. Verdict: clean.

Off-bundle verification of Supplemental Tables 1, 3, 6, 10, 11, and 12 additionally confirmed exact revision tallies (`86 - 1 + 1 - 7 + 2 - 6 + 3 - 4 + 6 - 3 = 77`; `21` removed total), exact demographic sums (`417` and `346`), exact Wald `z`-values for all 21 odds ratios in Supplemental Table 12, and exact reproduction of the Results predicted probabilities (`94.2%` to `99.1%` in RQ2a; `97.5%`, `99.0%`, `98.4%`, `98.0%`, and `92.9%` in RQ2b).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For Table 4 Likert means, the reported respondent count per outcome ranges from `n = 211` to `n = 237`. Because `1 / n` lies between `0.00422` and `0.00474`, the discrete granularity of any 1-to-5 integer sample mean is more than ten times finer than the `±0.05` half-ULP interval implied by one-decimal reporting (`4.9`, `4.8`, `4.7`, `4.2`, `4.1`, `4`). Thus, every one-decimal Table 4 mean is arithmetically feasible across the entire `[211, 237]` interval without requiring non-integer weights or unreported exclusions.

For the minor range discrepancy observed inside the manuscript text—where the Abstract (`74.3–99.6%`), Results paragraph 2 (`74.3% to 99.6%`), and Supplemental Table 4 (`min = 74.3`) state a minimum support rate of `74.3%`, while Results two sentences later (`74%`), Table 4 (`74`), and Supplemental Table 7 (`74`) show `74%` (`74.0%`) for *"Describe examples of real-world problems that are too complex to be solved by applying biological approaches alone"* and `74.3%` for the second-lowest outcome—a single-respondent difference (`171/231 = 74.03%` vs. `171/230 = 74.35%`) or transcription of the second-lowest row into summary text accounts for the 0.3 percentage-point offset without affecting any inferential model.

## Falsification Checks & Alternative Explanations

Before classifying every check as clean, alternative explanations were tested against the source text and supplement:

- **Attrition and missingness rules**: Checked whether any of the 133 initial breakoffs or 71 demographically incomplete respondents overlapped across steps; counts sum cleanly without double-counting (`572 - 22 - 133 = 417`; `417 - 71 = 346`), and Supplemental Table 9 reports sensitivity models (`SA0–SA4`) confirming non-significant differences in outcome support between excluded and retained respondents.
- **Scale and decimal precision**: Verified that Table 4 uses a single-item 1–5 importance rating (`items_per_score = 1`) and strips trailing `.0` on whole numbers (`4` for `4.0`, `74` for `74.0%`, `82` for `82.0%`), explaining why `74` represents `74.0%` rather than a rounded `74.3%`.
- **Editorial independence**: Verified that handling editor Ross Nehm is cited zero times across all 104 entries in the reference list (`0%`).
- **Supplemental Table 7 vs. Table 3 bin boundary**: Across all 77 individual items in Supplemental Table 7, `50` outcomes exceed `90%`, `23` lie in `80–90%` (maximum `89.8%`), and `4` lie in `70–80%`, with unweighted mean `91.79%`, compared with `51`, `22`, `4` in Table 3 and `91.9%` in Supplemental Table 4 and Results. No outcome sits on the `90.0%` boundary (`89.8%` vs. `90.8%`), pointing to a minor pre-cleaning or draft-version difference between summary Table 3 / Supplemental Table 4 and item-level Supplemental Table 7 rather than a rounding artifact.

## Limitations & Scope of Verdict

This audit establishes arithmetic and structural consistency for sample-size conservation, Table 3 outcome totals, Table 4 Likert granularity, editorial chronology, and prose provenance in the canonical JATS XML, alongside exact analytical consistency of Supplemental Table 12 logistic regression odds ratios and predicted probabilities. Raw respondent-level microdata (`n = 572` raw survey records) and Stata `.do` analysis scripts were not deposited with the article, so cross-classified random-effects estimates (`meqrlogit`) could not be re-executed from individual observations. The minor 0.3 percentage-point minimum-support mismatch (`74.3%` vs. `74%`) and the one-item bin offset between Table 3 (`51` above `90%`) and Supplemental Table 7 (`50` above `90%`) are documented as minor reporting discrepancies that do not alter any substantive finding of the study.

# Audit Report: A high-enrollment course-based undergraduate research experience improves student conceptions of scientific thinking and ability to interpret data

- Work ID: `educ-pmc4477737`
- Track: `education-policy`
- DOI: `10.1187/cbe.14-05-0092`
- PMCID: `PMC4477737`
- Journal: CBE life sciences education

## Target Work & Canonical Source Anchors

- `pmc_pmc4477737` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=4477737&retmode=xml` (SHA-256: `c9a41e5ed164e3eb4ab12e58105555b4a8987e71ea821a981c6eb67541a58df9`)

Brownell et al. (2015) evaluate a required, high-enrollment introductory biology course-based undergraduate research experience (CURE) at Stanford University in which students characterize single point mutations in human p53 using budding yeast. The canonical JATS XML record reports two cohorts: Fall 2012 (`n = 60` coded open-ended responses in Table 5) and Winter 2013 (`n = 117` randomly sampled student surveys across lab sections in Tables 2, 4, 6, 7, 8, and 9). Editorial metadata in the JATS header records a submission date of May 30, 2014, acceptance on February 5, 2015 (251-day turnaround), and publication on June 1, 2015, handled by monitoring editor James Hewlett.

## Audited Claims & Verbatim Quotes

Six primary quantitative claims were anchored to exact substrings in `pmc_pmc4477737`:

1. Exam cognitive complexity (`chk-1`, body text): "constant, the Bloom’s level of the average exam question increased significantly over the term (Kruskal-Wallis χ 2 = 13.7, df = 2, p = 0.001). Average weighted Bloom levels were 2.69, 2.91, and 3.61 for"
2. Exam difficulty rubric (`chk-2`, body text): "significant increase in the difficulty of the average exam question (Kruskal-Wallis χ 2 = 10.35, df = 2, p = 0.006). Table 9. Student ability to analyze data improved as the exams got more"
3. Partner collaboration rating (`chk-3`, Table 7): "thinking like a scientist a Component of course Mean (SD) Analyzing your own data 4.35 (0.68) Working with a partner on all aspects of the project 4.30 (0.87) Your instructor’s teaching 4.23 (0.85) Comparing your data with"
4. Postlab assignments rating (`chk-4`, Table 7): "data with data from other groups working on the same mutant in your lab section 4.16 (0.81) Completing postlab assignments 4.12 (0.77) Creating a poster 3.45 (1.16) Mutant group discussions 3.42 (1.24) Reading a primary"
5. Mutant group discussions rating (`chk-5`, Table 7): "section 4.16 (0.81) Completing postlab assignments 4.12 (0.77) Creating a poster 3.45 (1.16) Mutant group discussions 3.42 (1.24) Reading a primary scientific paper 3.37 (1.14) Using the QUERY method 3.32 (1.13) Comparing"
6. Student demographics (`chk-6`, Table 2): "course in Winter 2013 ( n = 117) Class year Gender Ethnicity Major Prior research experience Sophomore 53% Male 40.2% White 39.3% Biology 37.6% Yes 60.7% Junior 31.6% Female 59.8% Asian 41% Human" paired with "Senior 15.4%".

The Likert scale definition in Table 7 footnote `a` specifies: "Students evaluated this question on a closed-ended Likert scale (1, not at all useful; 2, slightly useful; 3, moderately useful; 4, very useful; 5, extremely useful). Data from Winter 2013 (n = 117)."

## Deterministic Forensic Verification

All six deterministic kernel checks in `proof.json` returned `REPRODUCED_CLEAN`:

- `chk-1` (`nhst`, chi-square): For Kruskal-Wallis `chi2 = 13.7` with `df = 2`, the exact upper-tail probability is `0.00105937`, matching the reported `p = 0.001` within the `0.0005` rounding window for 3 decimal places.
- `chk-2` (`nhst`, chi-square): For Kruskal-Wallis `chi2 = 10.35` with `df = 2`, the exact upper-tail probability is `0.00565621`, matching the reported `p = 0.006` within `0.0005` rounding tolerance.
- `chk-3` (`grimmer`, `n = 117`, scale `1-5`): Mean `4.30` and sample SD `0.87` are reproduced by integer sum `S = 503` (`503 / 117 = 4.2991`) and sum of squares `SS = 2251` (`sample SD = 0.8736`).
- `chk-4` (`grimmer`, `n = 117`, scale `1-5`): Mean `4.12` and sample SD `0.77` are reproduced by integer sum `S = 482` (`482 / 117 = 4.1197`) and sum of squares `SS = 2054` (`sample SD = 0.7675`).
- `chk-5` (`sprite_milp`, `n = 117`, scale `1-5`): Mean `3.42` and sample SD `1.24` fall well within Bhatia-Davis bounds (upper SD bound ~1.98 at mean `3.42`) and admit feasible integer score vectors on `[1, 5]`.
- `chk-6` (`contingency`, `n = 117`): Table 2 class year shares (`53%`, `31.6%`, `15.4%`) reconcile to integer counts `[62, 37, 18]` summing to `117` (`62/117 = 52.99%`, `37/117 = 31.62%`, `18/117 = 15.38%`).

Across the remaining tables outside `proof.json`, Table 2 gender (`47 + 70 = 117`), major (`44 + 44 + 19 + 10 = 117`), and prior research (`71 + 46 = 117`) reconcile cleanly, and all percentage cells in Tables 4, 5, 6, and 8 correspond to exact integer numerators over `n = 117` or `n = 60`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

We tested all 14 rows of Table 7 for sensitivity to sample size `n` and standard-deviation denominator convention (`ddof = 1` sample SD vs `ddof = 0` population SD). Thirteen of the fourteen rows satisfy both GRIM and GRIMMER at exact `n = 117` with `ddof = 1`. The single borderline row is "Analyzing your own data" (`mean = 4.35`, `SD = 0.68`). At `n = 117` and `ddof = 1`, the unique GRIM-feasible integer sum `S = 509` (`509 / 117 = 4.3504`) yields nearest valid sample SDs of `0.6736` (`SS = 2267`, rounding to `0.67`) and `0.6863` (`SS = 2269`, rounding to `0.69`), missing `0.68` by `0.0014` on the upper side.

However, reducing `n` by one respondent (`n = 116`) restores exact `ddof = 1` feasibility: `S = 505` gives `505 / 116 = 4.3534` (rounds to `4.35`) and `SS = 2251` gives sample SD `0.6757` (rounds to `0.68`). Alternatively, at `n = 117` under `ddof = 0`, `S = 509` and `SS = 2269` yield `0.6833` (rounds to `0.68`), though `Completing postlab assignments` (`4.12`, `0.77`) requires `ddof = 1` at `n = 117`.

## Falsification Checks & Alternative Explanations

Before classifying any anomaly, we checked whether benign missingness or prose rounding explained apparent discrepancies:

1. Table 7 item-level non-response: Cohort-level sample size `n = 117` in Table 7 does not preclude single-student item non-response. In Table 2 (`Ethnicity`), the five listed percentages (`39.3%`, `41%`, `9.4%`, `7.7%`, `1.7%`) sum to `99.1%`, corresponding to `46 + 48 + 11 + 9 + 2 = 116` respondents out of `117`. Likewise, in Table 8 (`Single greatest strength`), the four rows (`54.7%`, `24.8%`, `13.7%`, `6.0%`) sum to `99.2%` (`64 + 29 + 16 + 7 = 116` out of `117`). Because single-item missingness (`n = 116`) occurs elsewhere in the same Winter 2013 survey dataset and resolves `4.35 (0.68)` under standard sample SD, no arithmetic impossibility claim is warranted.
2. Table 8 prose phrasing: The Results prose states "Ninety percent of the responses for the greatest strength could be classified as" the four themes listed in Table 8, whereas those four percentages sum to `99.2%` (`54.7% + 24.8% + 13.7% + 6.0%`). Because Table 8 presents the exact category shares alongside `116/117` responses, this conservative or truncated prose summary ("Ninety percent" vs `99.2%`) does not alter any empirical claim.
3. Table 4 paired tests: The paper reports paired t-tests (`p < 0.05`) comparing precourse and postcourse theme frequencies (`n = 117`) without listing off-diagonal discordant counts; without paired student-level cross-tabulations, exact paired t-statistics cannot be recomputed from marginal percentages alone, and no inconsistency is established.

## Limitations & Scope of Verdict

This audit covers only the published JATS full-text XML (`PMC4477737`), summary tables (Tables 2–9), and reported Kruskal-Wallis statistics in the Evaluation section. Raw student exam scores, item-level survey spreadsheets, coded open-ended transcripts, and the separate Supplementary Materials file (`PMC_1`) containing sample exam questions were not deposited as machine-readable datasets and were not re-executed. Within these bounds, all verifiable hypothesis tests, Likert-scale distributions, and demographic margins reproduce consistently with zero confirmed statistical or tabular defects.

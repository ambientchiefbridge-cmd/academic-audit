# Audit Report: Increased Preclass Preparation Underlies Student Outcome Improvement in the Flipped Classroom

- Work ID: `educ-pmc4710397`
- Track: `education-policy`
- DOI: `10.1187/cbe.15-02-0040`
- PMCID: `PMC4710397`
- Journal: CBE life sciences education

## Target Work & Canonical Source Anchors

This audit examines *Increased Preclass Preparation Underlies Student Outcome Improvement in the Flipped Classroom* by David Gross, Evava S. Pietri, Gordon Anderson, Karin Moyano-Camihort, and Mark J. Graham, published in *CBE—Life Sciences Education* (Vol. 14, No. 4, ar36, December 2015; DOI `10.1187/cbe.15-02-0040`, PMCID `PMC4710397`). The study evaluates a 5-year quasi-experimental transition in an upper-division biochemistry physical chemistry course at the University of Massachusetts–Amherst, comparing three academic years of a standard lecture format (2007–2008, 2008–2009, 2009–2010; Table 1 enrollments of 79, 88, and 78, summing to 245) with two academic years of a flipped classroom format (2011–2012 and 2012–2013; Table 1 enrollments of 111 and 133, summing to 244). Outcomes include three written exams, Online Web Learning (OWL) homework attempts and accuracy binned across five weeks relative to each exam (-2, -1, 0, +1, +2), preclass lecture video accesses, and end-of-course student evaluations. Statistical analyses were performed in IBM SPSS version 19.

- `pmc_pmc4710397` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=4710397&retmode=xml` (SHA-256: `92fff7d5f4c0b69bba479e352602e66786c657cc595fb40ab8cdeb49bb9220d1`)
- JATS editorial metadata (`front/article-meta/history`): received `2015-02-21`, revised `2015-07-20`, accepted `2015-07-28`, published `2015-12-01` (157-day review turnaround; handling editor Mary Lee Ledbetter).

## Audited Claims & Verbatim Quotes

Every audited numeric claim below was extracted verbatim from the canonical JATS XML via `tools/desk.py quote educ-pmc4710397`. Notice that in the JATS XML, several `F` test statistics omit the comma inside the parenthesized degrees of freedom (e.g., `F (2437)` for `F(2, 437)` and `F (1249)` for `F(1, 249)`), which bypassed regex-based automated pre-screening and required direct manual extraction.

1. **Stated total sample size (Results)**:
   > "Details of course elements across five student cohorts totaling 464 students (36% female) are described in Table 1 ."
2. **Gender × Class Type × Exam 3-way interaction (Methods, Description of Gender Analysis)**:
   > "We ran a 2 (class type) × 2 (gender) × 3 (exam) mixed-model ANCOVA, again controlling for GPA, F (1438) = 441.68, p < 0.001, partial η 2 = 0.502. Although, there was not a significant interaction between class type, gender, and exam, F (2437) = 1.71, p = 0.31, partial η 2 = 0.005, we still examined whether gender differences emerged across each class type and the three exams."
3. **Homework accuracy 5-week mixed-model ANCOVA (Methods & Results)**:
   > "To analyze accuracy at answering the online questions, we ran a mixed-model ANCOVA, controlling for GPA, F (1249) = 56.94, p < 0.001, partial η 2 = 0.186."
   > "Third, students in the flipped class more accurately answered homework problems on average than students in the standard class ( F (1, 249) = 5.84, p < 0.02, partial η 2 = 0.023)."
4. **Headline exam ANCOVA, attempts ANCOVA, GPA moderation, and mediation (Results)**:
   > "Averaging across all three exams, the flipped class shows an average 11.6% improvement when compared with the standard course ( F (1440) = 59.91, p < 0.001, partial η 2 = 0.12)."
   > "Students in the flipped class attempted online homework questions more often, F (1, 445) = 38.41, p < 0.001, partial η 2 = 0.08 ( Figure 2A )."
   > "This was indicated by a significant interaction between GPA and class type predicting both attempts ( t (444) = -2.68, p < 0.01) and accuracy ( t (443) = -2.17, p < 0.04)..."
   > "We found evidence of mediation both using a traditional Sobel test (Sobel’s z = 3.24, p < 0.01; Baron and Kenny, 1986 )..."

## Deterministic Forensic Verification

All six deterministic checks in `proof.json` were evaluated by the repository's forensic kernel against the canonical JATS XML. Two NHST checks confirmed verifiable discrepancies (`chk-1` and `chk-2`), while four checks covering headline exam and attempt outcomes, p-curve evidential adequacy, and review chronology reproduced cleanly (`chk-3` through `chk-6`):

- **`chk-1` (`nhst`, `MINOR_NHST_DRIFT`)**: For the 3-way interaction `F(2, 437) = 1.71`, the exact analytical upper-tail F p-value is `0.18207376`, which deviates by `+0.127926` from the reported `p = 0.31` (more than 25 times the `0.005` rounding bound). Because both `0.182` and `0.31` exceed `alpha = 0.05`, the non-significance decision does not flip, classifying the discrepancy as `MINOR_NHST_DRIFT`.
- **`chk-2` (`nhst`, `DF_SAMPLE_SIZE_MISMATCH`)**: For the 5-week online homework accuracy ANCOVA (`F(1, 249) = 5.84, p < 0.02`, exact `p = 0.01638565`; GPA covariate `F(1, 249) = 56.94, p < 0.001`), the error degrees of freedom `df2 = 249` under a 2-group, 1-covariate model (`3` parameters) correspond to an analyzed sample of `N = 249 + 3 = 252`. Against the stated sample of `464` students in Results (`expected_df = 461`), `212` students (`45.7%`) are absent without disclosure (`DF_SAMPLE_SIZE_MISMATCH`).
- **`chk-3` (`nhst`, `REPRODUCED_CLEAN`)**: The headline exam-score class-type main effect `F(1, 440) = 59.91, p < 0.001` yields exact `p = 6.87e-14` and `partial eta2 = 0.1198` (matching reported `0.12`).
- **`chk-4` (`nhst`, `REPRODUCED_CLEAN`)**: The homework-attempts class-type main effect `F(1, 445) = 38.41, p < 0.001` yields exact `p = 1.31e-09` and `partial eta2 = 0.0795` (matching reported `0.08`).
- **`chk-5` (`evidential_fragility`, `REPRODUCED_CLEAN`)**: A Simonsohn p-curve across the six focal significant tests (`F(1, 440) = 59.91`, `F(1, 445) = 38.41`, `F(1, 249) = 5.84`, `t(444) = -2.68`, `t(443) = -2.17`, `z = 3.24`) exhibits strong right-skew (`chi2 = 103.9864`, `p_right_skew < 1e-12`), zero left-skew clustering (`p_left_skew = 0.9951`), and adequate power relative to a 33%-power baseline (`p_inadequate_33 = 0.9139`).
- **`chk-6` (`editorial_and_cartel_forensics`, `REPRODUCED_CLEAN`)**: The JATS peer-review timestamps show monotonic progression across `157` days from receipt (`2015-02-21`) to acceptance (`2015-07-28`) and publication (`2015-12-01`).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For `chk-1` (`F(2, 437) = 1.71, p = 0.31, partial eta2 = 0.005`), the partial eta-squared identity `(F * df1) / (F * df1 + df2)` provides an independent internal constraint. Evaluated at `F = 1.71`, `partial eta2` equals `0.00777` for `df2 = 437` and `0.00390` for univariate `df2 = 874`, neither of which rounds to `0.005`. By contrast, substituting `F(2, 437) = 1.17`—a single-pair digit transposition of `.71` and `.17`—yields `p = 0.3113` (rounding to `0.31`) and `partial eta2 = 2.34 / 439.34 = 0.00533` (rounding to `0.005`). Thus, the reported `p = 0.31` and `partial eta2 = 0.005` are mutually consistent with `F = 1.17`, whereas the printed `F = 1.71` is inconsistent with both.

For `chk-2` (`df2 = 249`, `N = 252`), comparison across the paper's other analyses isolates the likely structural mechanism. The 5-week attempts ANCOVA (`df2 = 445`, `N = 448`), the exam ANCOVA (`df2 = 440`, `N = 443`), and the 2-week pre-exam accuracy moderation regression (`t(443) = -2.17`, 4 parameters, `N = 447`) all retained between `443` and `448` students. Only the 5-week repeated-measures accuracy ANCOVA dropped to `252` students. Because homework accuracy equals correct attempts divided by total attempts, any student with zero attempts in any single week (-2, -1, 0, +1, or +2) has an undefined weekly accuracy value; Figure 2A shows that Standard-cohort students averaged roughly 5 attempts in Week +1, implying substantial zero-attempt weeks that trigger silent listwise case deletion in SPSS GLM Repeated Measures.

Three additional unflagged inconsistencies were observed in the XML text: (a) Table 1 cohort enrollments sum to `79 + 88 + 78 + 111 + 133 = 489`, exceeding the `464` total stated in Results by 25 students; (b) the within-subjects Exam ANCOVA reports `df2 = 439` in Methods (`F(2439) = 25.41` and `1.45`) versus `df2 = 440` in Results (`F(2440) = 25.41` and `1.45`), while the reported `partial eta2` values (`0.055` and `0.003`) correspond to univariate `df2 = 880` (`2 * 440`: `0.0546` and `0.00328`); and (c) Results twice prints `p > 0.05` where Supplemental Table S1 states `P < 0.05` for statistically different paired cohorts.

## Falsification Checks & Alternative Explanations

Before classifying `chk-1` and `chk-2`, benign statistical and reporting explanations were tested:

1. **Sphericity corrections and univariate vs. multivariate degrees of freedom (`chk-1`)**: Under SPSS repeated-measures output, univariate `df2 = 2 * 437 = 874` at `F = 1.71` gives `p = 0.1815`. Across all possible Greenhouse-Geisser or Huynh-Feldt sphericity adjustments (`epsilon` in `[0.5, 1.0]`, spanning `F(1, 437) = 1.71` to `F(2, 874) = 1.71`), the analytical p-value remains strictly bounded within `[0.1815, 0.1917]`, ruling out sphericity adjustment as an explanation for `p = 0.31`. F-tests are inherently upper-tail tests, ruling out one- versus two-tailed ambiguity.
2. **Declared exclusions or missing-data disclosures (`chk-2`)**: The full JATS XML and all 41 pages of the Supplemental Material PDF (`supp_14.4.ar36_CombinedSupMats.pdf`) were searched for attrition, missingness, consent opt-out, or exclusion rules. The sole declared exclusion in the entire study applies to Figure 5A ("This plot excludes the 14 students who did not access the video lectures"). No listwise-deletion or missing-accuracy rule is disclosed for the 5-week accuracy ANCOVA (`N = 252`).
3. **Subgroup or covariate adjustment (`chk-2`)**: Adding gender or section indicators cannot explain `df2 = 249`; the Gender ANCOVA had `df2 = 438` (`N = 442`), and the Accuracy ANCOVA description explicitly specifies only `class type` as the between-subjects factor and `GPA` as the single covariate (`3` parameters total).

## Limitations & Scope of Verdict

This audit verified all NHST statistics, degrees of freedom, partial eta-squared identities, p-curve evidential adequacy, and JATS editorial metadata available in the canonical JATS XML (`pmc_pmc4710397`) and inspected the publisher's Supplemental Material PDF solely to confirm the absence of undisclosed exclusion rules. Individual-level student exam scores, OWL attempt logs, and video access records are not publicly deposited ("The raw data analyzed in this paper can be obtained from the authors"), precluding raw-data re-execution (`reexecution_sandbox`) or exact recalculation of the 5-week accuracy ANCOVA without listwise deletion. The headline findings of higher exam scores (`F(1, 440) = 59.91`), higher homework attempts (`F(1, 445) = 38.41`), GPA moderation, and mediation reproduced cleanly; the confirmed discrepancies concern the `p = 0.31` drift in the non-significant 3-way gender interaction (`chk-1`) and the undisclosed 45.7% sample-size reduction in the 5-week homework accuracy ANCOVA (`chk-2`).

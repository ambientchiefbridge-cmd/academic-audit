# Audit Report: The Parkinson's progression markers initiative (PPMI) – establishing a PD biomarker cohort

- Work ID: `alzh-pmc6292383`
- Track: `alzheimers-neuro`
- DOI: `10.1002/acn3.644`
- PMCID: `PMC6292383`
- Journal: Annals of Clinical and Translational Neurology

## Target Work & Canonical Source Anchors

The audited article is a 2018 baseline report for the Parkinson's Progression Markers Initiative (PPMI) cohort. It describes 423 untreated Parkinson's disease (PD) subjects, 196 healthy controls (HC) and 64 subjects with scans without evidence of dopaminergic deficit (SWEDD). The report contains six tables: demographics (Table 1), clinical, nonmotor and symptom-count comparisons (Table 2), dopamine transporter binding ratios (Table 3), CSF biomarkers (Table 4), and two regression tables for MDS-UPDRS total score and contralateral putamen binding (Tables 5 and 6).

Canonical sources used:

- `pmc_pmc6292383` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6292383&retmode=xml` (SHA-256: `eee834af00df21806184081f1cbb1a7a7c2f9e44b6a8d2f8295be20bf4110d76`)
- `ctgov_nct01141023` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT01141023` (SHA-256: `4cb00da21b5f0f44c75f8609ae0e136e8d1187adeddf3bedff7d3d9bf0f47520`)

The article's supplementary material (Table S1 and Figure S2) was not retrieved, so statements that rely on it are not checked. The registry record was cached but was not compared with the paper's enrollment or outcome statements in this audit.

## Audited Claims & Verbatim Quotes

Claim 1, the symptom-count row for PD subjects. The printed row reads "4 26 (9%)" under "Number of initial PD symptoms" with the PD column headed "PD Subjects (N = 423)". Twenty-six divided by 423 is 6.15%, which does not round to the printed 9%.

Claim 2, the education comparison. The printed row reads "Education 0.59 <0.01 <13 years 76 (18%) 29 (15%) 18 (28%)" with "≥13 years 347 (82%) 167 (85%) 46 (72%)". The Results narrative states: "education levels were significantly lower, among SWEDD compared to PD subjects."

Claim 3, the SWEDD screening flow. The Results state: "Of the 81 subjects with a SWEDD, 64 (79%) agreed to enroll in PPMI, and 16 declined participation following screening."

Claim 4, the methods for categorical comparisons. The Statistical analysis section states: "T ‐tests or Chi‐square were used for pairwise comparisons of demographic, clinical, and imaging data in PD, HC, and SWEDD subjects."

Claim 5, the gender and ethnicity comparisons, which reproduce: "Gender 0.77 0.64 Male 277 (65%) 126 (64%) 40 (63%) Female 146 (35%) 70 (36%) 24 (38%)".

Claim 6, the abstract and results statements on DAT reductions. The abstract states that PD subjects showed "45% and 68% reduction in mean striatal and contralateral putamen Specific Binding Ratios". The mean striatum is not printed as a row of Table 3; it was recomputed as the mean of the four printed regional means (44.96%). The contralateral putamen reduction computes to 67.72% from the printed means (rounding bounds 67.69% to 67.75%), consistent with the Results statement of 67.8%.

## Deterministic Forensic Verification

Scope of what was run. Printed percentages: 72 entries were recomputed against their printed counts and denominators (69 in Tables 1 and 2, 3 in the text). Of these, 70 reproduce under conventional half-up rounding. Two do not: the PD symptom-count cell 26 (9%) in Table 2, and the text statement "81 (16%)" against the printed 570 screened. The text percentage reproduces on 504 (423 enrolled PD plus 81 SWEDD), the denominator the Discussion defines for its 16% figure, so it is not sealed.

Printed p-values from categorical comparisons: 17 were recomputed with Pearson chi-square, Yates, Fisher exact and likelihood-ratio forms. Eleven reproduce: gender (2), ethnicity (2), Hoehn and Yahr (2), family history PD versus HC, Epworth sleepiness (2), and RBD (2). Two education p-values do not reproduce under any of these forms, and the paper does not state whether a t-test or a chi-square was used for education, so they are not sealed. Two race p-values and one family-history p-value reproduce only when categories are collapsed (White versus all others; any family history versus none), a choice the paper does not state, so they are not sealed. The PD versus SWEDD symptom-count p of 0.04 does not reproduce on the printed counts (Pearson p = 0.065) and cannot be bound as a single kernel input because its 3-to-5-symptom group is a three-term sum (209 + 26 + 3); it is listed as unsealed.

Regression p-values (Tables 5 and 6): the printed estimate and standard error were used with a normal approximation and rounding bounds for 22 univariate and 6 multivariable Table 5 p-values, and for the Table 6 p-values that had printed estimates and standard errors. All reproduce except the multivariable Table 5 row for QUIP (printed p = 0.059; normal-approximation range 0.0576 to 0.0580). That row reproduces at degrees of freedom of about 200 or more (t-distribution p of 0.0592 at df 200, 0.0587 at df 400), and the paper does not print its degrees of freedom, so it is not sealed. Table 6 rows whose estimates are printed below 0.0001 cannot be tested.

Denominators and sums. The SWEDD screening sentence (64 + 16 = 80 versus 81) and the Table 2 PD symptom counts (0 + 37 + 138 + 209 + 26 + 3 = 413 versus N = 423) were tested. The flow for PD (423 + 30 + 36 + 81 = 570), HC (196 + 31 + 14 = 241) and sites (553 + 124 + 6 = 683) closes. The Table 3 subgroup sizes (419, 193, 62) close against 683 after the footnoted exclusions, but the footnote counts are in words, so the check is not bound and is not sealed.

Welch t-tests were recomputed from the printed Table 3 means, standard deviations and n for all eight PD comparisons against HC and SWEDD. All give p below 0.01, consistent with the printed "<0.01" entries, and are not sealed. Age p-values (Table 1) and continuous p-values in Table 2 and the Mann-Whitney p-values in Table 4 cannot be recomputed because the tables print means, ranges and SDs but no per-group distributions or ranks.

Sealed checks: 4 in total, 1 finding and 3 passing. The finding is the PD symptom-count percentage (Table 2). The passing checks are the gender and ethnicity p-values for PD versus HC (Table 1) and the RBD p-value for PD versus SWEDD (Table 2).

Checks on the PD symptom-count row: the single printed cell 26 (9%) fails on N = 423 and on the block sum 413 (26/413 = 6.3%). Its printed percentage and the other PD rows are consistent with a count of 36 (36/423 = 8.5%, rounding to 9%).

Checks that were run and not sealed, with reasons:

- Education p-values (Table 1): on the two printed categories, PD versus HC gives Pearson p = 0.33 (printed 0.59) and PD versus SWEDD gives 0.055 (printed <0.01). Yates, Fisher and likelihood-ratio forms do not match either. The Methods name "T ‐tests or Chi‐square" without assigning one to education, and a t-test on years of schooling cannot be recomputed because no mean is printed. The test is unstated, so the result is not deterministic. The Results sentence that education was significantly lower in SWEDD subjects is supported by the printed p but not by a chi-square on the printed counts.
- SWEDD screening sentence (Results): 64 agreed and 16 declined, which is 80 of 81. The paper does not say that these two groups cover everyone. The PD and HC sentences each list an excluded group as well, and no such count is given for SWEDD.
- PD symptom-count column (Table 2): the counts sum to 413 against N = 423. The paper does not state that every subject has a count, so the sum itself is unsealed; the percentage in the row is sealed.
- Race p-values (Table 1): the printed 0.85 and 0.41 match a chi-square on White versus all other categories (0.852 and 0.406). The four-category chi-square gives 0.027 and 0.771. The categories behind the printed values are not stated, so the result is not deterministic.
- Family history p-value PD versus SWEDD (Table 1): the printed 0.14 matches a chi-square on any family history versus none (0.138). The three-category chi-square gives 0.087. Categories are not stated.
- Symptom-count p-value PD versus SWEDD (Table 2): the printed 0.04 does not match the printed counts (0.065). The derived 3-to-5 symptom total is a three-term sum that the gate cannot bind. Reported unsealed with its computed values.
- Multivariable QUIP p-value (Table 5): consistent at degrees of freedom of about 200 or more; the df is not printed.
- Denominator of the HC ESS and Hoehn and Yahr rows (Table 2): percentages reproduce on 196 (171/196 = 87.2%, 24/196 = 12.2%; 193/196 = 98.5%, 2/196 = 1.0%), but the counts sum to 195 and the footnote records one HC subject missing the ESS and Hoehn and Yahr items. The base of the printed percentages is not stated, so they are not sealed.
- CSF acquisition statement: the paper states that CSF was acquired from more than 97% of subjects. Table 4 prints missing-analyte counts of up to 29 of 683 (T-tau), which is not the same quantity as acquisition and cannot be compared without the lumbar-puncture records.
- HC eligibility: the Methods exclude HC with a MoCA total of 26 or less, and the Discussion says HC were "not eligible if MoCA was <27". Table 2 prints an HC MoCA minimum of 26. This is an eligibility rule, not a kernel-testable number, so it is reported rather than sealed.
- Abstract statement "P < 0.03" for alpha-synuclein against the printed 0.03 for SWEDD: a printed p of 0.03 is consistent with a value below 0.03 at that rounding, so it is not a finding.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The symptom-count finding is a single printed cell. Recomputed at N = 423, 26 gives 6.15%. The printed 9% requires a count of 36 to 40. The PD column of Table 2 sums to 413 against N = 423; replacing the printed 26 with 36 closes that sum to 423 and gives 8.51% for the row, which rounds to 9%. The row is therefore consistent with a one-digit difference in the printed count, and the printed percentages of the other PD rows (9%, 33%, 49%, 1%) reproduce on N = 423 without any change.

The education p-values matter more for interpretation, because the Results call the SWEDD difference significant. On the printed categories the PD versus SWEDD chi-square gives p = 0.055. Two other rows of Table 1 (race and family history) reproduce only on groupings that differ from the printed rows, which shows that the printed rows are not always the data that were tested. The education values are therefore reported and not sealed.

The SWEDD sentence leaves one subject unaccounted for. The printed 79% is 64 of 81 (79.0%), so the total of 81 is consistent with its percentage.

The headline quantities are not affected by this finding. The cohort sizes (423, 196, 64), the PD single-feature proportion (37 of 423, 8.7%), the dopamine binding reductions (about 45% and 67.7%) and the CSF means for tau, p-tau and alpha-synuclein all reproduce from the printed tables.

## Falsification Checks & Alternative Explanations

The sealed finding was rerun under the benign alternatives that the paper does not rule out.

For the symptom-count percentage, the alternative denominators tested were the PD block sum (413) and the overall N (423). Neither gives 9% for 26. The alternative that a 26 in the table is a single-digit difference from 36 is the only one that closes the sum and the percentage together. No footnote in Table 2 states that initial-symptom counts are missing for any PD subject; the only Table 2 PD missing-data footnote lists MDS-UPDRS total, STAI and QUIP for one subject.

For the two education p-values, the open alternative is a t-test on years of education, which the Methods allow. For the SWEDD sentence, the open alternative is one subject who was excluded rather than declining. Neither can be ruled out from the printed text, so neither is sealed.

Statements that were not sealed rest on alternatives the paper does not specify: the test behind the education p-values, the categories behind the race and family-history p-values, the degrees of freedom of the multivariable QUIP model, and the base of the HC percentages for the ESS and Hoehn and Yahr rows. Each is listed in the deterministic section with the values it gives.

## Limitations & Scope of Verdict

This verdict covers the article's printed tables and the Results and Methods text that was cached. The supplementary material, including Table S1 (the discriminant analysis with 97.4% accuracy) and Figure S2 (scatterplots), was not retrieved. The registry record and its enrollment and outcome fields were cached but not compared. Mann-Whitney p-values in Table 4 and the age and continuous-variable p-values in Tables 1 and 2 cannot be recomputed from the printed summaries. Regression p-values use a normal approximation unless a degrees-of-freedom value is printed. Gate-level verification of the numbers depends on the cached JATS text, which is the same text the source snapshot records.

# Audit Report: Listening Effort Is Not the Same as Speech Intelligibility Score.

- Work ID: `appl-pmc8287270`
- Track: `applied-econ`
- DOI: `10.1177/23312165211027688`
- PMCID: `PMC8287270`
- Journal: Trends in Hearing (2021)

## Target Work & Canonical Source Anchors

- `pmc_pmc8287270` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8287270&retmode=xml` (SHA-256: `f08a67fdd62a4815ef13e6dd3dc2e4e1b31af9c3245a3deec8c42a4cab99b8fd`)

The paper reports two experiments on pupil dilation during sentence perception. This audit covers the linear mixed-effects tables for Experiment 1 (Table 2, analysis window 1, and Table 3, analysis window 2). The Participants section states 20 young adult listeners with normal hearing thresholds. The printed quantities in those tables are coefficient estimates, standard errors, degrees of freedom, t values, and p values. The methods section states that each window was modeled with a maximal subject-level random-effects structure, and the table notes state that the degrees of freedom were estimated with the Satterthwaite approximation. No counts or percentages from Experiment 1 were used.

## Audited Claims & Verbatim Quotes

The text reports one of the audited coefficients with its statistics. The Results section states that intact target words "elicited less overall pupil dilation than those with mispronounced words ( Table 2 , β4, t = -2.72, p = .015)". The corresponding Table 2 row reads "β4 Type-Intact -0.015 0.005 16.00 -2.72 .015". Table 2 row β6 reads "β6 Linear:Type-Intact -0.016 0.007 16.00 -2.14 .048". Table 3 row β11 reads "β11 Linear -0.023 0.010 15.98 -2.35 .032", and Table 3 row β13 reads "β13 Type-Intact -0.007 0.003 16.02 -2.41 .028". These four rows are the coefficient tests audited below. Each row was located with `desk.py quote`, and the verified source locators are stored in `proof.json`.

## Deterministic Forensic Verification

Four `regression_consistency` checks were run. Each check compares the printed estimate and standard error (both printed to three decimals) with the printed t value, and compares the printed p value with a two-tailed p computed from the printed t value and the printed degrees of freedom. All values below were computed for this audit. The printed values are the table entries. The derived values are the estimate divided by the standard error, and the two-tailed p computed from the printed t with the printed df. The rounding bounds on the derived ratio come from moving each printed estimate and standard error by half a unit in its third decimal (plus or minus 0.0005).

Row β4 (Type-Intact, window 1): printed t = -2.72, printed p = .015. Derived ratio -3.00, rounding bounds [-3.44, -2.64], which contain the printed t. Derived two-tailed p at df 16 is 0.0151, which rounds to the printed .015. Verdict: consistent.

Row β6 (Linear:Type-Intact, window 1): printed t = -2.14, printed p = .048. Derived ratio -2.29, rounding bounds [-2.54, -2.07], which contain the printed t. Derived p at df 16 is 0.0481, which rounds to the printed .048. Verdict: consistent.

Row β11 (Linear, window 2): printed t = -2.35, printed p = .032. Derived ratio -2.30, rounding bounds [-2.47, -2.14], which contain the printed t. Derived p at df 15.98 is 0.0319, which rounds to the printed .032. Verdict: consistent.

Row β13 (Type-Intact, window 2): printed t = -2.41, printed p = .028. Derived ratio -2.33, rounding bounds [-3.00, -1.86], which contain the printed t. Derived p at df 16.02 is 0.0283, which rounds to the printed .028. Verdict: consistent.

Because the printed estimates and standard errors carry only three decimals, the rounding bounds on the derived ratio are wide for the smaller coefficients. The check therefore confirms that the printed t and p values are arithmetically consistent with the printed estimate and standard error. It does not establish the exact values of those quantities.

Whole-row duplication was checked across Table 2 and Table 3. No two rows share the same value tuple, so no cloned-tuple finding is raised.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism diagram shows the path used for each check: the printed row is located in the source, the estimate and standard error are divided to give a derived ratio, and the t value and p value are compared with the printed entries. No counterfactual value is asserted for any row. The sensitivity statements above are limited to the rounding bounds computed from the printed digits. No values were read from a figure image, and no derived value in this report comes from a figure.

## Falsification Checks & Alternative Explanations

The first alternative explanation is that the printed p values were computed with a different degrees-of-freedom rule. The table notes name the Satterthwaite approximation, and the df values in the rows are printed as 15.98 to 16.02. Using the printed df, every audited p value matches. A different df convention would change the derived p values, so the match is evidence that the printed df and printed p values are mutually consistent, not proof of the exact df used.

The second alternative is that the printed estimates and standard errors were rounded before being combined. The rounding bounds above address this. Every audited row remains consistent under plus or minus half a unit in the third decimal of the estimate and standard error.

The third alternative is that the text summary of the omitted terms could be checked against the printed tables. The Results section reports that the omitted terms all have absolute t below 0.8 and p above .4. The model output for those terms is not printed, so that statement cannot be recomputed and is not counted here.

## Limitations & Scope of Verdict

The verdict covers four coefficient rows from Experiment 1, which are the rows that carry both a printed t value and a printed p value. It does not cover the other coefficient rows, the random-effects variance-covariance matrices, or the Experiment 2 analyses. The raw listener-level data are described in the paper as available on request, and no raw data were available to this audit, so the models were not refit. The audit recomputed the arithmetic relationship among printed values only.

The sample of 20 listeners is taken from the Participants section and was not verified against any other source. The degrees of freedom are printed as values near 16 across all rows, and this audit did not test whether the Satterthwaite calculation produces those values for this model. No discrepancy was counted in the audited rows. Discrepancies that were not counted are listed in the auditor's return message and are not findings.

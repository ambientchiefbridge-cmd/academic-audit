# Audit Report: Dashboard Intervention for Tracking Digital Social Media Activity in the Clinical Care of Individuals With Mood and Anxiety Disorders

- Work ID: `psyc-pmc12604431`
- Track: `psych-behavior`
- Journal: JMIR Mental Health (2025), randomized trial
- PMCID: `PMC12604431`

## Target Work & Canonical Source Anchors

The paper reports a randomized trial of a clinician-facing dashboard that displays patients' digital social media activity, compared with treatment as usual (TAU), in patients with depression, anxiety or bipolar disorder. It reports 103 consenting patients, 97 randomized (49 to the dashboard arm and 48 to TAU) and 86 analysed. The primary outcome is the PHQ-9 score, with mediator outcomes (M-CICAS and WAI-SR) and a secondary outcome set (SF-36 MHC and GAD-7) described in the text.

The canonical source is the PMC JATS XML for PMC12604431, retrieved from NCBI E-utilities (`pmc_pmc12604431`, `jats_xml`, SHA-256 `96abc58248749b5064cf8daf347667e6aac3328b4032920ff52dd7809b6156a4`). Each quoted passage was matched against that cached XML, and the two tables were read as printed cell text. The supplementary material was not retrieved. Figure 1 (the CONSORT diagram) and Figure 2 (box plots) were not read, and no figure values are used anywhere in this bundle.

## Audited Claims & Verbatim Quotes

The baseline table reports sex, race, age band and diagnosis for each arm and in total. The Results text states the percentages for women (79.4%) and White participants (73.2%) among the 97 randomized patients. The enrollment flow reads: "A total of 103 patients were enrolled and provided consent," with 6 withdrawals before randomization and 11 withdrawals before evaluable data (4 Dashboard, 7 TAU), leaving 86 analysed.

The primary analysis is reported in two places that disagree. Table 2, Model 1 prints the treatment coefficient as -0.83 with SE 1.21 and P 0.49. The Results text reports the same coefficient as "βDifference=−.83; SE=1.31; P=.53". The Results text also gives the change-over-time interaction as "βInteraction=.007, SE=0.01, P=.48", while Table 2, Model 2 prints the same term with SE 0.012 and P 0.58.

The Table 2 footnote describes the modelling: "Models 1 and 2 are from mixed effects linear regression of the outcome as a function of the covariates shown."

## Deterministic Forensic Verification

Eight checks were sealed. Three are Table 1 percentage cells that do not reproduce from their printed counts and denominators. Three compare a value printed in Table 2 with the same value in the Results text, and all three differ. Two are text percentages that do reproduce.

Discrepancies sealed as findings:

- `chk-1`: Table 1, sex rows, Dashboard arm, Male 11 of 49 is printed as 22.5%. The exact value is 22.449%, which rounds to 22.4. The difference is 0.051 points, just above the half-unit of 0.05.
- `chk-2`: Table 1, sex rows, Dashboard arm, Female 38 of 49 is printed as 77.5%. The exact value is 77.551%, which rounds to 77.6 under either rounding convention. The difference is 0.051 points.
- `chk-3`: Table 1, race rows, Total column, Asian 5 of 97 is printed as 5.1%. The exact value is 5.155%, which rounds to 5.2. The difference is 0.055 points. Denominators of 98 and 99 would give 5.1, and neither is a group size in this paper.
- `chk-6`: Primary model, SE of the treatment coefficient (-0.83). Table 2 prints 1.21 and the Results text prints 1.31.
- `chk-7`: Primary model, P value of the same coefficient. Table 2 prints 0.49 and the Results text prints .53.
- `chk-8`: Treatment by time interaction (0.007), P value. Table 2 prints 0.58 and the Results text prints .48.

Passing checks sealed as REPRODUCED_CLEAN:

- `chk-4`: Results text, women 79.4% of 97 (77 in the Total column). The exact value is 79.38%, which rounds to 79.4.
- `chk-5`: Results text, White 73.2% of 97 (71 in the Total column). The exact value is 73.20%.

Rows run and sealed: 42 Table 1 percentage cells were recomputed by hand. Three do not reproduce (sealed as chk-1 to chk-3). One further cell, TAU "Other" 3 printed as 6.2%, is exactly 6.25% and matches only under half-to-even rounding; it was not sealed. The other 38 cells reproduce under half-up rounding. Eight Results-text percentages were recomputed, with two sealed (chk-4, chk-5). Seven Table 2 P values were checked against their printed beta and SE by z-statistic. All seven fall within rounding bounds of their printed beta and SE. The three t-tests in the Results text were checked by computing exact t-distribution P values from the printed t and degrees of freedom. Each printed P falls within rounding range of its t, so none was sealed as a discrepancy.

Notes on the table and text comparisons:

- Primary model, Table 2 Model 1 against the Results text. The table gives SE 1.21 and P 0.49; the text gives SE 1.31 and P 0.53 for the same coefficient. Each pair is internally consistent with its own z-statistic (-0.686 gives P 0.49; -0.634 gives P 0.53). `chk-6` and `chk-7` therefore describe one underlying disagreement. The non-significant decision holds under either version.
- Interaction term, Table 2 Model 2 against the Results text. The table's own beta and SE (0.007 and 0.012) give P between about 0.51 and 0.60, so the printed 0.58 is consistent. The text's P of .48 cannot be reproduced from the table's values. With the text's rounded SE of 0.01, a coefficient of 0.007 gives a z-statistic of 0.70 and P 0.48, so the text value may have been computed from the rounded SE.
- Table 1, Withdrew row. Its counts and percentages are identical to the Bipolar Disorder row (4, 7 and 11). The totals agree with the text, so this may be correct, but a transcription duplicate cannot be excluded from the source alone.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For each sealed Table 1 cell, the exact value was computed from the printed count and denominator and compared with the printed value at one decimal, using a half-unit tolerance of 0.05. Under those rules, the three mismatches are all just over the half-unit. For chk-1 and chk-2, the mismatch lies in a single arm's sex row. Both printed values in that row sum to 100, and the exact values also sum to 100, so the difference lies in the rounding of each value rather than in the total.

Each mismatch changes a descriptive percentage by 0.1 points and does not affect any test statistic reported in the paper. The Results text does not use these cells to support its conclusions. Sensitivity to the denominator was also tested: the three mismatches have no integer denominator in the group sizes of this study that reproduces the printed value.

For the primary outcome, the two printed versions differ in SE by 0.10 and in P by 0.04. The primary conclusion, no significant difference between arms, holds under either. The headline impact is therefore recorded as not affecting the headline. The disagreement is in the reported precision, not the direction or significance of the effect.

## Falsification Checks & Alternative Explanations

For each sealed percentage, alternatives were tested. A different denominator (the arm size or the total) was tested, and only the arm or total size named in the table header reproduces the printed count-based value. A different rounding convention was tested: half-up and half-even give the same result for the three mismatches, and half-even moves only the TAU "Other" cell, which was not sealed. A missing-data exclusion was considered, but no missing-data footnote is printed for Table 1, and footnote a describes only significance statements.

For the Table 2 disagreements, alternatives considered were a different model specification (the text names only a mixed effects linear regression, with no stated random-effects structure), a different follow-up time handling (the text says follow-up time was controlled for, which the table note does not clearly contradict), and a difference between analysis versions reported in different places. None of these can be tested from the printed material. The two printed pairs cannot both describe the same model fit.

For the t-tests in the Results text, the alternatives considered were a one-sided rather than two-sided test (the paper does not state tails, and the printed P values are consistent with two-sided tests), and a different degrees-of-freedom convention. Under the stated degrees of freedom, all three printed P values are reachable within rounding of their printed t. None is a finding.

## Limitations & Scope of Verdict

The verdict covers only printed numbers in the cached main text and the two tables as printed in the cached XML. The supplementary material, the CONSORT diagram, the box plots and the raw trial data were not retrieved or read. The mixed-model estimates cannot be recomputed without individual-level records, the random-effects structure, and the degrees-of-freedom method, none of which are printed.

Several claims in the paper are reported only as P > .05 without test statistics, including the baseline comparisons in the Table 1 footnote. Those cannot be checked. The Withdrew row in Table 1 may be a transcription duplicate, which the source alone cannot settle.

The sealed findings are three Table 1 percentages and three differences between Table 2 and the Results text. They do not test the validity of the intervention, the measurement instruments, the randomization procedure, or the clinical interpretation. The headline impact is recorded as not affecting the headline for the reasons given above.

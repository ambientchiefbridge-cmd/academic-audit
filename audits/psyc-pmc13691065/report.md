# Audit Report: A "growth mindset of mental health" intervention increases the likelihood of initiating self-help on a mental health app: a randomized controlled trial.

- Work ID: `psyc-pmc13691065`
- Track: `psych-behavior`
- DOI: `10.1038/s41746-026-03322-w`
- PMCID: `PMC13691065`
- Journal: NPJ digital medicine

## Target Work & Canonical Source Anchors

- `pmc_pmc13691065` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13691065&retmode=xml` (SHA-256: `5dfa88bae12b9dc2a753f785cbf919fdf7946202e9b442759dac536428e1c439`)

The target is a randomized controlled trial of a single-session growth-mindset intervention about mental health, compared with an active control, with outcomes on repeat engagement with self-help features of a mental health app. The analysed sample is 252 participants: 125 in the growth-mindset condition and 127 in the active control. Table 1 reports baseline descriptive statistics and intercorrelations. Table 2 reports baseline characteristics by condition. Tables 3 to 6 report logistic moderation models for repeat engagement with self-help, low-intensity, moderate-intensity and high-intensity features, each with three moderators (anxiety and depression, perceived stress, and positive mental well-being). The trial registration identifier is printed in the text, and the text states that registration occurred after the study began. The record lists two supplement files and four figures, which were not parsed in this pass. Precheck found no retraction notice or Crossref update for the target DOI.

## Audited Claims & Verbatim Quotes

The methods state that the outcomes were binary and that logistic regression was used: "Since the outcome variables are binary, logistic regression was used for analyses." The software sentence reads: "analyses were conducted in SPSS".

The Table 1 footnote reads: "Gender was coded as Male = 0, Female = 1." The coding of the three respondents listed as Others is not stated.

The sample size is stated as: "The final sample consisted of 252 participants."

Each regression check uses the row of the relevant table as its source locator. The Table 1 gender row (mean 0.450, SD 0.500) is the source of the bounded-distribution check below.

## Deterministic Forensic Verification

Rows run: 38 checks, all sealed. The 36 `regression_consistency` checks cover every non-constant row of Tables 3 to 6: the condition row, the moderator row and the condition-by-moderator interaction row for each of the twelve model blocks. The check recomputes the 95% interval from the printed beta and standard error on the normal reference and compares it with the printed lower and upper limits, and recomputes the two-sided p from the printed beta and standard error. All 36 reproduced within rounding. The twelve constant rows were not run. The printed values are the inputs; the normal-reference intervals and p-values are derived.

Rows near a threshold (reproduced, reported for the reader): the Table 3 perceived-stress interaction has a lower limit of 0.010 and p of 0.039; the Table 4 perceived-stress interaction has a lower limit of 0.009 and p of 0.040; the Table 5 perceived-stress interaction has a lower limit of 0.009 and p of 0.042; the Table 5 well-being interaction has p of 0.048 and an upper limit of -0.002; and the Table 5 anxiety interaction has p of 0.025.

The `contingency` check on Table 2 gender counts (Female 49 and 63, Male 74 and 63, Others 2 and 1 across the growth-mindset and active-control columns) recomputes an uncorrected Pearson chi-square p of 0.2287, which prints as 0.229. The column totals 125 and 127 are printed in the header; row totals are not printed.

The `sprite_milp` check on the Table 1 gender row depends on how the printed digits are read. At two-decimal rounding (0.45 and 0.50), which is the setting sealed here, a 0/1 variable can produce the pair. At three decimals (0.450 and 0.500 taken as exact to the last digit), the same kernel returns infeasible for n = 252 and for n = 249. The sealed check states the two-decimal assumption in its parameters.

Table 1 pooled checks (not kernel checks; no pooling mode exists in `desk.py`): age pools from Table 2 to mean 32.476 and SD 7.697, which print as 32.48 and 7.70. Anxiety and depression pools to mean 7.960 and SD 2.539. Lowering each printed Table 2 SD by its 0.005 half-unit gives 2.534, which prints as 2.53, so that row is consistent within input rounding. Perceived stress and positive well-being are also consistent within the one-decimal rounding of the Table 2 inputs.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The Table 2 counts give 112 female and 137 male respondents, 249 in all when the three respondents listed as Others are left out. Those counts give a mean of 0.4498 and a sample SD of 0.4985 (derived). Rounded to two decimals they are 0.45 and 0.50; with a zero appended they are the printed 0.450 and 0.500. Rounded directly to three decimals they would be 0.450 and 0.498.

The gap is therefore confined to the third decimal of the SD. A printed SD that is exact to three decimals would have to be at least 0.4995, and the largest sample SD for 249 values of 0 or 1 at this mean is 0.4985, a shortfall of 0.0010. Among all 252 respondents the same count gives a mean of 0.4444, so the printed mean also implies that the three Others were left out of this row, which the paper does not state. With Others coded as 2, the mean over 252 would be (112 + 6)/252 = 0.468, which does not match the printed mean.

## Falsification Checks & Alternative Explanations

The main alternative for the gender row is rounding. The other means and SDs in Table 1 are printed to two decimals (for example 32.48 and 7.70), while the gender row has three decimals and both of its values end in zero. That pattern is what two-decimal values with an added zero would look like. The paper does not say how the row was rounded, so this remains an assumption. Because it reproduces both printed values from the Table 2 counts, the row does not support a finding. A reader who takes the third decimal as meaningful should note that the pair is then not attainable.

The gender row is descriptive. The regression results do not depend on the Table 1 descriptive values, and the falsification field for each regression check is the logistic-regression methods sentence quoted above.

## Limitations & Scope of Verdict

The verdict covers the printed Tables 1 to 6 only. The overall repeat-engagement model, described as the primary analysis, is not printed in those tables, and the two supplement files and four figures were not parsed. The age t-test in Table 2 cannot be bound to a printed statistic. Constant rows were not run. The registration note is disclosed in the text and was not tested by a registry check. The overall verdict is REPRODUCED_CLEAN for the 36 regression rows, the gender chi-square and the gender mean and SD at two-decimal rounding.

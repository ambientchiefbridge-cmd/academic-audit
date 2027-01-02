# Audit Report: Advancing Pharmacological Treatments for Opioid Use Disorder (ADaPT-OUD): an Implementation Trial in Eight Veterans Health Administration Facilities.

- Work ID: `appl-pmc8722660`
- Track: `applied-econ`
- DOI: `10.1007/s11606-021-07274-7`
- PMCID: `PMC8722660`
- Journal: Journal of general internal medicine

## Target Work & Canonical Source Anchors

- `pmc_pmc8722660` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8722660&retmode=xml` (SHA-256: `4cd621f0bccf0b242ef255cf1d6725f850a2cc1219c385de41008c2dc89a5d97`)

The study is a pre-post, block-randomized implementation trial. Of 35 eligible Veterans Health Administration facilities in the lowest quartile for the MOUD/OUD ratio, eight received a 12-month external facilitation intervention and 27 were assigned as matched controls in four blocks (Table 2 lists 8 + 6 + 5 + 8 = 27 controls). The primary outcome is the facility-level MOUD/OUD ratio (Tables 3); the secondary outcome is the number of patients with OUD receiving buprenorphine (Table 4). Each table reports pre-period and 12-month post-period values, differences, and a difference-in-differences (DID) with a bootstrapped 95% confidence interval (1000 replicates). The cached source is the full-text JATS XML; the abstract, Methods, Results, Discussion, Tables 1 to 4 and the sensitivity analysis were read. Supplementary material was not retrieved.

## Audited Claims & Verbatim Quotes

Two claims were sealed as `claim_consistency` matched comparisons, because the same printed quantity appears in two places with different values.

1. Block C buprenorphine DID, 95% CI lower limit. The Results text reads "not significant (95% CI: - 0.02, 67.0)". Table 4, Block C mean row, reads "35.5 ( - 0.2, 67.0)". The upper limit agrees; the lower limit does not.
2. Intervention-facility MOUD/OUD change, 95% CI upper limit. The Abstract reads "an absolute difference of 12% (95% confidence interval [CI]: 6.6%, 17.0%)". The Results text reads "an increase in the MOUD/OUD ratio for intervention facilities of 12% (95% confidence interval [CI]: 6.6%, 17.4%)".

## Deterministic Forensic Verification

Every printed value was treated as rounded to its printed precision (half a unit on each side). A recomputed quantity was counted as reproduced when its rounding interval overlaps the printed value's rounding interval. Values were computed from the printed cells only; the bootstrap replicates are not in the cached source.

Table 3 (MOUD/OUD, percent): 8 facility rows gave 24 values (pre-to-post differences for intervention and control, and the DID); 4 block rows gave 32 values (eight per block: means of pre, post and difference for each arm, the mean of the two DIDs and the DID from the block means); the Total row gave 7 values (intervention pre, post and difference; control pre, post and difference; DID). All 63 values reproduce.

Table 4 (buprenorphine counts): the same structure gave 63 values. All 63 reproduce.

Text recomputations: the four ranges in the Facility Characteristics text (MOUD/OUD 3.7 to 19.4% and 5.0 to 20.0%; actionable patients 141 to 955 and 88 to 1757) reproduce from Table 2; the 334 additional patients in the Discussion equals the sum of the eight intervention changes in Table 4; and the sensitivity-analysis point estimates (MOUD DID 4.7%, buprenorphine DID 23.0) equal the means of the seven remaining facility DIDs (4.74 and 22.96). That is 7 further values, all reproduced.

Overall tally (counted by script after the last change): 133 recomputed values reproduce within rounding, and 2 pairs (one text-table, one abstract-text) fail the `claim_consistency` matched comparison. Both are sealed. The verify output is reported below.

Near the threshold, but inside the rounding bounds: Table 3 D2 DID (-8.9 printed; -1.4 minus 7.4 gives -8.8); Table 3 Block B control change (8.1 printed; the two rows give 8.0 and the block-mean rounding allows it); Table 4 D1 control change (51.8 printed; 161.0 minus 109.3 gives 51.7); Table 4 Block A DID (21.3 printed; 38.5 minus 17.3 gives 21.2, and the mean of the two facility DIDs is 21.25); Table 4 Total control change (28.6 printed; the simple mean of the eight control rows is 28.5 to 28.6).

The overall-row averaging scheme is not stated in the paper. Table 3's printed control pre-period total (19.2) matches the simple mean of the eight matched-control rows (19.26). The same scheme gives 28.5 to 28.6 for the Table 4 control change, which matches the table. The text's 29.4 matches a different average, described in the next section, so it is not sealed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the buprenorphine control change, the text prints 29.4 and Table 4 prints 28.6. Two averages of the same rows reproduce the two values. The mean of the eight matched-control rows is 28.5 to 28.6, as in Table 4. The mean over all 27 control facilities, with each row weighted by its number of controls (4, 4, 3, 3, 2, 3, 4, 4 from Table 2), is 29.4 to 29.5 (29.45 from the printed changes), which covers the text value. The table row uses the first average, as its Table 3 counterpart shows (control pre-period 19.2). The text describes "control facilities" without naming an average, so it may use the second. This is an unstated method, not a deterministic mismatch.

For the block C lower limit, the table value (-0.2) and the text value (-0.02) lead to different statements about the size of the interval but not its sign: both include zero and both place the point estimate of 35.5 inside the interval. The paper's text says the block is not significant, and that statement holds under either value.

For the intervention-facility upper limit, the results interval (6.6 to 17.4) is symmetric about the estimate of 12 (12 - 6.6 = 5.4 and 12 + 5.4 = 17.4). The abstract's upper limit of 17.0 would make the interval asymmetric (5.0 above the estimate and 5.4 below). A bootstrap percentile interval need not be symmetric, so this supports the results figure only as a pointer.

The sensitivity analysis excluding facility D2 reproduces its point estimates (4.7% and 23.0 patients). Its confidence intervals (1.1 to 7.9 and 6.1 to 39.5) depend on bootstrap replicates that are not in the cached source and were not recomputed.

## Falsification Checks & Alternative Explanations

Block C lower limit (text -0.02, table -0.2). Rounding cannot reconcile them: the gap is 0.18, and the combined half-unit tolerance is 0.005 + 0.05 = 0.055. A different interval method was considered. The paper states one method for all rows, and the upper limit (67.0) agrees in both places. Both values include zero, so the significance statement is unaffected. The sign is printed as a separated minus sign in both places, so the values were entered as magnitudes with the same direction label on both sides; the signed and magnitude gaps are both 0.18.

Control buprenorphine change (text 29.4, table 28.6). Unsealed: a mean over the 27 control facilities reproduces the text and a mean over the eight matched rows reproduces the table, and the paper does not say that the two sentences use the same average. The text's 95% CI (15.9 to 41.6) could not be recomputed.

Intervention upper limit (abstract 17.0, results 17.4). Rounding cannot reconcile them: the gap is 0.4 against a combined tolerance of 0.1. The two sentences share endpoint, arm, time and population. The point estimate (12) and lower limit (6.6) agree in both places. Both intervals exclude zero.

Unsealed items. The one-arm intervals (intervention change 6.6 to 17.4, intervention buprenorphine change 18.3 to 61.0, control change 6.7 to 11.4, control buprenorphine change 15.9 to 41.6) and the sensitivity-analysis intervals cannot be recomputed without bootstrap replicates. Table 2 prints facility counts without totals for each block, so the facility-level complexity and rurality columns were not tested. The statement that the 16-month start window spanned the March 2018 to June 2019 start dates was not tested, because no table prints it.

## Limitations & Scope of Verdict

This verdict covers the two printed discrepancies listed above. It does not establish which printed value is correct, and it does not assess the intervention's effectiveness, the choice of matching, or the bootstrap method. The cached source is the full-text JATS XML of the article. Supplementary material was not retrieved, so any supplementary table or replicate file is outside this audit. The bootstrapped confidence intervals for DIDs were checked only for containment of the point estimate and for text-to-table agreement, not recomputed. The table-level recomputations use the printed values to their printed precision, so they do not test the unrounded data. Two sealed claims are reported as `FINDING_CONFIRMED`, with `headline_finding_impact` set to `does_not_affect_headline` for each: neither changes the direction or significance of the headline results.

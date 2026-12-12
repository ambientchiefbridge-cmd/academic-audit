# Audit Report: Prenatal and childhood exposure to per- and polyfluoroalkyl substances (PFAS) and child executive function and behavioral problems.

- Work ID: `nutr-pmc11318511`
- Track: `nutr`
- DOI: `10.1016/j.envres.2021.111621`
- PMCID: `PMC11318511`
- Journal: Environmental research

## Target Work & Canonical Source Anchors

- `pmc_pmc11318511` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=11318511&retmode=xml` (SHA-256: `07645c233f0262c0a9ec353077f1e64ee0b0b19697ce457b929550dd208d1cf6`)

The target is a 2021 report that relates plasma PFAS concentrations, measured in maternal pregnancy samples and in mid-childhood samples from the Project Viva cohort, to parent- and teacher-rated executive function and behavioral problems. Its Table 1 describes 1,080 children included in at least one analysis. Its Table 2 gives PFAS concentrations for prenatal samples (sampled 1999 to 2002, n = 950) and childhood samples (sampled 2007 to 2010, n = 641). The Methods state the childhood analysis size as n = 641 and report that PFAS were measured in 653 child plasma samples.

The audit covered the printed counts and percentages in Table 1. The detection percentages in Table 2 were also recomputed and are reported below as uncounted observations. Regression coefficients, confidence intervals and figure content were not recomputed, and no value in this report was read from a figure image.

## Audited Claims & Verbatim Quotes

Three counted claims were tested. Each quote is the Gate-A verified source text for the table row or Methods sentence it names.

1. Sex counts. Source row: "Female 525 (49) Male 555 (51)". The analysed sample is stated as "with 1080 children included in at least one analysis".
2. Race and ethnicity counts. Source row: "White 731 (68) Black 171 (16) Asian 51 (5) Hispanic 77 (7) Other 50 (5)".
3. Mid-childhood blood-draw year counts. Source row: "2007 68 (11) 2008 219 (34) 2009 207 (32) 2010 147 (23)", under the heading "Year of mid-childhood blood draw (n = 641)".

Two further source items bear on the uncounted observation. The Table 2 childhood block (n = 641 in the heading) prints "EtFOSAA 5.2 All < LOD". The Methods state that PFAS were measured in "child plasma samples from mid-childhood (n = 653, 93% of 702 originally collected)".

## Deterministic Forensic Verification

The three count blocks were run with the `contingency` check type. Each block was entered as a single-row table with the printed counts, the printed total as the reported row total, and each printed percentage recomputed as count divided by denominator and rounded half-up to the printed decimal place.

| Claim | Printed values | Recomputed values (derived) | Verdict |
| --- | --- | --- | --- |
| Sex counts over 1,080 | 525, 555; 49, 51 | Sum 1,080; 48.61 and 51.39 | REPRODUCED_CLEAN |
| Race counts over 1,080 | 731, 171, 51, 77, 50; 68, 16, 5, 7, 5 | Sum 1,080; 67.69, 15.83, 4.72, 7.13, 4.63 | REPRODUCED_CLEAN |
| Blood-draw year counts over 641 | 68, 219, 207, 147; 11, 34, 32, 23 | Sum 641; 10.61, 34.17, 32.29, 22.93 | REPRODUCED_CLEAN |

The three count blocks sum exactly to the printed totals and reproduce every printed percentage at zero decimals. The race percentages sum to 101 as printed. Five values rounded separately to whole numbers can differ from 100 by up to 2.5 points, so that sum is within rounding.

The prenatal detection percentages in Table 2 (n = 950) were also checked, and each of the eight printed values is produced by a whole-number count out of 950. These were not entered as separate counted checks.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the comparison made for the childhood detection percentages: each printed percentage was compared with whole-number counts over the analysed denominator of 641 and over the measured-sample denominator of 653. All values in this section are derived from printed denominators and printed percentages.

- Seven of the eight childhood percentages are produced by a whole count out of 641, for example PFDA at 88.5 percent (567 of 641) and MeFOSAA at 65.4 percent (419 of 641).
- The EtFOSAA value of 5.2 percent is not produced by any count out of 641: 33 gives 5.148 percent, which rounds to 5.1, and 34 gives 5.304 percent, which rounds to 5.3.
- Out of 653, the same five checked childhood values are each produced by a whole count: 99.5 percent by 650, 65.4 percent by 427, 88.5 percent by 578, 0.8 percent by 5, and 5.2 percent by 34 (5.207 percent).
- With 33 detections, any denominator from 629 to 640 would also print 5.2 percent, and with 34 detections any denominator from 648 to 660 would.

The Table 1 counted checks need no counterfactual value, because every printed percentage already reproduces from its printed count and total.

## Falsification Checks & Alternative Explanations

The counted Table 1 results were tested against the following alternatives.

1. Denominator check. The sex and race blocks use 1,080, the number stated in the Methods as included in at least one analysis. The blood-draw year block uses 641, the denominator printed in its row heading and in the Methods.
2. Rounding check. Each printed percentage was compared with the half-up rounded value of its exact ratio. No value needed a wider allowance.
3. Missing-data check. Each block sums exactly to its printed total, so no missing category is needed to reconcile the counts.

The EtFOSAA value is not counted as a finding. The paper describes two childhood denominators: 653 measured samples and 641 analysed children. A count of 34 detections over the 653 measured samples reproduces the printed 5.2 percent, and the other checked childhood percentages fit both denominators. Detection frequencies computed over all measured samples would therefore explain the value without any arithmetic error. The publication does not state which denominator Table 2 used for detection frequencies, so the audit records the value as an observation only.

## Limitations & Scope of Verdict

The scope is the printed arithmetic of Table 1 and the detection percentages of Table 2, together with the Methods denominators. No individual-level PFAS or behavioral data were available, and no regression, confidence interval or figure value was recomputed.

Two observations were not counted. The EtFOSAA detection percentage is discussed above; it is consistent with the measured-sample denominator of 653 but not with the analysed denominator of 641. The race percentages sum to 101, which is within rounding.

The verdict is REPRODUCED_CLEAN for the three Table 1 count blocks. It does not test the exposure-outcome associations, which depend on data not printed in the paper.

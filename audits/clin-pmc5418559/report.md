# Audit Report: Tenapanor Treatment of Patients With Constipation-Predominant Irritable Bowel Syndrome: A Phase 2, Randomized, Placebo-Controlled Efficacy and Safety Trial.

- Work ID: `clin-pmc5418559`
- Track: `clinical-trials`
- DOI: `10.1038/ajg.2017.41`
- PMCID: `PMC5418559`
- Journal: The American journal of gastroenterology (2017)

## Target Work & Canonical Source Anchors

The target is a 2017 phase 2 randomised, double-blind, placebo-controlled trial of tenapanor, an inhibitor of the intestinal sodium/hydrogen exchanger NHE3, in adults with constipation-predominant irritable bowel syndrome (IBS-C). The Methods describe 79 US sites, a 12-week treatment period and a 4-week follow-up. The Results report 356 patients randomised in a 1:1:1:1 ratio to placebo or tenapanor 5, 20 or 50 mg twice daily, with 304 completing the study. The canonical anchor is the full-text JATS record `pmc_pmc5418559`, cached from the NCBI record. The trial is registered as NCT01923428, and the cached registry record lists 356 actual enrolment. Other registry entries cached for this paper (NCT01340053, NCT02621892 and NCT02686138) describe different studies and were not used for any check.

## Audited Claims & Verbatim Quotes

The audit covered the printed baseline means and standard deviations, the arm counts and percentages in Tables 1, 3 and 5, the adjusted risk ratio for abdominal discomfort at 50 mg, and the randomised and site totals stated in the Methods.

Representative quotations are these. The Results state that "Overall, 356 patients were randomized (mean age: 45.7 years; 86.8% women) and 304 completed the study." The Methods state that the study was "conducted at 79 sites in the USA," and that "eligible patients were randomly assigned in a 1:1:1:1 ratio to one of four treatment groups." The Methods give the site split as "gastroenterology practices ( n =26) or primary care and research practices ( n =53)." For the pharmacokinetic subsets, the Methods state "subsets of ~30 randomly selected patients per group," and the Results state that "A total of 291 blood samples from patients in the three tenapanor treatment groups were analyzed." The Abstract reports diarrhoea as the most frequent adverse event, at 12.4% for 20 mg and 11.2% for 50 mg, which match Table 5.

## Deterministic Forensic Verification

Fifteen checks were run with the deterministic kernel. All fifteen reproduce; none produced a sealed failure, so the overall verdict is REPRODUCED_CLEAN.

Three baseline checks used the subgroup-weighted mean mode, with the arm means, SDs and sizes from Table 1 as inputs. The age check (`chk-t1-age-mean-sd-pass`) pools to a mean of 45.73 and an SD of 13.17, against printed values of 45.7 and 13.2. The BMI check (`chk-t1-bmi-mean-sd-pass`) pools to 28.75 and 5.38, against printed 28.7 and 5.4. The duration check (`chk-t1-duration-mean-sd-pass`) pools to 13.65 and 12.91, against printed 13.7 and 12.9. The duration mean sits at the lower edge of its rounding band, but the printed value is still achievable.

Four contingency checks tested counts and percentages. The sex row (`chk-t1-sex-pct-pass`) gives 77, 76, 77 and 79 women per arm summing to 309, with percentages from the arm denominators 90, 88, 89 and 89. The under-65 row (`chk-t1-under65-pct-pass`) sums to 331 with its percentages reproduced. The white race row (`chk-t1-race-white-pct-pass`) sums to 270 with its percentages reproduced. The responder table (`chk-t3-responder-pct-pass`) covers sixteen counts across four symptoms and four arms, all reproduced at one decimal. The adverse-event table (`chk-t5-ae-pct-pass`) covers twenty counts across five rows and four arms, all reproduced against the safety-set denominators.

One log-ratio check (`chk-t3-discomfort-rr-midpoint-pass`) tested the adjusted RR of 1.63 for discomfort at 50 mg. The geometric midpoint of its printed CI (1.16, 2.28) is 1.627, which rounds to the printed value.

Four `grim` checks tested the primary and composite responder rates printed in the Abstract and Results against the intention-to-treat group sizes in Table 3. Each matches a whole count: 60.7% is 51 of 84, 33.7% is 30 of 89, 50.0% is 42 of 84 and 23.6% is 21 of 89.

Two flow checks tested totals. The four arm sizes (90, 88, 89, 89) sum to the printed 356 (`chk-randomisation-flow-pass`). The site categories (26 and 53) sum to the 79 sites given in the Methods (`chk-sites-flow-pass`).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram follows the counts from randomisation to the reported percentages. Because every arm percentage reproduces from its printed denominator, the responder and adverse-event tables are internally consistent. A different denominator would change those percentages. For example, dividing the 50 mg discomfort count of 55 by the overall 356 gives 15.4%, far from the printed 65.5%, so the arm denominators are the ones the paper used.

The subgroup means are sensitive to the rounding of the printed SDs and means. The duration check is the most sensitive: the printed arm values give a weighted mean of 13.648, so the printed 13.7 is reachable only in the upper part of the rounding band. This is a reason to note the check, not a discrepancy, because the printed value remains reachable.

The pharmacokinetic sample count is the one figure that the paper's own description cannot reach. If the stated subsets of about 30 patients were drawn at each of the two visits for each of the three tenapanor groups, the total would be about 180 samples. The printed 291 would need about 48 samples per group and visit. Even allowing 35 per subset, the total would be 210, which falls short of 291. The kernel's exact-sum mode does not accept an approximate subset size, so this item is listed as unsealed rather than as a sealed finding.

## Falsification Checks & Alternative Explanations

For each sealed check, the falsification field cites the Methods statement that defines the denominator. The arm percentages use the intention-to-treat and safety analysis sets as the Methods define them. The safety set explains why the adverse-event denominators are the arm sizes 90, 88, 89 and 89 rather than the efficacy counts.

The main alternative explanation for the discomfort RR is that the reported risk ratio is adjusted, so it need not equal the crude ratio from the printed counts. The crude ratio from 55/84 and 38/89 is about 1.53, against an adjusted 1.63. The check tested only the internal consistency of the adjusted RR with its own printed CI, which holds, and it did not test the adjustment model.

For the sample-count item, the alternative is that the pharmacokinetic subsets were larger than stated, or that some samples came from visits other than weeks 8 and 12. The Methods name only those two visits and describe the subsets as approximately 30, so neither alternative is supported by the text. The alternative that the figure is a typographical error cannot be ruled out from the printed material.

For the Table 4 column labels, the alternative is that the header was typeset with a repeated label and the columns are in the order placebo, 5 mg, 20 mg, 50 mg. The Results text, which attributes the largest improvements to the 50 mg arm, supports that reading, but the printed header does not state it.

## Limitations & Scope of Verdict

The verdict covers the printed tables, text and registry record. It does not extend to the figures, which were not digitised, so the Figure 3 weekly CSBM curves were not recomputed. The abdominal pain responder rates (52.9%, 65.5% and 48.3%) are given only in the text; by hand they match 46 of 87, 55 of 84 and 43 of 89.

Table 2 gives arm sizes of 89, 87, 87 and 84 (total 347), against 356 randomised. This is explained by the paper: the table is labelled intention to treat, a set the Methods restrict to treated patients with at least one valid week of data. Several items are unsealed. The Table 1 race rows sum to 352 of 356, with no 'other' or 'not reported' row; the paper does not state that the three rows cover everyone, so the shortfall is not a testable total. The Table 4 header repeats the 5 mg and 20 mg labels and has no 50 mg label; no kernel check can test a column label. The pharmacokinetic sample count of 291 is discussed above. Per-arm completion counts are not printed, so the 78% to 89% completion range could not be checked. Rescue-medication percentages (28.7, 28.7, 26.2 and 37.1) match whole counts on the intention-to-treat sizes by hand; mean compliance cannot be recomputed.

The power statement is consistent with the design: a standard two-proportion calculation for 20% versus 40% response at two-sided alpha 0.05 gives about 81 per arm for 80% power, so the planned 90 per arm meets the target. The kernel has no power mode, so this was checked by hand and is recorded as explained rather than sealed.

The verdict describes arithmetic consistency of the printed numbers. It does not assess the trial's design, its analysis choices, the clinical meaning of the effect sizes, or whether the phase 3 programme that the paper cites has reported.

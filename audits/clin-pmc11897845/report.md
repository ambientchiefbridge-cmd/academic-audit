# Audit Report: Safety profile of semaglutide versus placebo in the SELECT study: a randomized controlled trial.

- Work ID: `clin-pmc11897845`
- Track: `clinical-trials`
- DOI: `10.1002/oby.24222`
- PMCID: `PMC11897845`
- Journal: Obesity (Silver Spring, Md.)

## Target Work & Canonical Source Anchors

- `pmc_pmc11897845` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=11897845&retmode=xml` (SHA-256: `05fbeb7afbf56e2bd9470f59cc2c8e579c6cbba116e310a9fcfd6df640a46349`)
- `ctgov_nct03574597` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT03574597` (SHA-256: `6087648f567f221a6afdc9dfb88fe023891e2c788b0138b26610d6d0564c9b91`)

The target is the prespecified safety analysis of the SELECT randomized, double-blind, placebo-controlled trial (ClinicalTrials.gov NCT03574597) of once-weekly subcutaneous semaglutide 2.4 mg in patients with overweight or obesity and established cardiovascular disease without diabetes. The paper prints 8803 patients in the semaglutide arm and 8801 in the placebo arm, and 17,604 in total. It has one data table (Table 1, adverse events leading to permanent discontinuation by preferred term, with patient counts, percentages, rates and related-to-product counts) and many count-and-percentage statements in the Results and Discussion. Supporting Information tables S1 to S5 and figures S1 and S2 were not retrieved, so the supplementary tables were not checked. The cached registry record prints enrollment of 17604 as actual.

## Audited Claims & Verbatim Quotes

The denominators are printed as "8803 received semaglutide, and 8801 received placebo" in the Results, and as the column headers of Table 1. The Methods state that "the proportions of patients experiencing events were analyzed using Fisher exact test."

Table 1 prints, for each preferred term, a count and a percentage in four columns: semaglutide patients, placebo patients, and the same two groups restricted to events judged probably or possibly related to the trial product. For example, the placebo abdominal pain row reads "13 (0.2)". The Results print the EAC-confirmed deaths as "375 (4.3%) in the semaglutide group versus 458 (5.2%) in the placebo group", and the gallbladder-related disorders as "246 [2.8%] patients, 1.02 events per 100 PYO vs. 203 [2.3%] patients, 0.85 events per 100 PYO; p = 0.04".

The audited claims are the 26 numeric Table 1 cells, which carry printed percentages, and 11 count-and-percentage statements in the text, including a Fisher p value recomputed from the gallbladder counts. Each of these pairs a printed count with a printed percentage and a printed denominator, so each can be recomputed.

## Deterministic Forensic Verification

Sixteen contingency checks were sealed. Fifteen reproduce and one fails. The 26 numeric Table 1 cells were all run: 25 reproduce and one does not. The sealed Table 1 checks cover the semaglutide adverse-event column (7 cells), the placebo adverse-event column (7 cells, one of which fails), the semaglutide related-to-product column (7 cells) and the placebo related-to-product column (5 cells with numeric percentages). The two placebo related-to-product cells printed as below 0.1 percent (vomiting, 5 patients; dyspepsia, 8 patients) carry no numeric percentage, so they were not bound. The 11 text statements that pair a count with a percentage all reproduce at their printed precision. The gallbladder-related disorders p value of 0.04 was recomputed from the 2 by 2 counts with a two-sided Fisher exact test, which gives 0.0445 and prints as 0.04. The non-event counts were derived by subtracting each count from its printed denominator.

The failing check is the placebo abdominal pain cell. The printed count of 13 over the placebo denominator of 8801 is 0.1477 percent, which prints as 0.1 at one decimal. The paper prints 0.2. The other six placebo adverse-event cells in the same column reproduce at 8801, so the denominator is the one the paper uses for that column.

Several cells sit close to a rounding boundary but reproduce. The placebo related-to-product constipation cell (13 patients) is 0.1477 percent and prints as 0.1, just under the 0.15 boundary. The semaglutide diarrhea cell (207 patients) is 2.3515 percent and prints as 2.4, just above the 2.35 boundary. The gallbladder Fisher p value of 0.0445 prints as 0.04 and sits 0.0005 below the 0.045 boundary.

Not sealed, with the reason for each: the proportions of serious adverse events (33.4% vs 36.4%), the discontinuation proportions (16.6% vs 8.2%, 3.6% vs 4.1%), and the acute kidney failure and COVID-19 proportions with their p values print no counts, so they cannot be bound. The event rates per 100 patient-years print no person-year denominator. The statement of six deaths from acute kidney failure in each group is printed as a word and is not repeated in digits, so it cannot be bound to a numeric input. The hazard ratio of 0.81 (95% CI 0.71 to 0.93) was checked by hand: the geometric midpoint of the interval is 0.8125, which rounds to the printed value, but no kernel mode tests a ratio interval of this width here.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the placebo abdominal pain cell, the printed percentage of 0.2 is reproduced by any whole count from 14 to 22 over 8801. A count of 13 reproduces 0.2 only over a denominator between 5201 and 8666. No such denominator is printed for this row, and the placebo denominator of 8801 is printed in the column header and in the Results. The check therefore cannot say whether the count or the percentage is wrong. Changing the count from 13 to 14 would reproduce the printed percentage exactly (14/8801 = 0.1591 percent, which prints as 0.2). Changing the percentage to 0.1 would reproduce the count.

The sensitivity of the headline is small. The abdominal pain row is one of seven adverse-event rows in one table, and its percentage is not used in the Abstract, the Results or the Discussion. The headline safety results the paper reports (the serious adverse event proportions, the gallbladder-related p value, and the death counts) reproduce from their printed values. The impact is therefore recorded as does_not_affect_headline.

## Falsification Checks & Alternative Explanations

Alternative explanation one is that the placebo abdominal pain row uses a different denominator. The paper prints no such denominator. Six other placebo adverse-event cells in the same column reproduce at 8801, and five placebo related-to-product cells reproduce at the same denominator. A row-specific denominator is therefore not supported by the printed table.

Alternative explanation two is a rounding convention. The value 0.1477 is not near a tie, so half-up and half-even rounding both give 0.1.

Alternative explanation three is a footnoted subgroup. The Table 1 footnotes define the probable or possible relationship column and the sort order. They define no subgroup for the abdominal pain row and no missing-data denominator.

Alternative explanation four is that patients could report up to three adverse events leading to discontinuation. The footnote notes this, but it does not change the per-row denominator, which is the number of patients in each arm.

The gallbladder p value is tested with the test the paper names. The Statistical analyses state the Fisher exact test, and the recomputed two-sided value of 0.0445 agrees with the printed 0.04. The paper names no other test for this comparison, so no alternative p value was used.

Several text statements were compared with the table and with each other. The suicide and self-injury statement reads "12 events in 10 [0.1%] patients", and it is not clear whether the 10 patients are a combined or a per-arm count, so it was not sealed. The statement that 72 percent of 149 infection deaths were COVID-19 related, with 69 and 75 percent in the two arms, cannot be recomputed because the arm-level infection-death counts are not printed. A scan of integer arm counts consistent with the printed 0.7 and 1.0 percent infection-death percentages found 17 partitions of 149 that also reproduce 69, 75 and 72 percent, so no contradiction was found.

The three smoking-status percentages (16.8, 34.8 and 48.5) sum to 100.1. Each is rounded to one decimal, so the sum of unrounded values can differ from 100 by up to 0.15. The printed total is within that tolerance and is not a finding.

The registry record lists one primary outcome and 28 secondary outcomes, all cardiovascular or mortality measures, and none of them is a safety outcome. The paper describes its safety analyses as prespecified. The registry therefore does not show those analyses. The safety analysis plan is not in the cache, so no outcome-by-outcome comparison was made, and no registry discrepancy is reported.

## Limitations & Scope of Verdict

This audit uses printed counts, percentages, denominators and p values. It has no patient-level data, no person-year denominators, and no supplementary tables. The proportions of patients with serious adverse events, adverse events leading to discontinuation, and the other proportions that print no counts were not tested. The verdict is FINDING_CONFIRMED with severity tier tier3_minor_rounding and headline impact does_not_affect_headline. The finding is limited to one cell of Table 1. The printed data do not show whether the count or the percentage is the error, and no other cell of Table 1 or the text is implicated.

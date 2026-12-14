# Audit Report: Sustained effectiveness and cost-effectiveness of Counselling for Alcohol Problems, a brief psychological treatment for harmful drinking in men, delivered by lay counsellors in primary care: 12-month follow-up of a randomised controlled trial.

- Work ID: `appl-pmc5595289`
- Track: `applied-econ`
- DOI: `10.1371/journal.pmed.1002386`
- PMCID: `PMC5595289`
- Journal: PLoS medicine

## Target Work & Canonical Source Anchors

- `pmc_pmc5595289` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=5595289&retmode=xml` (SHA-256: `9f951d9e5b700390df6683e36c16117ea8e200acb0930eb9943f8af3a1fb1579`)

The target is the PREMIUM trial report on Counselling for Alcohol Problems (CAP), a brief treatment for harmful drinking delivered by lay counsellors in primary care in Goa, India. This paper reports 12-month outcomes of an individually randomised, single-blind trial comparing CAP plus enhanced usual care (CAP plus EUC) with enhanced usual care alone. Of the randomised participants, 188 were allocated to CAP plus EUC and 190 to EUC alone. One EUC participant was excluded, leaving 189 in that arm, so 377 were analysed in total. The printed arm sizes in the Table 1 header are 153 (CAP plus EUC) and 163 (EUC), and the trial-flow text reports 316 participants with 12-month follow-up.

Provenance of the values used here: the counts, arm sizes, and percentages above are printed in the paper, as are the 16,007, 73,887, 679, and 378 trial-flow figures. Derived values are the sum 377 (188 plus 189), the complements used as the second cell of one-row tables (for example 153 minus 69), and every recomputed percentage. No value was read off a figure image. Figures 1 to 5 were not used.

## Audited Claims & Verbatim Quotes

The audit tested the printed percentages in Table 1 and in the trial-flow text, and the printed confidence intervals and p-values for two adjusted ratios. Verbatim fragments, each located with `desk.py quote`, are:

- Table 1 rows: "69 (45.1%) 43 (26.4%)" for non-drinkers, and "52 (31.9%)" for remission in the EUC arm.
- Trial flow: "378 (55.7%) consented" and "16,007 (21.7%) of the 73,887 adult male PHC attendees assessed".
- Planned discharge: "131 (70%) of the participants had a planned discharge".
- Adjusted ratios: "aOR 1.92 [95% CI 1.19, 3.10]" and "aPR 1.71 [95% CI 1.32, 2.22]".
- Completers: "315 participants completed PHQ-9, 312 completed the WHODAS 2.0" and "305 (81%) participants had primary outcome data for both follow-up time points".

The claims that the intervention improved remission and abstinence were not verified as a whole. Only the arithmetic of the printed counts and the internal consistency of the printed intervals were tested.

## Deterministic Forensic Verification

Eight `contingency` and `table_ratio_and_subgroup` checks were run. All eight are recorded as `REPRODUCED_CLEAN` in `proof.json`.

- chk-1, CAP non-drinkers: 69 of 153 gives 45.10, printed 45.1.
- chk-2, EUC non-drinkers: 43 of 163 gives 26.38, printed 26.4.
- chk-3, EUC remission: 52 of 163 gives 31.90, printed 31.9.
- chk-4, eligible to consented: 378 of 679 gives 55.67, printed 55.7.
- chk-5, screened to assessed: 16,007 of 73,887 gives 21.66, printed 21.7.
- chk-6, CAP planned discharge: 131 of 188 gives 69.68, printed 70 at zero decimals.
- chk-7, aOR 1.92 (1.19, 3.10), p = 0.008: the geometric midpoint of the interval is 1.92, and the Wald p implied by the interval is 0.0076, which rounds to 0.008.
- chk-8, aPR 1.71 (1.32, 2.22), p below 0.001: the geometric midpoint is 1.71, and the implied Wald p is about 0.00005, which is below 0.001.

Other arithmetic was checked by hand and is not part of `checks`. The 377 analysed participants reproduce the printed 305 (80.9%), 316 (83.8%), and 337 (89.4%) at 3 and 12 months. The 61 participants lost to follow-up equal 377 minus 316, and their printed reasons 29, 20, and 12 give 47.5, 32.8, and 19.7 percent. The mean cost difference of minus 27.40 is consistent with the printed group means of 179.59 and 206.98, whose rounding bounds give a difference between minus 27.40 and minus 27.38. The ICER-implied change in QALYs is 0.000553 for both perspectives, since 27.40 divided by 49,566 and 223.12 divided by 403,622 give the same value.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Several printed percentages do not reproduce against the header arm sizes, but each reproduces against a denominator the paper prints elsewhere, or falls within the rounding tolerance. None is counted as a finding, and each is left out of the checks.

- Remission, CAP plus EUC: 83 (54.3%). Against 153, the exact value is 54.25, which rounds to 54.2. The miss is 0.05 percentage points, below the 0.2 point threshold.
- Recovery: 40 (27.4%) and 24 (15.1%). Against 153 and 163, the exact values are 26.14 and 14.72. They reproduce with 146 and 159, which sum to 305, the printed number of participants with AUDIT data at both time points.
- Suicidal behaviour: 14 (8.6%) and 17 (11.2%). Against 153 and 163, the exact values are 9.15 and 10.43. They reproduce with 163 and 152, which sum to 315, the printed number of PHQ-9 completers.
- Days unable to work: 119 (78.3%) and 116 (72.5%). Against 153 and 163, the exact values are 77.78 and 71.17. They reproduce with 152 and 160, which sum to 312, the printed number of WHODAS completers.
- Seen within the 4-week window: 258 (81.1%). Against 316 completers the exact value is 81.65, a miss of 0.5 points. The printed value reproduces only with a denominator of 318. The paper does not state that denominator. A count of 318 is two more than the 316 with primary-outcome data, so it may be plausible, but it is not disclosed. This item is unresolved and not counted.

For the adjusted ratios, the checks test only internal consistency of the printed interval and p. The adjusted estimates depend on imputation and covariate adjustment that are not printed, so they cannot be recomputed from the counts.

## Falsification Checks & Alternative Explanations

No whole-row duplication was found in Table 1 or Table 3. The percentage 27.4 appears in the Results text for both late remission and recovery in the CAP arm. That is a repeated value across two outcome definitions, not a cloned row, and it was not counted. It may reflect a copying error, but the paper does not show that, so it is recorded as unresolved.

The denominator-based explanations above are the main alternatives to a counting error. Each one is tied to a total the paper prints, which is why they were not counted. The rounding explanations are also tested directly. The 83 (54.3%) remission miss is 0.05 points, and the 258 (81.1%) item needs an undisclosed 318.

Other printed values were not counted:

- Serious adverse events, 23 against 33, p = 0.37. A participant-level chi-square or Fisher test on 188 and 189 gives p between 0.15 and 0.20. The paper does not say whether these are event counts or participant counts. The significance decision is unchanged, so the mismatch is not counted.
- Age of participants lost to follow-up, p = 0.02. A Welch t-test from the printed means and SDs gives p of about 0.023, which is consistent with the printed value.
- Age of readiness-to-change subgroups, p = 0.24. A pooled-variance test gives p of about 0.242 and a Welch test about 0.233. The printed value is consistent with the pooled test.
- Adjusted mean difference of 16.1 (7.1, 25.0), p = 0.001. A normal approximation from the interval gives p of about 0.0004. The significance decision is unchanged, so the mismatch is not counted.
- QALY difference 0.0006 with interval (-0.091, 0.0102), and the Table 3 ICER intervals. These intervals are asymmetric, and the paper states that uncertainty was assessed by bootstrapping, so asymmetry is allowed and was not counted.

## Limitations & Scope of Verdict

The verdict `REPRODUCED_CLEAN` covers eight checks on printed counts, arm sizes, and printed interval-p pairs. It does not assess whether CAP is effective or cost-effective. The adjusted model estimates, the mediation analysis, the cost-effectiveness model, and the bootstrap results were not recomputed, because no raw trial data or model code were available in the cached record. The supplementary tables, including S1 Table to S8 Table and the S1 Text protocol, were not in the cached XML, so any value that appears only there was not checked. Figure values, including the flow diagram in Figure 1, the remission trajectories in Figure 3, and the cost-effectiveness planes in Figure 5, were not read and were not used. The sample-size calculation was not recomputed, because the cluster design effect and the intracluster assumptions are not fully specified in the text.

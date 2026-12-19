# Audit Report: Effects of a large-scale distribution of water filters and natural draft rocket-style cookstoves on diarrhea and acute respiratory infection: A cluster-randomized controlled trial in Western Province, Rwanda.

- Work ID: `nutr-pmc6546207`
- Track: `nutrition-epi`
- DOI: `10.1371/journal.pmed.1002812`
- PMCID: `PMC6546207`
- Journal: PLoS medicine

## Target Work & Canonical Source Anchors

The target is a cluster-randomized trial in Western Province, Rwanda, that assessed water filters and natural draft rocket-style cookstoves against diarrhea and acute respiratory infection (ARI) in children under five. The paper reports 1,582 enrolled households from 174 village-sized clusters, with 793 control and 789 intervention households at baseline. The editorial metadata in the JATS record gives a received date of 2018-08-18, an accepted date of 2019-04-23, and a published date of 2019-06-03.

The canonical source is `pmc_pmc6546207` (`jats_xml`), retrieved from `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6546207&retmode=xml` with SHA-256 `475fa7d54fc75d5a143401261faf6f2f7e8de36128d50674ec93d5f99b85c8f3` (snapshot retrieved 2026-12-19T17:18:03Z). The cached record also carries the trial registration NCT02239250, which was cached but not compared against the paper.

The printed items audited are Table 1 (baseline characteristics, including the household drinking-water contamination categories), Table 2 (intervention coverage and observed use), and Table 3 (health outcomes as prevalence ratios with 95% confidence intervals and p-values). Methods state that child outcomes were analyzed with log-binomial regression under generalized estimating equations with robust standard errors.

![Audit mechanism diagram](diagrams/mechanism.svg)

## Audited Claims & Verbatim Quotes

Claim 1 concerns the household drinking-water quality block in Table 1. The printed rows are "No detectable TTCs 161/681 (23.6) 175/651 (26.9)", "1-10 TTC/100 mL 124/681 (18.2) 131/651 (20.1)", "11-100 TTC/100 mL 139/681 (20.4) 118/651 (18.1)", and ">100 TTC/100 mL 257/681 (37.7) 227/651 (34.9)". The four categories are the WHO risk bands named in Methods, and the printed denominators are 681 for the control arm and 651 for the intervention arm.

Claim 2 concerns the primary diarrhea outcome. Table 3 prints "7-day diarrhea 249/2,849 (8.7) 397/3,086 (12.9) 0.71 (0.59, 0.87) 0.001". The text reports the same ratio as a 29% reduction after adjusting for age and gender.

Claim 3 concerns the primary ARI outcome. Table 3 prints "7-day ARI b 283/2,850 (9.9) 441/3,084 (14.3) 0.75 (0.60, 0.93) 0.009", and the text reports a 25% reduction.

Claim 4 is the model description. The Methods state: "We analyzed child health outcomes using log-binomial regression with generalized estimating equations (GEEs) and robust standard errors to account for longitudinal sampling and village-level clustering."

## Deterministic Forensic Verification

Scope of the run: 84 printed count-with-percentage pairs in Table 1 were recomputed with the printed percentage rounded to one decimal. Of these, 82 reproduce. The two that do not are discussed under Falsification Checks. The eight cells of the drinking-water block were run as a sealed contingency check (chk-1). In Table 2, the 32 printed rows were checked for round-to-overall count sums; all 32 reconcile with the Overall column and the Overall denominator of 2,145, and two printed percentages miss their rounding bounds by less than 0.1 point. Table 2 round sums were not sealed as a check. In Table 3, all 34 printed count-with-percentage pairs reproduce at one decimal. The 17 ratio rows were run through a midpoint and Wald p-value consistency calculation in a scratch computation, which is not sealed. Two of those rows were sealed as checks (chk-2 and chk-3).

Sealed checks (3 in total):

- chk-1, contingency, household drinking-water block of Table 1. The category counts sum to 681 (control) and 651 (intervention), matching the printed denominators. All eight printed percentages reproduce at one decimal. Result: REPRODUCED_CLEAN.
- chk-2, log-ratio midpoint with reported p, 7-day diarrhea prevalence ratio. The printed ratio 0.71 with CI 0.59 to 0.87 gives a geometric midpoint of 0.7164 at the printed values. Under the rounding intervals of the three printed values, the midpoint ranges from 0.7113 to 0.7216 and the printed p-value of 0.001 corresponds to a Wald range of 0.00025 to 0.00109. Result: REPRODUCED_CLEAN.
- chk-3, log-ratio midpoint with reported p, 7-day ARI prevalence ratio. The printed ratio 0.75 with CI 0.60 to 0.93 gives a geometric midpoint of 0.7470 at the printed values. Under the rounding intervals, the midpoint ranges from 0.7419 to 0.7520 and the Wald p-value ranges from 0.00657 to 0.01479, which contains the printed 0.009. Result: REPRODUCED_CLEAN.

Table 3 rows that were run in the scratch computation without sealing: the 7-day CHW visit for diarrhea, the health facility visit for diarrhea, bloody dysentery, persistent diarrhea, current diarrhea, CHW visit for ARI, health facility visit for ARI, the DHS-defined ARI and its two visit sub-rows, current pneumonia, severe pneumonia, the two-month health facility visit rows, and the two-month burn row. For each, the Wald p-value range propagated from the rounding intervals of the printed ratio and interval bounds contains the printed p-value; for the burn row the printed p-value is below 0.001 and the computed range, 0.00013 to 0.00045, is consistent with it. None of these rows is counted in the verdict.

## Counterfactual Mechanism & Sensitivity Analysis

The adjusted ratios cannot be recomputed from the printed counts, because the printed values come from a weighted log-binomial GEE with age and sex adjustment (the Table 3 footnote). The crude ratios from the printed counts are 0.679 for diarrhea and 0.694 for ARI, and these are reported here only as derived values to show the direction of the adjustment. The difference between crude and adjusted values is not tested.

The Wald p-value sensitivity is narrow for the diarrhea ratio. At the printed values the consistency test passes, but the midpoint range from the rounding intervals (0.7113 to 0.7216) overlaps the printed ratio interval (0.705 to 0.715) only between 0.7113 and 0.715, so the printed ratio sits near the edge of what the printed interval allows. This is noted as a near-threshold row, not as a discrepancy.

## Falsification Checks & Alternative Explanations

Discrepancies seen and not counted:

- Table 1, intervention arm, owns mobile phone: 338/789 is printed as 42.3%. The recomputed value is 42.84%, a miss of about 0.5 point. The printed percentage implies a count of 334 out of 789, the only integer that rounds to 42.3. The printed control arm figure (311/793, 39.2%) reproduces. This is a single-cell mismatch that the printed percentage itself contradicts, so it is treated under the single-cell typo rule and not counted. It is listed for the reviewer, who may find the printed count 338 or the implied count 334 correct.
- Table 1, intervention arm, earth or sand floor: 757/789 is printed as 96.0%. The recomputed value is 95.94%, a miss of about 0.06 point, below the 0.2-point threshold, so not counted.
- Table 2, intervention stove appearance of use, round 1: 656/739 is printed as 88.7%. The recomputed value is 88.77%, a miss of about 0.02 point, not counted.
- Table 2, primary cooking location outdoors, round 2: 313/718 is printed as 43.7%. The recomputed value is 43.59%, a miss of about 0.06 point, not counted.

Sibling variables of the sealed conservation check. The other categorical blocks in Table 1 are not stated as mutually exclusive and exhaustive, so they are not partitions and cannot be counted as conservation checks. Their printed sums are listed for transparency. Primary water source (protected, unprotected, surface) sums to 597 of 793 in the control arm and 626 of 789 in the intervention arm. Current primary fuel sums to 787 of 793 and 785 of 789. Primary cooking location sums to 651 of 792 and 640 of 789. Reported household water treatment (none, boiling, chlorination) sums to 790 of 793 and 761 of 789. None of these sums is treated as a finding.

Alternative explanations: the ratio checks assume that the printed interval is symmetric on the log scale, which holds for a Wald interval from a log-link model. If the printed interval came from a different method, the midpoint test would show a systematic offset, and no offset larger than the rounding interval was found. The citation-integrity lookup for the references returned HTTP 429 during precheck, so the reference list was not checked for retractions.

## Limitations & Scope of Verdict

The REPRODUCED_CLEAN verdict rests on three sealed checks, one count reconciliation and two ratio-to-interval consistency checks. It does not test the adjusted model itself, because the adjustment set and weights are not printed as numbers. Figures 1 and 2 (flow and water-testing diagrams) were not read as images, and no value was read from a figure. The OSF data deposit linked in the editorial metadata was not accessed. The registration record was cached but not compared with the printed outcomes. The verdict is limited to internal arithmetic consistency of the printed tables and text, and it makes no statement about the design, the conduct of the trial, or the validity of the outcome measures.

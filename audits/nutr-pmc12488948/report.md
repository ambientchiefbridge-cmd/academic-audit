# Audit Report: Polygenic risk score for type 2 diabetes shows context-dependent effects across populations.

- Work ID: `nutr-pmc12488948`
- Track: `nutrition-epi`
- DOI: `10.1038/s41467-025-63546-4`
- PMCID: `PMC12488948`
- Journal: Nature communications

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS XML for PMC12488948, cached from the NCBI efetch endpoint (SHA-256 `5c7ec815891ae83ef16c3984d98933639a4420e01012c325dbd5b3aa595ac6f2`, recorded in `source_snapshot.json`). The paper is a 2025 Nature Communications article that characterises one multi-ancestry type 2 diabetes (T2D) polygenic risk score (PRS) in the Population Architecture Genomics and Epidemiology (PAGE) study and 13 additional biobanks and cohorts. The abstract prints 244,637 cases and 637,891 controls. Table 1 gives counts for eight population groups (AFR, AI, ASN, EUR, Greenlandic, HIS, MENAQ and NH) split into T2D cases, controls and prediabetes. Table 2 lists meta-analysed phenome-wide associations (meta-PheWAS) with odds ratios and P values. The supplementary data and the figure images were not read, so the audit is limited to the text and the two tables.

## Audited Claims & Verbatim Quotes

The audit targets three groups of printed numbers. The first is the per-standard-deviation odds ratios for T2D in the combined sample and in each population, together with the odds ratios for the top PRS decile. The Results print each of these with a 95% confidence interval, for example "1.78-fold (95% CI: 1.75, 1.82) higher odds of T2D across all populations combined, ranging from 1.45 (95% CI: 1.39, 1.50) in AFR to 3.51 (95% CI: 2.41, 5.10) in AI". The second group is the age, kidney and other stratified odds ratios in the Results. The third group is the count arithmetic: the sample sizes in Table 1, the abstract totals, the phenotype counts in the PheWAS, and the printed percentages of significant associations (for example "732 traits (40.3% of all phecodes tested)" and "213 (12.0%), 43 (3.7%), 689 (38.0%), and 232 (13.7%)").

The Methods state the regression design, which the odds-ratio checks rely on, and describe a total of 1815 unique phenotypes across 17 disease categories. Together with the five named categories and the "12 other disease categories" quoted in the Results, this matches the 17 categories stated in the Methods.

The abstract figure of 244,637 cases agrees exactly with the Total row of Table 1. Stratum-specific AUCs or C-statistics, and any test of whether performance differs by sex, hypertension or obesity, are not printed as cells in the cached text, so the abstract's performance claim was not tested.

## Deterministic Forensic Verification

Thirteen checks were sealed in `proof.json`, and all thirteen reproduced.

| Check | Kernel and input | Result |
|---|---|---|
| Nine odds ratios with 95% CIs (all populations, AFR, AI, top decile, age 50 or younger, ESRD, CKD in ASN) | `table_ratio_and_subgroup`, mode `log_ratio_ci_midpoint`, with the printed OR and bounds | REPRODUCED_CLEAN, each |
| Phenotype categories (123, 90, 82, 65, 58, 314 summing to 732) | `contingency`, one-row table with printed row total and percentages at one decimal | REPRODUCED_CLEAN |
| Population percentages (732/1815, 213/1777, 43/1171, 689/1813, 232/1695) | `contingency`, printed percentages against printed denominators | REPRODUCED_CLEAN |
| Table 1 count arithmetic (8 populations by 3 groups, row and column totals) | `contingency`, 8 by 3 table with printed row and column totals | REPRODUCED_CLEAN |
| Abstract cases (244,637) against Table 1 Total row | `claim_consistency`, mode `matched` | REPRODUCED_CLEAN |

Each odds-ratio check tests whether the printed estimate lies at the geometric centre of its printed interval, within the kernel's rounding tolerance. For example, 1.78 with interval 1.75 to 1.82 has an implied log-scale midpoint of 1.785, and the check reproduced. For the percentage checks, each printed percentage is compared with the count divided by the printed denominator, at the printed precision. The Table 1 check uses the eight population rows, which sum to the printed row totals, and the three group columns, which sum to the printed Total row. The grand total of 918,185 is the sum of the row totals and also of the column totals.

The kernel did not find a discrepancy in any sealed check, so no discrepancy is recorded in the examination inventory. The inventory marks Table 2 P values, the stratified performance claims and the simple sums in the Methods as untested, and marks the supplement and figure values as unavailable.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The counterfactual question is what printed value would have failed each check. For the odds-ratio checks, a failure would require an interval whose log-scale midpoint sits well away from the printed estimate. None of the nine intervals is far enough off-centre to fail, so the printed estimates and intervals are internally consistent. For the percentage checks, a failure would require a printed percentage that neither rounding of the exact ratio reproduces. None of the five PheWAS percentages fails. For the Table 1 arithmetic, a failure would require a printed row or column total that differs from the sum of its printed cells. None differs, and the grand total reconciles in both directions.

Because every check reproduced, no alternative printed value is needed to explain a discrepancy. The headline finding is unaffected by this result, since the sealed checks concern the printed arithmetic rather than the estimates themselves. The verdict therefore rests on whether the printed numbers agree with one another, not on whether the underlying genetic association is correct.

## Falsification Checks & Alternative Explanations

Each odds-ratio check was run on the printed values as they appear, not on values reconstructed from the data. The percentage checks were tested at one-decimal rounding bounds rather than a single rounding rule, and each printed percentage lies within those bounds for its printed count and denominator. The denominator choice was tested against the printed figures: 732/1815 gives 40.3% and matches the text, and the population denominators (1777, 1171, 1813 and 1695) are the printed phenotype counts for each population, not the full 1815. The Table 1 arithmetic was tested with the row sums and the column sums separately, so a single mis-summed cell would have shown up in both directions.

An alternative explanation for a mismatch would be that the interval is asymmetric because the paper used a non-Wald method. The kernel's symmetry check assumes a symmetric log-scale interval. No check failed, so this alternative did not need to be invoked. The abstract figure of 244,637 cases could differ from Table 1 only if the analysed sample differed between the two places, and the two printed values are identical, so no sample difference is indicated.

Alternatives for the ESRD and CKD odds ratios, which are stated for specific subgroups (T2D cases across all populations and ASN controls respectively), were considered. The checks were run against the subgroup labels printed in the quotes, so a mislabelled subgroup would not alter the arithmetic test.

## Limitations & Scope of Verdict

The verdict covers the internal arithmetic and confidence-interval consistency of the printed odds ratios, the Table 1 counts, and the PheWAS percentages. It does not assess the validity of the polygenic score, the phenotyping, the choice of populations, or the causal reading of the associations. The stratified performance claims in the abstract, which concern prediction differences by sex, hypertension and obesity, rest on AUC or C-statistic values that the cached text does not print as cells, so they are untested.

Table 2 prints odds ratios and P values but no standard errors or intervals, so the P values cannot be recomputed from the printed cells. The supplementary data and figures were not available in the cached source, and the figure values were not read. Simple sums in the Methods (36,724 plus 46,220, and 82,944 plus 835,241) were verified by hand and not sealed as checks. The verdict is therefore REPRODUCED_CLEAN for the checks that were sealed, and it says nothing about the claims that were untested or unavailable.

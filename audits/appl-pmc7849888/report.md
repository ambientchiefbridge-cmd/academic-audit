# Audit Report: Effect of a home-visiting parenting program to promote early childhood development and prevent violence: a cluster-randomized trial in Rwanda.

- Work ID: `appl-pmc7849888`
- Track: `applied-econ`
- DOI: `10.1136/bmjgh-2020-003508`
- PMCID: `PMC7849888`
- Journal: BMJ global health

## Target Work & Canonical Source Anchors

- `pmc_pmc7849888` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7849888&retmode=xml` (SHA-256: `3eb3b5cf244a6cd0382fd81e43567f0c08321ebd5aca06da6cbb5cc2f9568f88`)
- `ctgov_nct02510313` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT02510313` (SHA-256: `2b6e748f724c6d3a22ce3817539aeba64abda21bef045b9d932d0dde9657dc75`)

The target is a cluster-randomised trial of the Sugira Muryango home-visiting program in Rwanda, registered as NCT02510313. The Methods state: "Randomisation by cluster allocated n=508 families to UC and n=541 families to SM." The same section gives a total of 1049 households. Baseline counts printed in the paper are 1084 children and 1498 caregivers. The total of 1049 is the sum of the printed 508 and 541 (derived), and it matches the printed total. The audit used the cached JATS XML and the registry record listed above.

## Audited Claims & Verbatim Quotes

Three treatment-effect ratios in Table 1 were audited, each with its matching statement where one appears:

- Father engagement in childcare: Table 1 gives "1.591 (1.069, 2.368) 0.022". The Abstract gives "(OR=1.592, 95% CI 1.069 to 2.368)".
- Harsh discipline: Table 1 gives "0.741 (0.657 to 0.835) <0.001".
- Victimisation (female caregivers): Table 1 gives "0.616 (0.458 to 0.828) 0.001".

Table 2 reports counts with percentages, for example "Screens positive, disability or developmental delay 110 (28.6%)". The Abstract reports attrition as "2.0% children; 9.6% caregivers". Follow-up counts were not printed in the extracted text, so attrition was not recomputed.

## Deterministic Forensic Verification

Three checks used the `table_ratio_and_subgroup` kernel in `log_ratio_ci_midpoint` mode. Each compares the printed ratio with the midpoint of the printed 95% interval on the log scale, and compares the printed p-value with the Wald p-value implied by that interval. All three returned REPRODUCED_CLEAN.

- chk-1 (father engagement OR): printed 1.591, interval 1.069 to 2.368. Verifier log-midpoint 1.591, log-scale asymmetry z 0.0001, implied Wald p 0.0221 against printed 0.022.
- chk-2 (harsh discipline IRR): printed 0.741, interval 0.657 to 0.835. Verifier log-midpoint 0.7407, implied Wald p of about 9.5e-7 against printed "<0.001".
- chk-3 (victimisation IRR): printed 0.616, interval 0.458 to 0.828. Verifier log-midpoint 0.6158, implied Wald p 0.00134 against printed 0.001.

Other Table 1 rows were read but not counted. For the ASQ-3 gross motor row (0.294, interval 0.118 to 0.470, printed p 0.001), a hand calculation gives an implied z of 3.27 and p of 0.00106, which agrees with the printed value. This is a computed value, not a verifier result.

One further Table 1 row was seen and not checked. The perpetration (male caregivers) IRR is printed as "0.604 (0.325 to 0.110) 0.110", so the printed upper bound lies below the point estimate and repeats the printed p-value. This looks like a transcription slip in the upper bound. The row cannot be tested from the printed numbers and was not counted.

Derived checks on Table 2 were not counted. Each printed percentage was recomputed as the count divided by the column denominator from the same table. Most cells reproduce to one decimal. Six cells do not: "Screens positive" 110/386 is 28.5% (printed 28.6%), 111/384 is 28.9% (printed 29.0%), and 38/141 is 27.0% (printed 27.1%). "Any violent punishment" 180/384 is 46.9% (printed 47.0%). "Female" 371/555 is 66.8% (printed 66.9%), and 372/564 is 66.0% (printed 65.9%). The four column totals for households (374, 374, 167, 134) sum to 1049. They can be grouped as 374 + 134 = 508 and 374 + 167 = 541, which matches the arm sizes. The mapping of columns to labels could not be confirmed from the extracted text.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the three checks. The alternative considered in each case is the arithmetic midpoint of the printed interval instead of the log-scale midpoint. For the father engagement odds ratio, the arithmetic midpoint is 1.7185, which is 0.1275 above the printed 1.591. For the harsh discipline IRR, it is 0.746, about 0.0053 above the log-scale midpoint of 0.7407. For the victimisation IRR, it is 0.643, about 0.0272 above the log-scale midpoint of 0.6158. The log-scale form is the one that reproduces the printed estimates.

Rounding bounds were computed for the father engagement interval, whose bounds are printed to three decimals (each bound known to within 0.0005). Under those bounds the log-scale midpoint lies between 1.59049 and 1.59157. The table value 1.591 falls in that range. The Abstract value 1.592 does not, and lies about 0.0004 above the upper bound. This is recorded as a discrepancy. It was not counted as a failure, because the difference is in the fourth decimal and the verifier accepts it within its tolerance.

For the Table 2 cells that did not reproduce, a different per-row denominator would reproduce some of them. The value 110 gives 28.6% with a denominator of 384 or 385, 111 gives 29.0% with 383, 180 gives 47.0% with 383, and 38 gives 27.1% with 140. No integer denominator reproduces 66.9% for 371 or 65.9% for 372 within one-decimal rounding.

## Falsification Checks & Alternative Explanations

The statistical analysis paragraph states: "We defined significance as observing p < 0.05 (two tailed) for the interaction term between treatment and time." This matches the two-tailed Wald p-values that the three checks reproduced. The methods quote is attached to each check.

Alternative explanations for the observed differences were considered:

1. Asymmetric interval construction. The verifier found log-scale asymmetry of z 0.007 or less for the three ratios, and the paper does not disclose an asymmetric method. The printed intervals are therefore consistent with symmetric log-scale intervals.
2. Per-row denominators in Table 2. The Results report item-level missing data of 0.1% to 2.5%. Row-specific denominators would explain the cells that reproduce only with a different denominator. They would not explain the two female-caregiver cells, which no integer denominator reproduces.
3. Separate rounding of the text. The Abstract value 1.592 and the Table 1 value 1.591 may come from different rounding steps. This is the most likely explanation for the fourth-decimal difference, but it cannot be confirmed from the printed material.
4. Column mapping. The extracted Table 2 headers do not map one-to-one to the four numeric columns, so no arm-level comparison was made from Table 2 cells.

## Limitations & Scope of Verdict

The verdict covers three Table 1 ratios and their printed p-values, checked from printed numbers only. The mixed-effects and negative-binomial models were not refit, and no individual-level data were available. Supplementary material was not parsed, so the per-study sample sizes it lists were not checked. The Table 2 percentage discrepancies are reported above and were not counted as verified checks. The three figures in the source were not read, so no value in this report is taken from a figure image. Printed values and derived values are labelled throughout. Derived values include log-scale midpoints, Wald p-values implied by printed intervals, and percentages recomputed from printed counts. The REPRODUCED_CLEAN verdict rests on the three verified checks. It does not address the trial's design, outcome selection, or conclusions.

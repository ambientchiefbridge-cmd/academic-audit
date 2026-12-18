# Audit Report: RNA interference targeting ANGPTL3 for triglyceride and cholesterol lowering: phase 1 basket trial cohorts.

- Work ID: `clin-pmc10504078`
- Track: `clinical-trials`
- DOI: `10.1038/s41591-023-02494-2`
- PMCID: `PMC10504078`
- Journal: Nature medicine

## Target Work & Canonical Source Anchors

- `pmc_pmc10504078` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=10504078&retmode=xml` (SHA-256: `39a37096eca0a3f0115c1581944960ae1bb4b3e1338a51e1365058f3def130d9`)
- `ctgov_nct03747224` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT03747224` (SHA-256: `9d620ee51314eb5cdfba4a73599cc2131a27289c8c3642c00bfcb62de43be115`)
- `ctgov_nct04832971` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT04832971` (SHA-256: `18e319fd955a99675db3f5f8aeef3085d964bf3812fac72970f5450feb365658`)
- `ctgov_nct05217667` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT05217667` (SHA-256: `4e0d395bf22c61bd176619c8d67f5dbb6904fba13559aebd87742ee54f281d69`)

The paper reports a phase 1 basket study of ARO-ANG3, an RNA interference therapy against ANGPTL3, in healthy participants (HP) and in one hepatic steatosis cohort. The Results describe 24 active and 16 placebo participants in the single ascending dose (SAD) cohorts, 12 active participants in the multiple ascending dose (MAD) cohorts, and 6 active and 3 placebo participants in the hepatic steatosis cohort. The abstract states fifty-two healthy participants and nine participants with hepatic steatosis. The three ClinicalTrials.gov records cached for this audit are NCT03747224 (phase 1, enrollment 93 ACTUAL, primary outcome of treatment-related adverse events), NCT04832971 (phase 2, enrollment 204), and NCT05217667 (phase 2, enrollment 18, status TERMINATED). The 93 registry enrollment exceeds the 61 participants analysed in this paper; the paper states that cohorts not reported there have also completed the study. The registry-to-paper comparison was not counted as a check.

## Audited Claims & Verbatim Quotes

The audited claims are the printed participant counts, subgroup counts, and percentages in the three demographic and adverse-event tables, plus the cohort totals stated in the Results and the abstract. Quotations were taken with `desk.py quote` and are stored as `source_locator` objects in `proof.json`. The verbatim anchors used were the Table 1 sex row, the Table 1 race block, the Table 2 sex and race rows, the Table 3 denominators ("Pooled active ( n = 24)" and "Pooled Active ( n = 12)"), the Table 3 event-count and participant rows, the Results sentence beginning "In the HP single ascending dose (SAD) cohorts, 24 participants", and the abstract phrase "fifty-two healthy participants", which is stated in words and was not scored as a digit-level check.

Methods anchors used for the falsification fields were the sentences "Each participant was assigned to either active (ARO-ANG3) or placebo treatment" and "The study comprised six double-blind cohorts and eight open-label cohorts". The Methods also state that the Friedewald calculation was used for LDL-C "unless TGs were >400 mg dl -1", in which case a direct LDL-C measurement was used. This rule is relevant to one discrepancy reported below.

## Deterministic Forensic Verification

Rows run through the kernel: 11. Rows sealed: 11. All 11 are count or denominator reconciliations, and all carry a REPRODUCED_CLEAN verdict. Kernel check types: `contingency` (4 rows: Table 1 sex, Table 1 race, Table 2 sex, Table 2 race, each across all cohort columns), `supplement_conservation` in `denominator_conservation` mode (6 rows: SAD and MAD denominators, SAD and MAD TEAE event counts, SAD and MAD participants with at least one TEAE), and `claim_consistency` in `flow` mode (1 row: 24 + 16 = 40 for the single-dose cohorts, with 40 taken from the Results text).

Values are either printed in the paper's main-text tables or derived by arithmetic from them. No values were read off a figure image. Counts are exact integers. Printed percentages are at one decimal, so the rounding half-unit is 0.05 percentage points. Printed LS-mean differences are at two decimals, so each difference carries a bound of 0.01.

Sibling-variable runs were made across each table as the brief requires. For Table 1, both the sex split and the race split were run across all eight columns (pooled placebo, four single-dose active cohorts, three repeat-dose active cohorts), and every column sums to its printed n (16, 6, 6, 6, 6, 4, 4, 4). Race categories were treated as a partition because each column sums to n and the paper does not describe multi-select items. Table 2 was run the same way across its two columns (n = 3 and n = 6). All printed percentages in the checked cells reproduce at one decimal (46 cells, 0 mismatches). Age and BMI in Table 1 are median or mean values and were not counted as conservation checks.

Outside the kernel, the following were recomputed by hand. Table 3: for every printed row, the pooled active column equals the sum of its dose columns (24 and 12 participants, 65 and 44 TEAEs, and 22 and 10 participants with at least one TEAE), and the mild, moderate, severe, serious, related, possibly-related, and probably-related rows sum the same way. The related count equals possibly plus probably in all ten columns. The printed percentages in the TEAE, severity, and relationship rows reproduce. Table 5: for seven lipid variables at four doses (28 differences), the printed LS-mean difference versus placebo equals the arm value minus the placebo value to within the 0.01 bound. Six of the 28 differ from the arm-minus-placebo value by exactly 0.01, which is the bound (ANGPTL3 200 mg and TG 200 mg at -0.01; VLDL-C 35 mg and 100 mg at -0.01; ApoB 35 mg and 100 mg at +0.01). None exceeds the bound. These difference checks were not counted as substantive checks because they are model outputs with no independent count.

Discrepancies seen but not counted. First, the Table 1 pooled placebo column does not satisfy non-HDL-C equal to LDL-C plus VLDL-C. The printed values are 155.0, 125.1, and 24.0 mg/dl, so the sum of the last two is 149.1, a gap of 5.90 mg/dl. The other seven columns agree within 0.10 mg/dl. Only the pooled placebo column has a TG range above 400 mg/dl (median 110, range 54 to 727), which the Methods name as the condition for direct LDL-C measurement. The identity is therefore expected to break for that column. The paper does not state how VLDL-C was derived, so the identity rests on an inference from the seven agreeing columns. Second, the abstract's ANGPTL3 range "mean -45% to -78%" does not match any printed main-text value (the Table 5 LS-mean percentage changes are -41.39 to -78.12). Third, the abstract's TG range "median -34% to -54%" and non-HDL-C range "mean -18% to -29%" are for the three highest doses; the printed Table 5 values for those doses are a median difference of -35.48, -53.95 and -54.91 for TG, and LS-mean percentage changes of -32.42, -14.61 and -23.80 for non-HDL-C. These are different estimands from the abstract's wording, and the within-arm means and medians behind the abstract are in the supplement. None of the three abstract ranges could be recomputed from the main text.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The count checks are sensitive to any single subgroup count. If one count in a column were changed by one, the column sum would no longer equal the printed n, so every sum check in the sex, race, and denominator rows would fail. A printed percentage reproduces only when its count and denominator give a value inside the half-unit bound: for one decimal, |100 c / n - p| must be at most 0.05. For example, the Table 1 race cell of 1 of 16 gives 6.25 percent, which the paper prints as 6.3; this sits exactly on the rounding edge and is consistent with that printed value.

For the pooled placebo Friedewald discrepancy, the identity-derived LDL-C value can be derived from the printed values alone. Non-HDL-C printed as 155.0 and VLDL-C printed as 24.0 give a derived LDL-C of 131.0 mg/dl. With each printed value carrying a 0.05 rounding bound, the derived interval is 130.90 to 131.10 mg/dl. The printed LDL-C is 125.1 mg/dl, which lies outside that interval by about 5.8 mg/dl at the nearer edge. This is the value the identity requires for the column to be internally consistent under a single calculation rule. The Methods rule for direct measurement above TG 400 mg/dl is a plausible reason the printed LDL-C differs; per-participant values would be needed to test that.

## Falsification Checks & Alternative Explanations

Alternative denominators. For the sex and race checks, the denominator is the printed column n. An alternative denominator, such as excluding a participant with a missing category, would change the printed percentages in a way the printed values do not show. Every printed percentage reproduces from the printed column n, which argues against a different denominator for these tables.

Multi-select categories. The race rows are treated as mutually exclusive because every column sums to its n. The paper does not say that race was multi-select, so the partition assumption is recorded rather than tested.

Subgroup partition. For the TEAE rows, the dose cohorts partition the active participants, and the Table 3 sums reproduce for all rows. The related-TEAE row equals possibly plus probably in every column, which supports the printed relationship categories.

Pooled placebo LDL-C. The alternative explanation for the Friedewald gap is the Methods rule for direct LDL-C above 400 mg/dl. That explanation is disclosed and is not a denominator or exclusion the paper leaves undisclosed, so the gap is reported as a discrepancy and not counted. An alternative in which VLDL-C is measured directly rather than as TG/5 would also remove the identity; the paper does not state the VLDL-C method, so this cannot be excluded from the printed values.

Registry enrollment. NCT03747224 lists 93 actual enrollments, while 61 healthy and hepatic steatosis participants are analysed here. The paper states that cohorts not reported in this article have also completed, which accounts for the difference under the disclosed design. The registry primary outcome of treatment-related adverse events is consistent with the paper's stated safety primary objective, though the paper's TEAE tables report all TEAEs and related TEAEs separately.

Star markers. The significance stars in Table 5 were not checked. The mixed-model degrees of freedom are not printed, so the p-value derived from each printed difference and standard error cannot be recomputed without an assumption the paper does not state.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN on 11 count and denominator checks. It covers only the printed numbers in the main-text Tables 1, 2, and 3 and the cohort totals in the Results and abstract. No per-participant data were available, so no mean, median, standard deviation, or inferential statistic was recomputed from raw values. Extended Data tables, including the hepatic-steatosis adverse-event table, and the Supplementary Tables 1 to 6 were not in the cached JATS text and were not audited. The mixed-model estimates in Table 5 were checked only for arithmetic consistency of differences, not for model specification. The MRI-PDFF waterfall summaries in the text were not used. The three abstract ranges noted above could not be checked from the main text.

Within this scope, one discrepancy was not counted because a Methods rule disclosed by the paper accounts for it. The counts reproduce; the verdict does not assess the clinical conclusions, the trial design, or the choice of endpoints. Neutral bounds: the 11 checks test internal count arithmetic, and a clean result shows the printed counts sum and the printed percentages round as stated. It does not establish the data behind the drug-effect estimates.

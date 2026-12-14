# Audit Report: Vitamin D and marine omega 3 fatty acid supplementation and incident autoimmune disease: VITAL randomized controlled trial.

- Work ID: `clin-pmc8791065`
- Track: `clinical-trials`
- DOI: `10.1136/bmj-2021-066452`
- PMCID: `PMC8791065`
- Journal: BMJ (Clinical research ed.)

## Target Work & Canonical Source Anchors

- `pmc_pmc8791065` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8791065&retmode=xml` (SHA-256: `c5684cc38f3f4d97bb28371522b5b520e8fba68f73ffcb4605c7d154d716997a`)
- `ctgov_nct01169259` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT01169259` (SHA-256: `94878b53d177640f6e940169fe116a0b21ea6332c36938cf99fab416dd084f0f`)
- `ctgov_nct01351805` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT01351805` (SHA-256: `8533060f45a0896f376144db2da2e0ca844c685948a460f1b891cd29534aab27`)

The target is the VITAL trial report: a nationwide, double-blind, placebo-controlled, two-by-two factorial randomized trial of vitamin D3 (2000 IU/day) and marine omega 3 fatty acids (1 g/day) in 25,871 adults. Men were 50 years or older and women 55 years or older at enrollment. Randomization ran from November 2011 to March 2014, and the printed median follow-up is 5.3 years. The primary endpoint is confirmed incident autoimmune disease, with diagnoses confirmed by two blinded physicians from medical records. The two registry records are the ancillary study (NCT01351805) and the parent trial (NCT01169259). Registry JSON was cached and hashed, but it was used only to confirm the identifiers; no registry-to-paper outcome comparison is part of this bundle.

The canonical text is the JATS full text. The abstract, Methods, Results, Tables 1 to 4 and their footnotes were used. Figure 1 (cumulative incidence curves) and the supplementary tables were not used, and no value in this report was read from a figure image.

## Audited Claims & Verbatim Quotes

The primary claims are the printed hazard ratios and event counts in Table 2 and Table 3. Table 2 gives "Confirmed autoimmune diseases 123 155 0.78 (0.61 to 0.99) 0.05" for vitamin D against placebo. Table 3 gives "Confirmed autoimmune disease 130 148 0.85 (0.67 to 1.08) 0.19" for omega 3 against placebo.

The abstract gives the four-group event counts: 63 participants with both active agents, 60 with vitamin D only, 67 with omega 3 only, and 88 in the reference arm. The Methods give the randomized arm sizes as "vitamin D, n=12 927; omega 3 fatty acids, n=12 933" and "vitamin D placebo, n=12 944; omega 3 fatty acid placebo, n=12 938". The abstract gives the sex split as "12 786 men ≥50 years and 13 085 women ≥55 years", and Table 1 prints "Female sex 13 085 (50.6)".

The text states that vitamin D reduced autoimmune disease by 22% and omega 3 by 15%. These figures are 1 minus the printed hazard ratios (0.78 and 0.85), so they are derived values and were recomputed here. Quotes were extracted with the desk quote tool and checked against the cached JATS XML.

## Deterministic Forensic Verification

Seven substantive checks were run. Each value below is labeled as printed (taken from the paper), derived (computed in this audit from printed values), or read from a figure (none).

1. chk-1, table_ratio_and_subgroup (log-ratio CI midpoint), vitamin D primary hazard ratio. Printed: HR 0.78, 95% CI 0.61 to 0.99, P 0.05. Derived: the geometric mean of the two CI limits is 0.7771, and across the rounding bounds of the limits it ranges from 0.772 to 0.782, which reproduces the printed 0.78. The Wald P implied by the interval is 0.0443 nominal (0.034 to 0.057 across rounding bounds), which is compatible with the printed 0.05. Result: clean.
2. chk-2, table_ratio_and_subgroup (log-ratio CI midpoint), omega 3 primary hazard ratio. Printed: HR 0.85, 95% CI 0.67 to 1.08, P 0.19. Derived: geometric mean 0.8506 (range 0.846 to 0.856); Wald P 0.182 nominal (0.156 to 0.210 across rounding bounds), compatible with 0.19. Result: clean.
3. chk-3, supplement_conservation (denominator conservation), vitamin D randomized arms. Printed: 12,927 and 12,944 against a total of 25,871. Derived sum: 25,871. Result: clean.
4. chk-4, supplement_conservation (denominator conservation), omega 3 randomized arms. Printed: 12,933 and 12,938 against 25,871. Derived sum: 25,871. Result: clean.
5. chk-5, supplement_conservation (denominator conservation), sex partition. Printed: 13,085 women and 12,786 men (abstract) against 25,871. Derived: 13,085 divided by 25,871 is 50.58 percent, which rounds to the printed 50.6 in Table 1. Result: clean.
6. chk-6, supplement_conservation (denominator conservation), vitamin D arm confirmed events. Printed: 123 events (Table 2) split as 63 with both agents and 60 with vitamin D only (abstract). Derived sum: 123. Result: clean.
7. chk-7, supplement_conservation (denominator conservation), omega 3 arm confirmed events. Printed: 130 events (Table 3) split as 63 with both agents and 67 with omega 3 only (abstract). Derived sum: 130. Result: clean.

Descriptive values derived for context, not used as checks: crude event proportions were 123/12,927 = 0.951 percent for vitamin D against 155/12,944 = 1.197 percent for placebo, a crude ratio of 0.795. For omega 3 they were 130/12,933 = 1.005 percent against 148/12,938 = 1.144 percent, a crude ratio of 0.879. These are unadjusted and do not use person-time, so they are not expected to equal the Cox hazard ratios.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram follows the path from the canonical JATS source through the seven checks to the verdict. The mechanism tested here is internal consistency: a check would fail if a printed hazard ratio were not the center of its printed interval, or if the arm and event counts did not partition the printed totals. Neither failure occurred.

Rounding bounds. The printed hazard ratios carry two decimals, so each printed limit carries a half-unit of 0.005. Across those bounds the derived geometric mean for the vitamin D interval spans 0.772 to 0.782 and includes the printed 0.78. For the omega 3 interval it spans 0.846 to 0.856 and includes the printed 0.85. The derived P values are computed from the same bounds and are reported above.

Would-be-flagged thresholds. Under the kernel tolerance, a P row flags only when the derived and printed values differ by more than two half-units. For the vitamin D primary P (printed 0.05, half-unit 0.005), a row would flag only if the derived value were below 0.04 or above 0.06. The nominal derived value is 0.044, so it does not flag. For the omega 3 primary P (printed 0.19), the flag band is below 0.18 or above 0.20. The nominal derived value is 0.182, which does not flag but sits close to the lower edge. Count sums have no tolerance and would flag on any nonzero difference, so the one-participant category gaps described under falsification are recorded as discrepancies, not as flags.

Counterfactual value. On the printed vitamin D interval, a hazard ratio of 0.785 would give a Wald P of exactly 0.05. That value sits at the upper edge of the rounding range for the printed 0.78, so the printed P is reproduced at the boundary of the rounding bounds and not by a material shift in the estimate.

## Falsification Checks & Alternative Explanations

Each check cites a methods statement from the paper as its methods_quote. For the hazard-ratio checks this is the Statistical analyses sentence describing age, sex, race, and randomization adjustment. For the count checks it is the randomization sentence, the population sentence, or the abstract group description.

Alternative explanations considered. First, rounding: both primary P values are compatible with rounding of the printed hazard ratios and interval limits, so no finding is drawn. Second, the variance estimator: the derived P values use a Wald approximation from the interval, while the paper's Cox models may use a different variance estimator or a likelihood-based test, so a small difference from the printed P is expected and is not a finding. Third, adjustment: Table 2 is adjusted for age, sex, race, and omega 3 randomization, and Table 4 for age, sex, and race only; the hazard ratios were not recomputed under either model, so a difference between adjusted and unadjusted values is an explanation that this audit cannot test.

Discrepancies recorded but not counted, per the audit rules:

1. Whole-row duplication across tables. The row "Confirmed rheumatoid arthritis 15 24 0.58 (0.30 to 1.13) 0.11" appears in Table 2 (vitamin D comparison) and in Table 3 (omega 3 comparison) with identical counts, ratio, interval, and P. This is recorded as a possible copy-paste candidate, not a finding.
2. Whole-row duplication within Table 4. The tuple "0.85 (0.38 to 1.89) 0.69" appears in the rheumatoid arthritis block for both the "Vitamin D active/omega 3 placebo" row and the "Vitamin D placebo/omega 3 active" row with identical P. Not counted, for the same reason.
3. Category sums one participant short in the treated arms. The vitamin D confirmed-disease categories in Table 2 (15, 31, 21, 15, 40) sum to 122 against a total of 123, and the omega 3 categories in Table 3 (15, 34, 12, 23, 45) sum to 129 against 130. The text describes the categories as covering all disease, so the one-participant gap is recorded but not counted. The placebo arms sum above their totals (157 against 155, and 150 against 148), which would be consistent with participants reporting more than one disease, so no conclusion is drawn about the treated arms from that pattern.
4. Table 1 percentage rounding. The vitamin D treatment female share is 6,547 of 12,927, or 50.65 percent, against the printed 50.7. The omega 3 placebo income share is 4,285 of 11,630, or 36.84 percent, against the printed 36.9. Both differences are below 0.2 percentage points and are not counted.
5. Primary P at the threshold. The printed P of 0.05 for the vitamin D primary endpoint is compatible with the CI-derived value (0.044 nominal, 0.034 to 0.057 across bounds). The interval excludes 1, so the significance decision agrees with the printed P, but the rounded values alone do not fix whether the exact P lies below or above 0.05. Not counted.

## Limitations & Scope of Verdict

The verdict covers only internal consistency of printed values in the JATS full text: the hazard ratios, intervals, and P values for the primary and secondary endpoints, the arm and event counts, and the sex partition. It does not verify trial data, the Cox models, the outcome adjudication, or the choice of analysis. Individual-level data are not public, so no hazard ratio was recomputed from person-time data.

The supplementary tables and the supplementary figure were not in the cache and were not used. Figure 1 was not read, and no value came from a figure image. The ClinicalTrials.gov snapshots were used to confirm identifiers only. The clean result applies to the seven checks listed above; it says nothing about whether the trial design, the adjudication of diagnoses, or the interpretation of the borderline vitamin D P value is correct.

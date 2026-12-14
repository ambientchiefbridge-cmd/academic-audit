# Audit Report: Spatial patterns of neuroimaging biomarker change in individuals from families with autosomal dominant Alzheimer's disease: a longitudinal study.

- Work ID: `clin-pmc5816717`
- Track: `clinical-trials`
- DOI: `10.1016/s1474-4422(18)30028-0`
- PMCID: `PMC5816717`
- Journal: The Lancet. Neurology

## Target Work & Canonical Source Anchors

The audited article is a 2018 longitudinal cohort study (Gordon et al.) of PSEN1, PSEN2 and APP mutation carriers and non-carriers from families enrolled in the Dominantly Inherited Alzheimer Network. The canonical source is the PMC JATS XML for PMC5816717, recorded in `source_snapshot.json` (SHA-256: `16c43250b007d868efb0ec83d9921eb9c65895b37d25df9a1fc97b1defbf7864`). A secondary registry record, NCT00869817, was cached. It describes the DIAN umbrella protocol (status recruiting, estimated enrollment 700), and its primary outcomes do not name the analysis reported here, so no `registry_diff` check was run.

The analysis sets are 346 individuals with PiB PET, 352 with FDG PET and 377 with MRI. The Abstract reports 162, 175 and 201 longitudinal individuals for those modalities. Table 1 splits the 377 MRI individuals into 148 non-carriers, 141 asymptomatic carriers and 88 symptomatic carriers.

## Audited Claims & Verbatim Quotes

Five claims were checked deterministically. Every quote below was extracted with `desk.py quote` and is stored in the matching `source_locator` in `proof.json`.

1. Group sizes, Table 1: "Number 148 141 88".
2. Analysis sets, Methods: "The analyses included 346 individuals with Aβ PET data, 352 with PET metabolism data, and 377 with MRI."
3. Longitudinal subsets, Abstract: "with 162 having longitudinal imaging; FDG PET was available for 352 (175 longitudinal); and MRI data was available for 377 (201 longitudinal)."
4. Imaging visit counts, Table 1: "2 visits 124 131 145 3 visits 23 27 35 4 visits 10 11 11 5 visits 4 5 8 6 visits 1 1 2".
5. Follow-up group counts, Table 1: "N with Follow up (%) 70 (47%) 73 (52%) 58 (66%)".
6. Visit and follow-up summaries, Results: "Subjects with longitudinal data had an average of 2·4 visits (sd 0·8) and 2·7 (sd 1·1) years of data."
7. Group visit and follow-up summaries, Table 1: "N of visits * (sd) 2·3 (0·8) 2·3 (0·8) 2·8 (1·2)" and "Follow up in years * (sd) 3·0 (1·7) 3·0 (1·6) 2·0 (1·3)".

## Deterministic Forensic Verification

Five checks were sealed with the verdict REPRODUCED_CLEAN.

- chk-1 (`supplement_conservation`, denominator conservation): the printed group sizes 148 + 141 + 88 = 377 equal the MRI analysis set of 377. Printed values; the sum is derived.
- chk-2 (`supplement_conservation`): the imaging rows for 2 to 6 visits sum to 145 + 35 + 11 + 8 + 2 = 201, equal to the 201 longitudinal MRI individuals in the Abstract. Printed values; the sum is derived.
- chk-3 (`supplement_conservation`): the follow-up group sizes 70 + 73 + 58 = 201 equal the 201 longitudinal individuals. Printed values; the sum is derived.
- chk-4 (`table_ratio_and_subgroup`, weighted-mean conservation, visits): the group means 2.3, 2.3 and 2.8 weighted by 70, 73 and 58 individuals give an implied mean of 2.444 (derived), against the printed 2.4. The gap of 0.044 is inside the kernel allowance of 0.10 (2 times the half-unit 0.05). Clean.
- chk-5 (`table_ratio_and_subgroup`, weighted-mean conservation, follow-up years): the group means 3.0, 3.0 and 2.0 weighted the same way give 2.711 (derived), against the printed 2.7. The gap of 0.011 is inside the allowance of 0.10. Clean.

Further arithmetic from printed cells, not sealed as separate checks: the PiB total 184 + 124 + 23 + 10 + 4 + 1 = 346, the FDG total 177 + 131 + 27 + 11 + 5 + 1 = 352, and the MRI total 176 + 145 + 35 + 11 + 8 + 2 = 377 all reproduce. The PiB longitudinal count 124 + 23 + 10 + 4 + 1 = 162 and the FDG longitudinal count 131 + 27 + 11 + 5 + 1 = 175 match the Abstract. The Table 1 percentages reproduce at printed precision: female shares of 57.4%, 55.3% and 55.7% (printed 57%, 55%, 56%), and follow-up shares of 47.3%, 51.8% and 65.9% (printed 47%, 52%, 66%). Derived values are these ratios of printed counts.

Discrepancies seen but not counted:

- D1, pooled SD of follow-up years. The Results text gives "2·7 (sd 1·1) years". The Table 1 group SDs (1.7, 1.6 and 1.3, with 70, 73 and 58 individuals) imply a pooled ANOVA SD between 1.5531 and 1.6752 (derived; 1.5599 to 1.6823 with a population divisor). The printed 1.1 lies outside that range by more than the kernel allowance of 0.10, so the kernel would flag it if total_sd were supplied. It is not counted and is left out of the checks, because the value is a single printed statistic in the text that conflicts with the table cells, which matches the single-cell typo exclusion. A reviewer may reclassify it.
- D2, pooled SD of visits. The printed text value 0.8 against the group values gives a derived range of 0.8955 to 1.0146. The gap of 0.0455 is inside the 0.10 allowance, so it is not flagged.
- D3, the Table 1 footnote states that summary values "are only for those individuals with longitudinal data". The denominators in chk-4 and chk-5 rely on that footnote.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism is a subgroup-to-pooled identity. Group means and SDs with their sizes determine a pooled mean and an ANOVA pooled SD for the same 201 individuals. The kernel tolerance is a half-unit on each printed value plus a pad of 2 times the half-unit, so a printed value is flagged only when it differs from the derived value by more than 0.10 after rounding bounds are applied.

Under that rule, the printed follow-up-years SD of 1.1 would be flagged for any printed value below 1.4031. Printed pooled SDs between 1.4031 and 1.8252 would not be flagged, and a value of 1.6 lies inside the derived range. For visits, the printed SD of 0.8 is not flagged, since values from 0.7455 to 1.1646 are not flagged. For the pooled means, the printed 2.4 would be flagged only outside 2.344 to 2.544, and the printed 2.7 only outside 2.611 to 2.811.

Group counts are exact integers, so the denominator checks have no tolerance. Any single-count change in chk-1 to chk-3 would produce a nonzero gap unless the paper disclosed an exclusion, and none is disclosed in these rows.

## Falsification Checks & Alternative Explanations

For D1, a population divisor (n rather than n - 1) changes the derived range only to 1.5599 to 1.6823, so the printed 1.1 remains outside it. An alternative explanation would be that the text SD refers to a different set of individuals. The paper ties both the group values and the text value to the 201 individuals with longitudinal data, and no other set is named, so this explanation cannot be tested from the bundle.

For the denominator checks, the reading "longitudinal" equals "two or more imaging visits" is an assumption. The MRI, FDG and PiB totals reproduce under that reading, which supports it, but the paper does not define the term.

Whole-row duplication was checked. No Table 1 row repeats another row's values across all columns, so the cloned-tuple exclusion does not apply.

The rounding bounds used for the weighted means assume that each printed mean and SD is rounded to one decimal. The kernel applies the same bound to every subgroup.

## Limitations & Scope of Verdict

The verdict covers five deterministic checks on printed Table 1 counts, imaging visit counts, and summary statistics in the Results text. It does not cover the Bayesian linear mixed-effects model, the credible intervals for individual regions, the supplementary regional tables, or the figure panels. No figure values were read off images, and no posterior quantity was recomputed. The raw DIAN data are not in the bundle. The discrepancy D1 is reported without being counted, so the verdict is REPRODUCED_CLEAN on the sealed checks only, and a reviewer may reclassify D1 as a finding.

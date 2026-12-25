# Audit Report: Brain volumes as predictors of tDCS effects in primary progressive aphasia.

- Work ID: `clin-pmc7709910`
- Track: `clinical-trials`
- DOI: `10.1016/j.bandl.2019.104707`
- PMCID: `PMC7709910`
- Journal: Brain and language

## Target Work & Canonical Source Anchors

- `pmc_pmc7709910` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7709910&retmode=xml` (SHA-256: `077a5d07f557f5a19fcdb28a7256067b4b3685376a345b58792c764312ad12b1`)
- `ctgov_nct02606422` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT02606422` (SHA-256: `25135aa4f43e19ee5948cae0889c4e19028b951faf25e097f982679dcb080141`)

The target is a secondary analysis of the first therapy phase of a randomized trial in people with primary progressive aphasia (PPA). Thirty participants (15 male; 9 nfvPPA, 14 lvPPA, 7 svPPA) were randomized to anodal tDCS over the left inferior frontal gyrus or sham during a written naming and spelling therapy phase. The paper relates regional brain volumes to the change in letter accuracy at three follow-up times, for trained and untrained words. The parent trial is registered as NCT02606422. Its record lists a start month of 2013-04 and a first submission date of 2015-11-11, which the precheck counted as 954 days after the start; this is reported as an observation and is not a sealed check. The paper was published online in 2019 and the precheck found no retraction, correction or newer version.

## Audited Claims & Verbatim Quotes

The audited claims are the baseline comparability statements in Section 2.1, the summary demographics in Section 2.1 and Table 1, and the cross-reference between Table 2 and Section 3.3. Quotes below are taken with the repository's quote tool from the JATS source.

- Baseline comparability: "(trained: t(27.64) = 0.47, p = 0.64; untrained: t(27.92) = 1.35, p = 0.19)".
- Language severity: "language severity in the language item of the FTLD-CDR (t(27.73) = 0.51, p = 0.62)".
- Age: "Patients were on average 66.4 (± 6.7) years old".
- Language item: "as measured by the FTDCDR language item (1.9 ± 0.8)".
- Table 2 and Section 3.3: "Left Middle Frontal Gyrus 8.9% -0.97 p < 0.001" and "ΔR 2 = 8.9%, β = -0.97, p < 0.001".

## Deterministic Forensic Verification

Rows run: four printed statistics in Section 2.1 (three t tests and the variant-by-group Fisher test, of which only the t tests are kernel-testable), two summary rows of Table 1 (age, language item) checked against the overall values in the text, and one matched value pair from Table 2 and Section 3.3. I sealed six checks: three nhst checks, two subgroup weighted-mean checks, and one matched claim check. The five substantive checks are the three nhst checks and the two subgroup checks. Every sealed check reproduces.

Sealed results: the trained-word baseline t test (t = 0.47, df = 27.64, p = 0.64) reproduces, with a recomputed p of 0.642. The untrained-word baseline t test (t = 1.35, df = 27.92, p = 0.19) reproduces, with a recomputed p of 0.188. The language-severity t test (t = 0.51, df = 27.73, p = 0.62) reproduces under rounding: the recomputed p is 0.614, and the range implied by the rounding interval of t (0.6106 to 0.6175) overlaps the window that prints as 0.62. The age subgroup check gives a weighted mean of 66.40 against the printed 66.4 and a pooled-SD range of 6.66 to 6.79 against the printed 6.7. The language subgroup check gives a weighted mean of 1.853 against the printed 1.9, a gap of 0.047 that sits inside the two half-unit tolerance of 0.10, and a pooled-SD range of 0.737 to 0.841 against the printed 0.8.

Sibling variables of Table 1: gender and variant counts reconcile to group sizes (8 + 8 = 16, 7 + 7 = 14, 8 + 4 + 4 = 16, 6 + 5 + 3 = 14), but they are count-only sums with no printed percentages and were not run as conservation checks. Baseline trained and untrained means have no printed overall value, so no conservation check could be run on them. Each sibling with a printed overall value (age and language) was run, and neither failed.

Values derived but not sealed: the Welch t from the Table 1 baseline summaries reproduces both printed baseline tests (trained t = -0.473, df = 27.63, p = 0.640; untrained t = -1.349, df = 27.92, p = 0.188). The Fisher exact p for the variant-by-group table, computed by full enumeration of the 2 x 3 table with margins 16, 14 and 14, 9, 7, is 0.896, consistent with the printed 0.90. The kernel does not compute exact Fisher for tables larger than 2 x 2, so this value is not sealed.

Discrepancies and near-threshold rows not sealed:

- Results 3.1 p-values. The paper states that p-values are exact and non-parametric. Wald p-values from the printed estimate and SE would be 0.170 (printed 0.18), 0.345 (printed 0.395, a difference of about 0.05), 0.036 (printed 0.04), 0.084 (printed 0.065) and 0.027 (printed 0.04, untrained two months). These cannot be tested without the exact procedure, so they are inconclusive, and the 0.395 and 0.065 rows are noted because the Wald values differ from them most.
- GEE estimates versus raw Table 1 differences. The raw group differences in change means are 10.6, 8.7, 16.3, 3.2, 2.0 and 11.9, against GEE additional gains of 10.7, 6.8, 15.7, 3.8, 2.0 and 12.4. The two-week trained-word row differs by 1.9. The GEE model's covariates and working correlation are not stated, and sample sizes change across time points (the Table 1 note gives reduced n at two weeks and two months), so these are inconclusive.
- Table 2 values other than l-MFG were compared by reading against Sections 3.2 and 3.3 and match. They were not run as kernel matched checks.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The regression results in Table 2 cannot be counterfactually recomputed from the printed summaries, because they depend on individual-level volumes and a cross-validated forward selection. The sensitivity analysis is therefore limited to the summary statistics. For the language t test, the printed t of 0.51 implies a true t between 0.505 and 0.515, which yields a p between 0.6106 and 0.6175. The printed p of 0.62 implies a window of 0.615 to 0.625, and the two windows overlap, so no printed value needs to change for the pair to be consistent. Derived from the printed group means, the language difference would need to be about 0.15 rather than the printed 0.10 for the Welch t to reach 0.51. The rounding range of the two printed means spans 0 to 0.20, so this is possible within rounding.

For the subgroup checks the sensitivity bounds come from the kernel's own tolerances: a half unit at the printed decimals for each mean and SD, and two half units for the weighted-mean gap. The age check passes with a gap of 0.00. The language check passes with a gap of 0.047 against a tolerance of 0.10.

## Falsification Checks & Alternative Explanations

Alternative explanations for the baseline t tests were tested by recomputing with the degrees of freedom the paper prints, which reproduce, and by recomputing from the Table 1 summaries, which also reproduce. A pooled-variance test would give a different df, but the paper's printed df values match the Welch formula, so the Welch reading is the one that reproduces.

For the language t test, an alternative explanation is that the printed means were rounded to one decimal. The rounding range of the printed means is wide enough to produce the printed t, so the summary does not disprove the printed value. A different df (28 instead of 27.73) changes the recomputed p by less than 0.001 and does not move the result.

The p-value differences in Results 3.1 have a plausible benign explanation: the paper uses a GEE model with robust variance and exact non-parametric p-values, whose details are described in Tsapkini et al. (2018) and not in this paper. This is an unstated method, so it is reported as inconclusive rather than as a finding.

The raw-versus-GEE difference at two weeks has a plausible explanation in the reduced sample sizes at that time point. The paper gives the reduction counts but not the model specification, so the difference cannot be attributed.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN and covers only the six sealed checks and the derived values listed above. Five of the six sealed checks are substantive. The matched check on Table 2 is a text-to-table consistency check and is counted only as a supporting check.

The verdict does not cover the Table 2 regression results, the cross-validated delta R2 values, the stepwise selection, or the volumetric predictions, because they require individual-level data that the paper does not publish. The Results p-values and GEE estimates are reported as inconclusive for the stated reason. The supplementary material, which the precheck counted as one file, was not analysed. The registry record was read for dates only; no registry_diff comparison was run, because the analyzed volumetric outcomes are not mapped to the registered primary outcome in this audit.

Neutral scope: this report describes printed numbers, verbatim source quotes and deterministic kernel outputs. It makes no statement about the authors' intent, and it does not assess the clinical or theoretical merit of the hypotheses.

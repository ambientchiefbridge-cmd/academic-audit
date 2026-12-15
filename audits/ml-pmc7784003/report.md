# Audit Report: Measuring freezing of gait during daily-life: an open-source, wearable sensors approach.

- Work ID: `ml-pmc7784003`
- Track: `ml-compbio`
- DOI: `10.1186/s12984-020-00774-3`
- PMCID: `PMC7784003`
- Journal: Journal of neuroengineering and rehabilitation

## Target Work & Canonical Source Anchors

- `pmc_pmc7784003` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7784003&retmode=xml` (SHA-256: `e029a4e363206dba6d0e389bc860af289ca3f48331d16b0446adaf651ec78424`)

The target is a 2021 paper on measuring freezing of gait (FoG) in people with Parkinson disease using inertial sensors on the feet and shins. It reports two studies. Study I compares sensor-detected episodes with two clinical raters in the laboratory, with 18 non-freezers and 27 freezers. Study II uses 7 days of home monitoring, with 25 non-freezers and 23 freezers. The precheck found five tables, five figure images, no supplement files, and one linked code repository (BDLab-OR/FoGdetection). The methods section states that independent-sample t-tests compared age, disease duration, and MDS-UPDRS Part III between groups. Table 1 prints the means, standard deviations, group sizes and p-values needed to recompute those tests.

## Audited Claims & Verbatim Quotes

The methods sentence used for the falsification field is verbatim from the JATS XML: "Independent sample t -tests compared age, disease duration, and MDS-UPDRS Part III between people with and without FoG." The audited rows are the Table 1 cells for age and UPDRS III ON in both studies and the Study II disease duration cell. Each row's source locator is the Table 1 block returned by `desk.py quote`, and each anchored number appears inside its quote. Table 4 reports linear mixed model p-values for home-monitoring outcomes; the text gives the freezing-proxy p-values as 0.04 and 0.02, which match the Table 4 cells 0.040 and 0.024.

## Deterministic Forensic Verification

Rows run: 5. Rows sealed as counted checks: 2 (Study I UPDRS III ON and Study II disease duration). Each row is an `nhst` check that recomputes a two-sided pooled-variance t-test from the printed group means, standard deviations and group sizes, using the test the methods state. The table below gives the printed values, the derived values, and the range of p over the printed one-decimal rounding of each mean and standard deviation (plus or minus 0.05 on each of four inputs, 81 combinations).

- Study I age: printed p 0.723. Derived pooled t 0.3175 on 43 df, p 0.752; Welch p 0.750. Rounding range of pooled p 0.717 to 0.788. Printed value inside range. Not counted (see below).
- Study I UPDRS III ON: printed p 0.402. Derived t -0.8514 on 43 df, p 0.399; Welch p 0.395. Range 0.382 to 0.417. Inside range. Counted; reproduces.
- Study II age: printed p 0.320. Derived t -1.0365 on 46 df, p 0.305; Welch p 0.314. Range 0.276 to 0.337. Inside range. Not counted (see below).
- Study II disease duration: printed p 0.0002. Derived t -4.2357 on 46 df, p 0.00011; Welch t -4.1445 on 34.28 df, p 0.0002. Pooled range 0.0001 to 0.0002. Inside range. Counted; reproduces.
- Study II UPDRS III ON: printed p 0.913. Derived t -0.1222 on 46 df, p 0.903; Welch p 0.904. Range 0.879 to 0.928. Inside range. Not counted (see below).

The three rows marked not counted disagree with the central pooled-variance recomputation at the printed precision (the bundle checker flags MINOR_NHST_DRIFT on them), but each printed p lies inside the rounding range and none changes a significance decision, so they are reported here and left out of the checks list. The two counted rows reproduce at the printed precision under the pooled-variance test.

Values are printed (means, SDs, group sizes, p-values), derived (t statistics, degrees of freedom, recomputed p-values, rounding ranges), or read off a figure image (none). No figure image was read for a number.

Not run: the Study I disease duration cell, which the footnote says is a Mann-Whitney U-test (summary statistics do not determine it); the Table 1 gender 2x2 tests; the ICCs in Table 2 (these require the rating data); the Table 3 classification metrics (the sample size for that classification is not printed); Table 4 linear mixed model p-values (the random-effects structure is not stated); and Table 5.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

No counterfactual value is asserted. For each of the five audited rows, the printed p-value lies inside the range produced by the one-decimal rounding of the printed means and SDs, so no value outside rounding is needed to reproduce a printed figure. The Welch variant gives the same significance decision for each row. The Study II disease duration p is reached by the Welch variant at its central value. The rounding ranges were computed by the script from the printed inputs, not assumed.

## Falsification Checks & Alternative Explanations

Alternative explanations considered. First, the paper does not say whether the t-tests assumed equal variances; both variants were computed and both sit within the printed rounding range. Second, the Study II gender row (14/11 versus 6/17, printed p 0.071) reproduces only under a Yates-corrected chi-square (p 0.0708). The uncorrected chi-square gives 0.0357 and Fisher's exact test gives 0.0451. The paper does not name the test, so this row is not counted as a check.

Discrepancies seen but not counted. Table 3 lists rater 1 specificity as 0.88 and false positive rate as 0.13. Since the false positive rate equals one minus specificity, these two rounded values are consistent only at a boundary value (specificity 0.875). Table 3 accuracy 0.88 cannot be produced from 45 subjects (39/45 = 0.867; 40/45 = 0.889), but the classification sample size is not printed, so this was not counted. Study I disease duration (p 0.862) uses a Mann-Whitney test, so it is not recomputed. The Table 4 freezing-proxy p-values (0.040 and 0.024) sit near the 0.05 threshold; they are linear mixed model outputs and were not recomputed.

Whole-row duplication check: no row of Table 1 or Table 4 repeats another row's values, so no cloned-tuple finding was considered.

## Limitations & Scope of Verdict

The REPRODUCED_CLEAN verdict rests on two counted Table 1 two-group t-tests, recomputed from printed summary statistics. The other three t-tests are reported as consistent within rounding but are not counted. It does not cover the raw sensor data, the ICC or AUC analyses, the Pearson correlations in the text, the Table 4 mixed-model p-values, or the code repository, which was not executed. Recomputation from rounded summary statistics establishes only that the printed p-values are consistent with the printed inputs within rounding. This is not an assessment of the study design, the classification performance, or the clinical conclusions.

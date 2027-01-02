# Audit Report: Human acute inflammatory recovery is defined by co-regulatory dynamics of white blood cell and platelet populations.

- Work ID: `nutr-pmc9395541`
- Track: `nutrition-epi`
- DOI: `10.1038/s41467-022-32222-2`
- PMCID: `PMC9395541`
- Journal: Nature communications

## Target Work & Canonical Source Anchors

- `pmc_pmc9395541` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=9395541&retmode=xml` (SHA-256: `5f5bc7eee544e3b0d16d46d38c8d0b28351b70adff02e4d2ec55fcc74e8ab5bd`)

The article reports a recovery pattern in white blood cell (WBC) and platelet (PLT) counts after cardiac surgery, six other surgical procedures, and three infectious and two ischemic conditions. The cardiac cohort has 4,693 patients after exclusions: an exploratory set of 3,168 (surgery from 01-01-2016 to 30-09-2018) and a validation set of 1,525 (surgery from 01-10-2018 to 31-12-2019). The canonical source is the PMC JATS XML above. Its only table is Table 1, which gives cohort sizes, sex, pre-operative blood counts and 30-day mortality for 12 cohorts. The figure legends and results text were used as printed. Figure images were not read, so no value in this report was taken from a figure image. Supplementary tables and the supplementary software were not retrieved.

## Audited Claims & Verbatim Quotes

Table 1 prints the number of patients, the number and percentage of male patients, and the number and percentage of 30-day deaths for each of the 12 cohorts. The gender and mortality rows were recomputed from their counts. The Discussion reports that 0.5% (25/4693) of cardiac patients, 5% (314/6240) of MI patients and 89% (4209/4730) of sepsis patients had a WBC pattern that the paper describes separately. The validation paragraph reports 97% (29/30) and 83% (25/30) of deaths, and specificities of 71% (865/1226) and 92% (1125/1226).

The Results text gives the median adjusted R-squared of the individual-patient model fits as 0.84 for WBC and 0.92 for PLT. The legend of Figure 3 gives 0.85 for WBC and 0.95 for PLT: "with a median adjusted R 2 of 0.95 following a variable delay". The text gives the day-4 relative risk as "33 on day 4 (CI: 15–75, 1.6–53%)". The legend of Figure 4b gives the same point estimate, day and percentages as "33-fold increased relative risk of adverse outcomes (CI: 13–79, 53% vs 1.6%)".

The text also reports relative risks with intervals for the other cohorts: 14x (8.0–24.1) on day 3 and 22x (11.7–39.8) on day 5 in the deviation analysis; 32 (13–79) on day 3 and 33 (15–75) on day 4; 9.2 (2.7–31.2) for COVID-19 mortality; 4.9 (3.1–7.6) for myocardial infarction mortality; and 10.1 (4–26) for hip replacement. The Methods state that the cardiac cohort was split into exploratory and validation sets by date, and that "each cohort was split evenly" for the other cohorts.

## Deterministic Forensic Verification

The audit ran 5 sealed checks: 4 contingency checks that recompute 31 printed percentages from their counts and denominators, and 1 matched-value claim check. All 31 percentages reproduce at their printed decimals. Table 1 male percentages were recomputed for 12 cohorts, mortality percentages for 12 cohorts, the three percentages in the discussion, and the four validation-cohort figures (71, 92, 97 and 83 per cent). Each count was divided by the printed denominator and rounded half-up to the printed decimals. The specificity 865/1226 is 70.55% and rounds to 71; 1125/1226 is 91.76% and rounds to 92.

One matched-value check is sealed as a mismatch. It compares the day-4 relative risk and its 95% interval in the Results text, 33 (15 to 75), with the Figure 4b legend, 33 (13 to 79). The estimates agree. The bounds are printed to zero decimals, so the allowed gap is 1. The lower bounds differ by 2 and the upper bounds by 4, so both fail. The finding is tier 2 and does not affect the direction or significance of the result.

The model-fit medians were compared and not sealed. The text gives 0.84 for WBC and 0.92 for PLT "for all patients with sufficient data across all inflammatory cohorts" and cites Figure 2d. The Figure 2d legend gives 0.85 and 0.95 for "most patients with good outcomes", and the Figure 3 legend gives the same two values under a title about recovering patients. The printed populations are different, so the 0.03 gap for PLT is inconclusive.

The relative-risk intervals were checked by recomputing the geometric midpoint of each log-scale interval and comparing it with the printed point estimate, using the rounding bounds of each printed bound. Midpoints were computed for 7 printed ratios: 14 (13.9), 22 (21.6), 32 (32.0), 33 (33.5, with rounding bounds 32.8 to 34.2), 9.2 (9.18), 4.9 (4.85), and 10.1 (10.2, with bounds 9.5 to 10.9). All seven agree with their printed point estimates within the rounding bounds, so none is sealed. The Figure 4c legend values (10x for hip replacement, 9x for COVID-19 mortality, 5x for myocardial infarction mortality) agree with the text values 10.1, 9.2 and 4.9 after rounding to zero decimals.

The text also gives 25/4693 ≈ 0.53%, 314/6240 ≈ 5.03% and 4209/4730 ≈ 88.99%, and the cohort split 3,168 + 1,525 = 4,693, which reconciles.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the day-4 lower bound, the text value 15 and the legend value 13 differ by 2. At zero decimals each printed bound can move by at most 0.5, so a pair of values passes only if they differ by at most 1. A text value of 14, or a legend value of 14 or 16, would pass for the lower bound. The upper bounds, 75 and 79, would also have to agree within 1. The legend's 13–79 equals the interval given for day 3 in the text; if the legend reflects day 3 rather than day 4, the day-4 interval in the text would stand unchanged and the legend would need correcting; the paper does not say which is intended.

The 33-fold point estimate is the same in both places and is not changed by the mismatch. The printed percentages (53% and 1.6%) cannot be recomputed further, because the group sizes for the relative-risk comparison are not printed. No sensitivity threshold is asserted beyond the half-unit tolerance stated above.

## Falsification Checks & Alternative Explanations

The PLT model fit was first considered as a mismatch (0.92 in the text, 0.95 in two legends). The alternative is a subset: the legends describe patients with good outcomes or recovering patients, while the text describes all patients with sufficient data. The model is a recovery model, so a higher median fit in that subset is plausible. The paper does not print a fit for the same population twice, so this comparison is not a finding.

For the day-4 interval, the legend's comparator is "good position and direction (<50th percentile)", while the text describes patients outside the 80th percentiles. Both sides print the same 53% and 1.6%, so the comparison appears to be the same. The text refers to the cardiac surgery cohort overall, while the legend refers to the validation cohort. The next sentence of the text says all results are from out-of-sample testing, which points to the validation cohort. The paper gives no separate interval for either alternative. The upper bounds also differ (75 in the text, 79 in the legend); both bounds are tested in the one sealed check.

Items observed and not sealed, with reasons:

- The abstract gives 9x relative risk for death from sepsis. No sepsis relative risk is printed in the Results or the Figure 4c legend, so this abstract value has no printed counterpart to test. The other abstract values (32x, 9x for COVID-19, 5x for myocardial infarction) agree with the Results after rounding. Not sealed.
- The Figure 1 legend prints chi-square values of 150 and 177 (df = 1) with "p = 1e−16". The exact p-values for these statistics are about 1.7 × 10⁻³⁴ and 2.2 × 10⁻⁴⁰. The printed value is a reporting floor, and the group sizes behind the chi-square statistics are not printed, so the statistics cannot be recomputed. Not sealed.
- The Methods state that each cohort "was split evenly" into exploratory and validation halves. For the cardiac cohort the printed split is by date, with 3,168 and 1,525 patients. The phrase "evenly" is not defined, so no kernel check applies. Not sealed.
- The Methods give the validation period as "01-10-2018 to 31-21-2019". Month 21 does not exist; the same period is given as 31-12-2019 elsewhere in the paper. This is a non-numeric typo with no kernel check. Noted only.
- The specificities use denominators of 1,226 non-deaths. The paper does not state how many of the 1,525 validation patients had day-4 data, so the 1,226 denominator cannot be reconciled with N. No value is contradicted by a printed number. Not sealed.
- The automated precheck lead list flagged two relative-risk estimates (32 and 33) as lying outside their intervals. Both lie inside their printed intervals (13–79 and 15–75). No finding.
- The "22-fold" cluster risk difference (0.8–17.8%) is a comparison of cluster risks, not a ratio with a printed interval from the same analysis, and 17.8 / 0.8 = 22.25 agrees with it. No check applies beyond that arithmetic.
- The legends for Figure 2d and Figure 3 both print 0.85 and 0.95, for patients with good outcomes and for recovering patients. The Results text gives 0.84 and 0.92 for all patients with sufficient data, as discussed above.

## Limitations & Scope of Verdict

This audit covers the printed text, Table 1, and the figure legends in the canonical JATS XML. It does not cover the supplementary tables, supplementary figures, the supplementary software, the source data files or the sample dataset, none of which were retrieved. The deviation analysis, the model fits and the relative-risk intervals depend on code and on group sizes that are not printed in the main text, so those values were checked only for internal consistency at the printed precision. No result in this report depends on a figure image. One sealed mismatch is recorded as FINDING_CONFIRMED with tier 2 severity and does not affect the headline direction or significance of the result. Nothing in this report asserts its cause. The verdict applies only to the printed values that were recomputed above.

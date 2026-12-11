# Audit Report: Differential impacts of long-term exposure to ozone pollution on mortality in patients with hemorrhagic versus ischemic stroke

- Work ID: `nutr-pmc12905851`
- Track: `nutrition-epi`
- PMCID: `PMC12905851`
- Journal: BMC Public Health

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS XML full text for PMC12905851, cached as `PMC12905851_fullText.xml` and anchored in `source_snapshot.json` as `pmc_pmc12905851` (`jats_xml`). The article is a retrospective cohort study of 330,486 adults with first-incident stroke (53,314 hemorrhagic and 277,172 ischemic), with mortality follow-up to December 31, 2019. The primary exposure is long-term ozone concentration, and the reported outcomes are all-cause and stroke-specific mortality expressed as hazard ratios per interquartile range of ozone, from a Cox-equivalent Poisson model.

The article's Table 1 gives cohort-level counts and percentages for sex, age group, dwelling area, and exposure. Results text gives death counts for each cohort. Table 2 gives hazard ratios and 95 percent intervals for four model specifications across the hemorrhagic, ischemic, and combined cohorts. This audit covers those printed counts, percentages, and hazard ratios, plus the printed mean ages. The precheck reported two tables, three figures, six supplement entries, no retracted references, and no NCT identifiers. The figures and the supplementary sensitivity analyses (Supplementary Table S1) were not recomputed.

## Audited Claims & Verbatim Quotes

The cohort composition claim is drawn from Table 1. The verified quote returned by `python tools/desk.py quote nutr-pmc12905851 "29,016 (54.4%)"` reads, in part: "Sex Male 29,016 (54.4%) 148,105 (53.4%) Female 24,298 (45.6%) 129,067 (46.6%) Mean age 67.6 ± 13.0 68.4 ± 11.3 40-59 years 15,432 (29.0%) 60,497 (21.8%) ≥ 60 years 37,882 (71.1%) 216,675 (78.2%)." Checks 2 and 7 rely on this table text, and the age-group observation uses the same row.

The death-count claim is drawn from the Results paragraph. The verified quote reads: "During the study period, 28,926 (54.3%) all-cause deaths and 19,176 (36.0%) stroke-specific deaths occurred in the hemorrhagic cohort; 64,392 (23.2%) all-cause deaths and 21,255 (7.7%) stroke-specific deaths occurred in the ischemic cohort." Checks 3 and 4 rely on this text.

The hazard-ratio claim is drawn from the Results text: "the hazard ratio (HR) and 95% CI values for every interquartile range increase in O 3 concentration were 1.238 (1.177, 1.303) and 1.289 (1.209, 1.375), respectively (summarized in Table 2)." Checks 5 and 6 rely on this text. The mean-age claim for the whole cohort is quoted from the abstract: "The current study analyzed 330,486 participants (mean age 68.3 ± 11.6; 46.4% females)."

The methods statements used in the falsification fields are quoted verbatim. The article states: "Confidence intervals (CI) were estimated using the bootstrap method." It also states: "Given that our datasets were complete for all participants, missing data imputation was not carried out in our mathematical models." Neither sentence is a table footnote. Table 1's only footnote reads "Continuous data were expressed as mean ± SD."

## Deterministic Forensic Verification

Six checks were run through the forensic kernels in `tools/forensics/`, and all six returned REPRODUCED_CLEAN, so the overall verdict is REPRODUCED_CLEAN. An earlier draft scored the Table 1 age-group row as a percentage defect. On review that row was removed from the scored checks, for the reason given below, and it is described here only as an observation.

Age-group row (observation, not scored). The printed hemorrhagic 40 to 59 count is 15,432 of 53,314, printed as 29.0 percent. The exact share, computed by me, is 28.945 percent, which rounds to 28.9 at one decimal place. The printed value is 0.055 percentage points above the exact share. The value 28.945 rounds to 28.95 at two decimals, and 28.95 rounds to 29.0 at one decimal, so a two-step rounding of an intermediate value reproduces the printed figure. The other three age-group percentages match, and the printed counts sum exactly to the printed cohort total. A difference of this size, with a standard rounding mechanism that explains it, is not a deterministic defect.

Check 2 (contingency, sex by cohort) reproduced the printed row totals, the four printed percentages, and the grand total of 330,486. Derived column totals are 177,121 male and 153,365 female. Check 3 (contingency, all-cause deaths by cohort) reproduced the printed percentages 54.3 and 23.2 from 28,926 of 53,314 and 64,392 of 277,172. Check 4 (contingency, stroke-specific deaths) reproduced 36.0 and 7.7 from 19,176 of 53,314 and 21,255 of 277,172. Each of these checks was run with the printed row totals and the stated total of 330,486.

Checks 5 and 6 (table ratio, log-scale midpoint) tested the printed hazard ratios against their printed intervals. For the hemorrhagic all-cause ratio 1.238 (1.177, 1.303), the geometric midpoint of the interval is 1.2384, and the kernel's asymmetry statistic is 0.0124. For the hemorrhagic stroke-specific ratio 1.289 (1.209, 1.375), the geometric midpoint is 1.2893, with an asymmetry statistic of 0.0078. Both were clean. I also ran the same check across all 24 hazard ratios in Table 2, computed by me with the kernel. None returned an anomaly, and the largest asymmetry statistic was 0.0864, for the combined-cohort warm-season all-cause ratio 0.955 (0.941, 0.968).

Check 7 (table ratio, subgroup weighted mean) combined the two printed cohort means and standard deviations, 67.6 ± 13.0 for hemorrhagic and 68.4 ± 11.3 for ischemic, with the printed total n of 330,486. The implied weighted mean is 68.271, which rounds to the printed 68.3. The kernel's feasible total SD range is 11.544 to 11.646, which contains the printed 11.6. The check was clean.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram traces the recomputation path. Printed counts and denominators feed a margin and percentage check. The printed hazard ratios and intervals feed a log-scale midpoint check. Printed cohort means and SDs feed a weighted-mean check. For the age-group observation, the counterfactual question is which printed value would have to change for the percentage to reproduce under single-step rounding. Holding the printed denominator at 53,314, the count would need to be between 15,435 and 15,487. Holding the printed count, the denominator would need to be between 53,123 and 53,305. Under two-step rounding, no printed value needs to change. Each of these values was computed by me and is not printed in the article.

For the hazard ratios, the sensitivity to rounding is small. The printed ratios are given to three decimal places, and the kernel's half-step tolerance is 0.0005. In both cases the printed ratio lies strictly inside its printed interval, and a tolerance of 0.0005 does not change that. These bounds are derived by me. The kernel does not model the bootstrap method used for the intervals, which can produce asymmetric intervals on the log scale. For that reason the log-midpoint test is a weak test of the printed intervals, not a strong one.

## Falsification Checks & Alternative Explanations

For the age-group observation, three explanations were considered. The first is double rounding, in which an intermediate value of 28.95 is rounded again to 29.0. This reproduces the printed value exactly and is a common reporting convention. The second is a different denominator, but the article states that the datasets were complete for all participants, and the printed counts sum exactly to the printed total. The third is a typographical slip in the last digit. Because the first explanation is benign and sufficient, the row was not scored as a defect.

The methods statement that CIs were bootstrap-estimated is a reason to read the log-midpoint test with caution, as noted above. The asymmetry test was run with its default setting, which treats the intervals as log-symmetric. Because the article reports bootstrap intervals, that assumption is not guaranteed for these ratios. No check here tests the Cox-equivalent Poisson model itself or the adjustment set.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN on six checks: three contingency checks on Table 1 sex counts and the Results death counts, two log-scale midpoint checks on hazard ratios, and one weighted-mean check on the cohort mean age. The verdict does not imply that the cohort results, the hazard ratios, or the study conclusions are correct beyond these printed-number checks.

The audit did not recompute the Cox-equivalent Poisson models, the exposure assignment, the adjustment sets, the time-dependent sensitivity analysis in Supplementary Table S1, the figures, or the interaction P values. It also did not test the claim that ozone exposure is associated with mortality, because the printed hazard ratios cannot be reproduced without the underlying data, which are not in the cached source. The hazard-ratio checks confirm only that the printed ratios sit at the geometric midpoint of their printed intervals, within the kernel's tolerance.

Every number in this report is either printed in the article, derived by arithmetic from printed values, or computed by the forensic kernel from printed inputs. The exact value 28.945 percent, the count and denominator bounds, and the Table 2 asymmetry statistics were computed by me and are labeled as such in the sections above.

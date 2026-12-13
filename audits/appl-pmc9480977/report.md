# Audit Report: Exposure Contrasts of Pregnant Women during the Household Air Pollution Intervention Network Randomized Controlled Trial

- Work ID: `appl-pmc9480977`
- Track: `applied-econ` (track as assigned by the scaffold)
- DOI: `10.1289/ehp10295`
- PMCID: `PMC9480977`
- Journal: Environmental health perspectives (2022)

## Target Work & Canonical Source Anchors

The target is a randomized trial report on personal exposures of pregnant women in the Household Air Pollution Intervention Network (HAPIN) trial, which compares a liquefied petroleum gas (LPG) stove and fuel intervention with continued biomass use in Guatemala, India, Peru, and Rwanda. The canonical source is the PMC JATS XML record, `pmc_pmc9480977` (`jats_xml`), retrieved from `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=9480977&retmode=xml` with SHA-256 `5390fa1108608f7cc7f0ba97fd2df7a8ce9e64009d46cb91d457a89f68f8dd7f`, as listed in the source snapshot. The cached XML contains three tables: Table 1 (household and maternal characteristics at baseline), Table 2 (PM2.5, black carbon, and carbon monoxide exposures by site, arm, and visit), and Table 3 (percent decreases in exposure associated with the LPG intervention). The trial registration printed in the text is NCT02944682.

The enrollment counts are internally consistent across the two arms. The baseline enrollment counts printed in Table 2 sum to 1,605 control and 1,590 intervention participants, which total 3,195 (derived). The first and second follow-up enrollments sum to 1,580 and 1,569 for visit 1, and 1,551 and 1,552 for visit 2 (derived). These sums match the printed overall enrolled counts.

![Mechanism diagram](diagrams/mechanism.svg)

## Audited Claims & Verbatim Quotes

Four claims were audited. Each is an overall mean PM2.5 exposure in Table 2 at baseline or first follow-up, for the control or intervention arm. Each overall mean is printed as a total beside the four site means. The source locator for each check is the Table 2 xpath, and the quotation is taken from the row that prints the site means and standard deviations. The site values and overall value for each check sit in the same Table 2 row labeled Average ± SD (xpath `.//table-wrap[@id='t2']`), and the verbatim locator for each check is recorded in the proof.

The methods sentence that governs the exposure comparison reads "linear mixed-effect models to estimate the impact of the intervention on exposure levels". The same sentence sits alongside the statement that exposures were "estimated by directly comparing exposures between intervention and control arms". Both are in the methods section of the cached XML.

The text makes four percent-reduction claims from printed medians: PM2.5 lower by 66% at each follow-up, black carbon lower by 72% at the first follow-up and 70% at the second, and carbon monoxide 82% lower at both visits. These were recomputed from the printed Table 2 medians and are reported in the section below.

## Deterministic Forensic Verification

Four checks were run with the subgroup weighted-mean conservation test. Each check uses the four site means and their valid-measurement counts (the printed n) as subgroups, and the printed overall n and overall mean as the total. The printed n is defined in the Table 2 footnote as the number of valid, nonmissing measurements, so the missing-data flag was set. The check passes when the weighted mean of the site means, rounded to one decimal, agrees with the printed overall mean within the sum of rounding half-units.

- baseline control: site-weighted mean 110.9142 over n = 1,422 (derived), printed overall mean 110.9 at n = 1,422; difference +0.0142 (derived)
- baseline intervention: site-weighted mean 120.0594 over n = 1,401 (derived), printed overall mean 120.1 at n = 1,401; difference -0.0406 (derived)
- visit1 control: site-weighted mean 104.3918 over n = 1,251 (derived), printed overall mean 104.4 at n = 1,251; difference -0.0082 (derived)
- visit1 intervention: site-weighted mean 33.8167 over n = 1,285 (derived), printed overall mean 33.8 at n = 1,285; difference +0.0167 (derived)

The largest absolute difference between a weighted mean and its printed overall mean is 0.0406 (derived), inside the 0.05 one-decimal rounding bound for the printed total. Because the site means are themselves printed to one decimal, the combined bound is 0.10, and every difference reported above falls inside it. All four checks are therefore clean. These checks test only that the printed site and overall means are arithmetically consistent with their printed counts. They do not test the exposure measurements or the statistical models.

The percent reductions in the text were recomputed from the printed medians. For PM2.5, the reduction is 66.3 percent at the first follow-up (71.5 and 24.1) and 65.9 percent at the second (69.5 and 23.7), consistent with the printed 66 percent. For carbon monoxide, the reduction is 81.8 percent at both visits (1.1 and 0.2), consistent with the printed 82 percent. For black carbon, the reduction is 72.2 percent at the first follow-up (9.7 and 2.7), consistent with the printed 72 percent, and 70.8 percent at the second (9.6 and 2.8). The printed 70 percent for the second visit is at the low edge of what one-decimal rounding of the medians allows, since the rounding interval runs from 70.2 to 71.5 percent (derived). It was recorded as a discrepancy and not counted.

## Counterfactual Mechanism & Sensitivity Analysis

The mechanism diagram shows the check. Site means are weighted by their valid counts, the weighted mean is compared with the printed overall mean, and the percent reductions are recomputed from the printed medians. The diagram was built from printed values only, and no figure image was used.

For the sensitivity of the overall means, the weights are the printed valid counts. Adding or removing one valid measurement at a site moves the weighted mean by approximately the difference between that site mean and the overall mean, divided by the total count. The largest such movement across the four checks is 0.0319 (derived), which is inside the one-decimal bounds used above.

For the black carbon reduction at the second visit, the sensitivity is larger. Each median is printed to one decimal, so the reduction can move by roughly one point across the rounding interval. Under that interval the printed 70 percent is reachable only when the unrounded control median is near the bottom of its rounding range and the intervention median is near the top. The point computation gives 70.8 percent, which would round to 71 percent. The discrepancy is therefore a matter of rounding and was not treated as an error in the printed value.

## Falsification Checks & Alternative Explanations

The methods field carries a verbatim sentence from the analysis section for each counted check, as required for a clean verdict. The falsification considered first is that the site means are mutually inconsistent with the overall mean. The weighted means show that they are not, within the stated bounds. The second possibility is that the overall means were computed on different denominators than the printed n. The site counts sum exactly to the printed overall n for all four checks, which rules this out at the level of the printed numbers.

A third alternative is that the printed percent reductions were computed from means rather than medians. The text states medians. Reductions computed from the printed overall means would be 67.6 percent at the first follow-up and 65.1 percent at the second for PM2.5, and 68.2 percent for carbon monoxide at the first follow-up (derived). The PM2.5 values do not match the printed 66 percent at both visits, and the carbon monoxide value does not match the printed 82 percent, so the medians are the better match. The text does not state a method for the black carbon percent, so the second visit value was recorded only as a rounding-sensitive discrepancy.

The Table 3 confidence interval for the between-group carbon monoxide decrease is printed as "81 (78. 83)", with a period where a comma would be expected. This is a typographical matter and was not counted. The Table 3 values were not re-derived, because the model inputs are not printed.

## Limitations & Scope of Verdict

The verdict covers four arithmetic checks on the overall means in Table 2 and a set of recomputations of percent reductions from printed medians. Table 1 was not used for any counted check. The regression estimates in Table 3 were not recomputed because the model inputs, the covariates, and the random-effects specification are not printed in the cached text, and the supplemental material was not in the cache. The figure images were not read, so no value in this report comes from a figure.

The verdict is REPRODUCED_CLEAN for the printed overall means that were recomputed. It does not assess the exposure monitoring, the calibration of the monitors, the randomization, or the trial's health outcomes, and it does not assert that the regression models were correctly specified. The paper's statement that 69 percent of PM2.5 samples fell below the WHO interim target was not checked, because the sample-level values are not printed.

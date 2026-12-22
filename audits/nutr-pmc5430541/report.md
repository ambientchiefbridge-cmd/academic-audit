# Audit Report: Heritability and risks associated with early onset hypertension: multigenerational, prospective analysis in the Framingham Heart Study.

- Work ID: `nutr-pmc5430541`
- Track: `nutrition-epi`
- DOI: `10.1136/bmj.j1949`
- PMCID: `PMC5430541`
- Journal: BMJ (Clinical research ed.)

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS XML for PMC5430541, recorded in `source_snapshot.json` with SHA-256 `a887208c80dbebb5d55bfa493bd32b39c301deafe3e6a3c067b19c2297c9990f`. The paper uses two Framingham Heart Study cohorts. The offspring analysis includes 1635 participants whose parents were both in the original cohort, and 481 of them developed hypertension (29.4%). The mortality analysis uses 3614 decedents from the original cohort, of whom 1151 died of cardiovascular disease, 630 of coronary heart disease and 2463 of other causes.

Exclusion arithmetic reconciles to the printed sample sizes. For the offspring sample, 2470 minus 461, 159, 44, 130 and 41 gives 1635. For the original cohort, 5209 minus 100, 134, 23, 154 and 1184 gives 3614. These are derived by hand and were not counted as kernel checks. The mean follow-up of 26 years is consistent with the summed person-years of 42,824 divided by 1635, which is 26.2.

Every printed value used below comes from the JATS tables or the running text. No value was read from a figure image. Figures 1 and 2 and the supplementary material were not read as images; the Figure 2 odds ratios are taken from the running text.

## Audited Claims & Verbatim Quotes

The audited claims are the printed statistics in Table 1 (baseline characteristics), Table 2 (incidence and hazard ratios), Table 3 (characteristics of decedents) and the odds ratios in the mortality section. Verbatim locators were generated with `desk.py quote` for each check and are stored in `proof.json`. The main quotations are the table rows for `No (%) of women`, `No (%) current smoker`, `All cardiovascular disease (n=1151)` and the hazard ratio cells `1.43 (0.82 to 2.50)` through `3.45 (1.93 to 6.14)`. The text claims checked are the odds ratios 2.19, 1.47, 2.26, 1.36, 1.48 and 1.67 with their confidence intervals and P values.

## Deterministic Forensic Verification

Precheck found three tables and two figures. Twelve rows were run through the kernel as `table_ratio_and_subgroup` checks in `log_ratio_ci_midpoint` mode, and all twelve were sealed. Six are Table 2 hazard ratios and six are odds ratios given in the text. Each sealed row records its printed ratio, interval bounds, decimals and, where printed, the P value and its operator.

Three count computations were run by hand with SciPy and were not sealed as kernel checks. The kernel requires a source-cell binding for every count, and several counts needed for the split are derived rather than printed, so the bindings could not be supplied in the bundle. The three computations are the Table 1 sex split (chi-square p printed 0.88; derived uncorrected chi-square p 0.8804), the Table 1 smoking split (printed 0.02; derived p 0.0193), and the Table 3 onset-age categories against the cardiovascular and non-cardiovascular death columns. For the Table 3 row, the column totals 1151 and 2463 sum to 3614, and all ten printed percentages reproduce at one decimal. These hand-computed results are reported as derived values. The Table 1 percentages also reproduce: 52.3, 55.0, 53.8 and 56.0 for women, and 54.2, 40.6, 42.4 and 48.3 for current smokers.

The twelve sealed rows test whether each printed ratio is the midpoint of its confidence interval on the log scale and whether a printed P value agrees with the interval's decision. Six are the Table 2 hazard ratios. The unadjusted ratios 1.43, 1.93 and 3.56 and the adjusted ratios 1.50, 2.04 and 3.45 all pass. The other six are the odds ratios in the text: 2.19, 1.47, 2.26, 1.36, 1.48 and 1.67. All twelve pass the kernel's midpoint and decision tests. The inventory maps each of the twelve check IDs to its printed location.

Derived values reported here were computed by me and are not printed in the paper. The Poisson incidence rates are 5.90, 8.26, 10.96 and 18.94 per 1000 person-years, which reproduce the printed 5.9, 8.3, 11.0 and 18.9. The exact Poisson 95% intervals for the four rates are 3.50 to 9.32, 6.78 to 9.98, 9.52 to 12.56 and 16.01 to 22.25. The printed intervals (3.7 to 9.4; 6.8 to 10.0; 9.6 to 12.6; 16.1 to 22.3) reproduce instead under a log-normal Wald approximation, which is described below.

Not counted as checks, for the reasons given in the next section:
- Table 3, women among coronary deaths: 229 of 630 is 36.349%, which rounds to 36.3, not the printed 36.4. This misses the one-decimal rounding bound by 0.0008 points, below the 0.2-point threshold.
- Table 1 ANOVA P values, derived from printed means, SDs and group sizes. Point estimates give No of examinations p 0.62 (printed 0.47), BMI p 0.15 (printed 0.10), cholesterol p 0.092 (printed 0.049) and HDL F 8.4 with p below 0.001 (printed 0.50). Age (p 0.026, printed 0.03), SBP and DBP reproduce. Sampling the one-decimal rounding box for the means and SDs gives p ranges of 0.11 to 0.96 for No of examinations, 0.064 to 0.28 for BMI, 0.0001 to 0.80 for cholesterol and 0.0000 to 1.0000 for HDL. Each printed value lies inside its range, so no mismatch can be asserted.

Sibling variables of the Table 3 count split were also run. Women among cardiovascular deaths (47.0%) and non-cardiovascular deaths (58.0%) reproduce. Current smokers (60.6%, 63.0%, 59.2%) and diabetes (1.3%, 1.3%, 0.4%) also reproduce. The only sibling failure is the coronary women cell above.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The schematic shows the two comparisons the paper makes: the parental onset-age exposure against incident hypertension in offspring, and the age at onset of hypertension against cardiovascular death. It is drawn from the text and the printed tables and was not read from any figure image.

The counterfactual question for each printed ratio is which value would have to be printed for the interval to fail the midpoint test. Each interval was tested against its printed decimals. For all twelve ratios the rounding half-unit is 0.005. The largest gap between a printed ratio and the geometric midpoint of its interval is 0.0093 (HR 1.50, interval 0.85 to 2.68), where the kernel's flag threshold for that row is 0.045. The other eleven gaps lie between 0.0007 and 0.0076, against thresholds between 0.041 and 0.107. No printed ratio needs a different value to pass.

For the P values in the text, the ones at the edge are 1.47 (printed P 0.001) and 1.36 (printed P 0.07). The central Wald P values are 0.0016 and 0.062. When the ratio and both interval bounds are each moved within their rounding half-units, the attainable P values are 0.0012 to 0.0020 for 1.47 and 0.056 to 0.069 for 1.36. Both printed values (0.001 and 0.07) fall inside these ranges, since the printed value 0.001 needs a P below 0.0015 and the printed value 0.07 needs a P of at least 0.065. Neither changes the significance decision: 1.47 is significant under either value, and 1.36 is not significant under either value.

## Falsification Checks & Alternative Explanations

The main alternative is the confidence-interval method for incidence rates. The methods say rates were estimated with 95% intervals "using a Poisson distribution." An exact Poisson interval gives 3.50 to 9.32 for the first row, while the printed value is 3.7 to 9.4. The printed intervals reproduce for all four rows under a log-normal Wald approximation: the rate multiplied and divided by exp(1.96/sqrt(events)). This is a plausible reading that the paper does not rule out, so the rates are recorded as reproduced under that stated assumption. No kernel check type exists for Poisson rate intervals, so they are not counted.

A second alternative concerns the label. Table 2 is headed "Hazard ratio (95% CI)", while the methods describe a discrete-time logistic model, which estimates odds ratios. The interval arithmetic is identical for both, so the twelve log-scale checks are unaffected. The label mismatch is noted and not counted.

The hand-computed contingency tests use uncorrected chi-square tests. For the 2x4 and 5x2 tables this is the only computable variant in the kernel, and it is the variant the methods name. No Yates or Fisher variant was tested for those tables.

The Table 1 row labelled "Age" repeats the value 31.6 (8.3) in two adjacent columns. The rest of the row differs and the other rows do not repeat, so this is not a duplicated row and is not counted.

## Limitations & Scope of Verdict

This verdict covers only the printed statistics that the kernel could bind and recompute: twelve log-scale ratio intervals. The Table 1 chi-square tests and the Table 3 count split were recomputed by hand and are described as derived values. It does not evaluate the logistic or Cox models, the covariate adjustment, the sensitivity analyses or the supplementary tables, which were not available as machine-readable data here. The supplement was listed by precheck but not read.

The ANOVA P values could not be settled from one-decimal summary statistics, so they are reported as consistent with rounding bounds and not as reproduced. The Poisson intervals are reported under a stated alternative method. The single percentage miss in Table 3 is below the reporting threshold and is recorded only here.

The verdict REPRODUCED_CLEAN is supported by twelve sealed substantive checks, each of which passes its kernel test. The hand-computed count results support the description but are not counted. The verdict says nothing about whether the model specification is appropriate or whether the cohort design supports causal reading.

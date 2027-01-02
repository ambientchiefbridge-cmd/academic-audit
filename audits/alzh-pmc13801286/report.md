# Audit Report: The Developing Injured Brain Is Not Quiet: Rapid Region Specific Axonal Injury and Microglia Activation Within the First Day Following a Diffuse Traumatic Brain Injury in a Pediatric Rat Model.

- Work ID: `alzh-pmc13801286`
- Track: `alzheimers-neuro`
- DOI: `10.3390/cells15222117`
- PMCID: `PMC13801286`
- Journal: Cells

## Target Work & Canonical Source Anchors

The audited article reports experiments on 16 to 18 day-old Sprague-Dawley rats given a pediatric traumatic brain injury (the paper's cFPI model), with sham controls. The paper states that 35 male and female animals were used, with n = 4 to 6 per group, and it measures post-injury apnea, axonal injury (APP-positive burden) and microglia (Iba1-positive cell number and fluorescence intensity). Its only printed table (Table 1) gives pre- and post-injury physiology as mean (SD). Its statistics appear inline in the results text and in the statistical analysis section.

The canonical source is the PubMed Central JATS XML record for PMC13801286, identified in the bundle's source snapshot by its source id and SHA-256 digest. Table 1 carries the published identifier of that record. Figure images (thirteen panels) and Supplemental File S1 were not retrieved, so nothing in this report depends on them.

## Audited Claims & Verbatim Quotes

The audited claims are the inline test statistics that can be recomputed from their own statistic, degrees of freedom and printed p-value. Thirteen were sealed. The apnea comparison reads, verbatim, "sham = 0, TBI = 3.1 ± 3.6 min; t (19) = 4.26, p = 0.001; Cohen’s d = −0.94". The axonal injury comparison at 3 h reads "significant increase in axonal injury burden at 3 h following cFPI compared to sham ( χ 2 (6) = 16.39, p = 0.012; sham vs. 3 h p = 0.011". The comparison in the SCWM from 3 h to 12 h reads "the burden of APP+ axonal injury was increased significantly from 3 h to 12 h post-cFPI ( χ 2 (6) = 19.17, p = 0.004".

The heart-rate comparison before injury reads "F 6,28 = 3.22, p = 0.018; sham vs. 12 h p = 0.01". The methods sentence for it reads "One-way ANOVAs followed by pairwise comparisons with Bonferroni post hoc correction was done for all physiological assessments." The methods sentence for the apnea test reads "Two-tailed T-tests with unequal variance were done for sham vs. TBI assessments of apnea duration." The methods sentence for the three axonal injury chi-square results reads "A Kruskal-Wallis followed by pairwise comparisons with Bonferroni post hoc corrections were conducted to assess differences in APP burden across injury, time, and region." Both are quoted verbatim in the bundle as the methods quote of their checks.

## Deterministic Forensic Verification

Thirteen nhst checks were sealed. Eleven reproduce and two fail. The apnea t-test, t(19) = 4.26 with a printed p of 0.001, recomputes to a two-tailed p of 0.00042. At three decimals that rounds to 0.000, so the printed 0.001 is one step beyond the rounding tolerance (gap 0.00058 against a 0.0005 half unit). The verdict is MINOR_NHST_DRIFT, which is a finding at minor severity. The significance decision does not change: both values are below 0.05.

The pre-injury heart-rate ANOVA, F(6, 28) = 3.22 with a printed p of 0.018, recomputes to 0.0156, which rounds to 0.016. Rounding of F moves p only between 0.0155 and 0.0157. This is also MINOR_NHST_DRIFT, and both values are below 0.05.

The three Kruskal–Wallis chi-square results reproduce. Chi-square 16.39 on 6 degrees of freedom gives p = 0.01181, which rounds to the printed 0.012. Chi-square 19.17 on 6 degrees of freedom gives p = 0.00389, which rounds to the printed 0.004. Chi-square 15.49 on 6 degrees of freedom gives p = 0.01677, which rounds to the printed 0.017.

The seven microglia-number tests also reproduce: F(6, 84) = 4.62, F(2, 84) = 16.433, F(12, 84) = 0.87, F(2, 15) = 0.24, t(7.6) = 1.21, t(9) = 4.27 and t(7) = 1.38. The interaction gives p = 0.580 against a printed 0.57, but an F of 0.875, which also prints as 0.87 or 0.88, gives 0.575, so the gap is inside the rounding of F. The group effect on Iba1 intensity, F(6, 30.01) = 1.24 with p = 0.316, reproduces within the rounding of F (0.312 to 0.317). The methods do not name the test for microglia number; these checks test only whether each printed p follows from its own statistic.

Not sealed: the two Iba1 F tests with about 76,000 denominator degrees of freedom, because the binding cannot read a number with a thousands separator (both are far below the printed 0.001), and the chi-square tests on microglial clusters, whose model the methods sentence does not name. The cluster tests were recomputed by hand and agree with their printed p values.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The apnea p-value is sensitive only to the precision of the printed statistic. Under the printed rounding of t (4.255 to 4.265), the two-tailed p stays between 0.00042 and 0.00043, so no rounding of the statistic produces the printed 0.001. A t between about 3.9 and 4.1 at 19 degrees of freedom would give a p that rounds to the printed 0.001; the printed t of 4.26 does not. The recomputed value would be reported as p < 0.001, and the conclusion would be the same.

For the heart-rate test, an F of about 3.12 would give the printed 0.018; the printed F of 3.22 does not. The chi-square results are robust. Their recomputed p-values (0.01181, 0.00389 and 0.01677) lie well inside the rounding intervals of the printed values, so they reproduce without depending on the rounding convention.

## Falsification Checks & Alternative Explanations

The first alternative explanation for the apnea drift is a reporting convention in which p-values are rounded up, so that 0.00042 is printed as 0.001. Under that convention the claim is still true, and the printed value overstates the p-value rather than contradicting the test. This is why the finding is classed as minor. The second alternative is that the printed test statistic is wrong rather than the p-value. The degrees of freedom of 19 are consistent with a Welch test in which the sham group has zero variance and the TBI group has 20 animals, since the Welch degrees of freedom then reduce to n minus one. With that reading, the printed mean (3.1) and SD (3.6) give a t near 3.85, which cannot reach 4.26 even allowing for rounding of the printed means and SDs (a range of about 3.74 to 3.97). This observation rests on an inferred group size and on the sham SD being zero, and it is not sealed. It would be settled by the per-animal apnea durations, which were not retrieved.

For the heart-rate test, seven separate groups and 35 animals give exactly 6 and 28 degrees of freedom, so the printed degrees of freedom match the named one-way ANOVA. The groups are different animals, so no repeated-measures correction applies. Rounding up would not turn 0.0156 into 0.018. A misprint in either F or p remains possible.

The third alternative is that the chi-square tests were computed on a different set of animals. The article gives group sizes only as a range (n = 4 to 6 per group), so the animals analysed for the axonal injury statistics cannot be confirmed from the article. The reproduced p-values do not depend on it.

## Limitations & Scope of Verdict

The verdict covers thirteen inline statistics. It does not cover Table 1, whose group sizes are printed only as a range, so no exact count is available to recompute means, SDs or apnea percentages. Nor does it cover the Iba1 tests whose denominator degrees of freedom are about 76,000 with 35 animals. Those denominators look far larger than the number of animals, which suggests individual cells were counted as the unit of analysis, but that cannot be confirmed from the article. The figures and Supplemental File S1 were not retrieved.

The verdict describes arithmetic consistency of the printed statistics only. It makes no claim about the validity of the injury model, the biology of the findings, or the choice of analyses. Both findings are minor numerical drifts that do not change a decision, and the printed statistics behind them are not verified.

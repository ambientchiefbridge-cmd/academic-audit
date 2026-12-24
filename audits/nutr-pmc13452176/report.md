# Audit Report: Long-term adherence to glucose-lowering therapy and cardiovascular risk in type 2 diabetes: a nationwide cohort study.

- Work ID: `nutr-pmc13452176`
- Track: `nutrition-epi`
- DOI: `10.1016/j.lanepe.2026.101795`
- PMCID: `PMC13452176`
- Journal: The Lancet regional health. Europe

Correction (2026-12-23): this audit was first published as reproducing cleanly; it now records five confirmed discrepancies. The first version found four Table 1 percentages that do not match their own counts but set them aside as typing slips or as too small to matter. They are now sealed, together with the abstract's share of men, which repeats one of them, and a crude rate that is rounded incorrectly in the text. The earlier statement that the intermediate-group follow-up time fits its rate within a tolerance is also withdrawn; it is described below as unresolved. The eleven checks sealed earlier are unchanged.

## Target Work & Canonical Source Anchors

- `pmc_pmc13452176` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13452176&retmode=xml` (SHA-256: `f329618975d29a89002ec8b498b48f3179edb91322bf37bb6b33ef68d68de214`)

The target is a nationwide cohort of 79,510 adults with newly diagnosed type 2 diabetes. Participants were grouped by glucose-lowering medication adherence into high (32,912), intermediate (25,822) and low (20,776) categories. Outcomes were a composite cardiovascular disease (CVD) endpoint and its components (ischemic heart disease, stroke, heart failure), analysed with Cox proportional hazards models. The publication timeline in the editorial metadata is received 2025-12-18, accepted 2026-07-14 and published 2026-07-31. Precheck found three tables, one figure and one supplement file. The precheck screens (spin, retraction, registry, figure clone, correlation matrix, RNG and ratio-interval screens) returned no flags, and no retraction or public scrutiny was recorded.

## Audited Claims & Verbatim Quotes

The Table 1 header row reads: "All (n = 79,510) High adherence (n = 32,912) Intermediate adherence (n = 25,822) Low adherence (n = 20,776)". The Table 2(a) model rows read: "Model 1 1.39 (1.33-1.44) 1.11 (1.07-1.15) (ref)" and "Model 3 1.27 (1.21-1.33) 1.07 (1.03-1.12) (ref)". The composite CVD event counts are printed as "N/event 4757 4963 5556" and the incidence rates as "Incidence rate per 1000 person-years 30.16 23.31 19.66". The Table 1 age row reads "60-69 years, (%) 24,579 (31.91)", the sex row reads "Sex, Men, No. (%) 44,489 (56.95)", and the abstract says "57% men". The Results text gives crude rates of "30.1 in the low-adherence group, 23.3 in the intermediate-adherence group, and 19.7 in the high-adherence group". Every value above is a printed value; none was read from a figure. The figure (gr1.jpg) was not used for any number.

## Deterministic Forensic Verification

Sixteen checks are sealed: eleven reproduce and five are confirmed discrepancies.

Table 1 was tested in two ways. First, every categorical variable's counts were summed and compared with the column totals. The sums reconcile exactly to 79,510, 32,912, 25,822 and 20,776. Second, every printed percentage was recomputed from its count and column total at two decimals. Four cells do not reproduce:

| Check | Cell | Count / column n | Printed | Recomputed |
| --- | --- | --- | --- | --- |
| chk-12 | Age 60-69, All column | 24,579 / 79,510 | 31.91 | 30.91 |
| chk-13 | Age 18-49, intermediate adherence | 4,902 / 25,822 | 18.02 | 18.98 |
| chk-14 | Men, All column | 44,489 / 79,510 | 56.95 | 55.95 |
| chk-15 | Temporarily unemployed, All column | 2,507 / 79,510 | 3.14 | 3.15 |

The remaining cells in the same rows reproduce. The printed All-column age percentages sum to 101.00 and the intermediate-column age percentages sum to 99.04. The abstract's "57% men" follows from the printed 56.95; the counts give 56 percent. This is part of chk-14.

Check chk-16 compares the crude composite rate for the low-adherence group in the text (30.1) with Table 2(a) (30.16). The table value rounds to 30.2. The other two rates in the same sentence are rounded correctly.

Five count reconciliations are sealed for the All column (chk-1 to chk-5): education, including the printed Missing row of 3,552, comorbidities, income quartiles, cohabitation and number of medication types.

Hazard ratios in Tables 2 and 3 were tested against the midpoint of their confidence intervals on the log scale. Thirty rows were run and all reproduce within printed rounding. The six rows of Table 2(a) are sealed as chk-6 to chk-11. The other twenty-four are recorded in the examination inventory.

The composite event counts equal the sum of the three outcome counts in each group (for low adherence, 2,306 + 1,516 + 935 = 4,757).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the test path from printed counts and intervals to the sealed checks. Three of the four percentage cells would reproduce if one digit changed: 30.91 for 31.91, 55.95 for 56.95 and 3.15 for 3.14. The fourth, 18.02, differs from 18.98 in two digits. The size of each gap is 1.00, 0.96, 1.00 and 0.01 percentage points. Rounding at two decimals can account for at most 0.005.

For the Table 2(a) Model 1 hazard ratio for low adherence, the printed interval 1.33 to 1.44 has a log-scale midpoint of 1.3839. Allowing half a unit of rounding on each bound gives a range of 1.3789 to 1.3889. The printed estimate 1.39 covers 1.385 to 1.395, so the two overlap.

None of the five discrepancies enters a hazard ratio. The regression models use individual records, not the printed percentages, and the counts beside the misprinted percentages are internally consistent.

Printed values here are the counts, percentages, hazard ratios, intervals and rates. Derived values are the sums, recomputed percentages, midpoints and implied follow-up times.

## Falsification Checks & Alternative Explanations

A different denominator was tested for each percentage. The printed 31.91 would need a denominator of about 77,025 for the count 24,579, 18.02 would need about 27,203 for 4,902, and 56.95 would need about 78,120 for 44,489. None of these is a printed total or a sum of printed categories. A 57 percent share of men in the abstract would need at least 44,924 men, against the printed 44,489.

Missing data and imputation were considered. The methods state that "missingness was limited, with only one covariate (education) exhibiting incomplete data", so age, sex and working status are complete. The inverse probability weights described in the paper belong to a sensitivity analysis, and the Table 1 footnote mentions no weighting.

One further point is unresolved and is not sealed. In Table 2(a) the intermediate group has 4,963 events at 23.31 per 1000 person-years. With 25,822 people, that implies a mean follow-up of about 8.25 years (8.244 to 8.247 allowing for rounding of the rate), which would print as 8.2. The table prints 8.3. The low and high groups agree with their printed 7.6 and 8.6. Person-time is not printed and the paper does not describe how mean follow-up was calculated, so a different definition cannot be ruled out.

The hazard ratio check tests only whether an estimate and its interval agree. It does not test the adjustment sets, which cannot be recomputed from printed data.

## Limitations & Scope of Verdict

The verdict covers sixteen sealed checks on printed numbers: five count reconciliations, six hazard ratio intervals, four percentage rows and one rate repeated in the text. The confirmed discrepancies concern descriptive figures. They do not change the reported association between low adherence and cardiovascular disease.

The adjusted hazard ratios cannot be recomputed from printed data, so only their internal consistency was tested. The supplement (mmc1.docx, including Table S2) was not opened, and the figure was not used. The audit cannot tell whether a misprint arose in the manuscript, in production or in the source output. It says nothing about the study design or about whether the association is causal.

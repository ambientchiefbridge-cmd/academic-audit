# Audit Report: Electronic health record-based clinical decision support alert for severe sepsis: a randomised evaluation.

- Work ID: `clin-pmc6860967`
- Track: `clinical-trials`
- DOI: `10.1136/bmjqs-2018-008765`
- PMCID: `PMC6860967`
- Journal: BMJ quality & safety

## Target Work & Canonical Source Anchors

- `pmc_pmc6860967` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6860967&retmode=xml` (SHA-256: `61b38a58cbd2487a64148f30da4c1cbf8e71cfc0c3dd4b1831a71ed93f68c773`)
- `ctgov_nct02376842` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT02376842` (SHA-256: `d3404bbca13fd10cae4eeacfbf2f31bf8d0f1641c96d933c9a49a5e0eb5f2544`)

The target is a single-blind, patient-level randomised evaluation of an electronic health record alert for severe sepsis on medical and surgical wards, with intensive care units excluded. The Results report 528 encounters in the control arm and 595 in the active-alert arm, 1123 in total. The primary endpoint is the percentage of patients with a new antibiotic order within 3 hours of the alert. Several secondary endpoints are described as post hoc. Table 1 gives baseline characteristics by arm, and Table 2 gives the answers of 42 clinicians who completed a survey. The cached registry record lists an actual enrollment of 1149 and a completion date of 2015-03.

## Audited Claims & Verbatim Quotes

The primary result is stated in the Abstract as "35% vs 37%, p=0.53", and in the Results as "(35.0% vs 36.7%, p=0.53)". The two statements agree: 37 and 36.7 differ by 0.3 points, inside the combined half-unit tolerance of 0.55. Group counts are not printed. Counts back-solved from the printed percentages (208 of 595 and 194 of 528) give an uncorrected Pearson chi-square p of 0.5336, which rounds to the printed 0.53. These counts are derived, so this result is recorded as inconclusive rather than as a sealed check.

The survey text was recomputed against the printed figures. "Of the 63 clinician contacts, 42 completed the survey (67%)" gives 66.7%. "Twenty-six of the 42 surveys" gives 61.9%, printed as 62%. "Only two out of the 26 physicians (8%)" gives 7.7%. "63 alerts (64%)" in the Methods gives 64.3%. These agree with the printed values after rounding.

The Methods say that 63 of 98 alerts in a random four-week sample were true positives, printed as 64%. The Discussion gives the alert's positive predictive value as 61%, and later as approximately 60%. These statements are not shown to describe the same sample, so they are listed below without a sealed check.

## Deterministic Forensic Verification

Table 1 and Table 2 printed 83 percentage cells, each recomputed against the group size printed in the Results text (528 and 595 for Table 1; 42 and 26 for Table 2). Of these, 71 reproduce at the printed decimals. Twelve do not reproduce on the printed base. Eight of the twelve are sealed as discrepancies: the temperature, heart failure, sepsis and white cell count rows in Table 1, and the female share in Table 2. The other four are the fluid-reason percentages in Table 2, which reproduce on 24 rather than the printed 26 (see the falsification section).

Seven block sums were computed: the race, clinical service and ethnicity blocks of Table 1 in each arm, and the clinical service block of Table 2. Two are sealed. The intervention ethnicity block sums to 594 against 595 (sealed as a discrepancy), and the control ethnicity block reconciles to 528 (sealed as a pass). The race and clinical-service shortfalls in Table 1 are unsealed, because the paper prints no unknown row, total or completeness statement for those blocks. The Table 2 clinical-service counts sum to 43 against 42 respondents. That excess is unsealed, because the paper does not state that each clinician belongs to one service only.

In total, 11 checks are sealed: six discrepancy checks and five passing checks, as listed in the checks array. Rows near a rounding threshold were checked by hand. The fluid-reason value 3 of 24 is exactly 12.5%, which rounds to 13 half-up. The mortality and broad-spectrum antibiotic percentages in the text are covered in the falsification section.

The sealed discrepancies are these. In the control arm, 115 of 528 (temperature above 38.3 C) is 21.78%, printed as 21.7. In the intervention arm, 135 of 595 is 22.69%, printed as 22.6. In the control arm, 109 of 528 (heart failure) is 20.64%, printed as 20.5. In the intervention arm, 115 of 595 is 19.33%, printed as 19.2. In the control arm, 146 of 528 (sepsis) is 27.65%, printed as 27.5. In the intervention arm, 150 of 595 is 25.21%, printed as 25.1. In the intervention arm, 157 of 595 (white cell count above 12) is 26.39%, printed as 25.5. In Table 2, 15 of 42 female respondents is 35.71%, printed as 33.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Each sealed percentage is a printed count divided by a printed group size, rounded to the printed decimals. The rounding tolerance is half a unit in the last printed place, so 0.05 points for one decimal and 0.5 points for none. Measured from the exact value to the nearest edge of the interval that the printed value allows, the gaps are: control temperature 0.030, intervention temperature 0.039, control heart failure 0.094, intervention heart failure 0.078, control sepsis 0.102, intervention sepsis 0.060, intervention white cell count 0.837, and the survey female share 2.214 points. Every exact value lies above its printed value, so a smaller base would raise the exact value further away from the printed one. Missing data can only shrink a denominator, so it cannot explain these rows.

What would reproduce each printed value is stated in the checks. The control temperature, heart failure and sepsis percentages reproduce only on denominators of 529 to 533, and the intervention temperature, heart failure and sepsis percentages only on 597 to 600. A single pair of unprinted bases, 531 and 598, reproduces all six of these values, but it does not reproduce the white cell count row, and both bases exceed the randomised group sizes of 528 and 595. No whole count out of 528 or 595 gives the printed temperature value. For the intervention white cell count, the printed 25.5% implies a count of 152 out of 595 (152/595 = 25.55%, rounding to 25.5), a difference of 5 from the printed 157. The survey female share implies 14 of 42 (33.3%), one fewer than printed.

The intervention ethnicity block prints its own Unknown row, reading 3 (1), so the unknown answers are already counted in the block. The printed rows still sum to 594 (98 + 493 + 3) against the 595 randomised to the active alert, and the paper states no exclusion or missing-data rule for the block. The block therefore implies a one-unit shortfall. Changing the printed Unknown count from 3 to 4 would close it, and the percentages cannot tell these two counts apart. Every value in the sealed checks is a printed count, a printed percentage or a printed denominator. The exact percentages and the back-solved primary counts are derived. No value was read from a figure image, and Figure 2 was not used.

## Falsification Checks & Alternative Explanations

Each failing percentage was rerun on every plausible alternative base the paper supports: the printed group sizes (528 and 595), the block sums (504 and 564 for clinical service, 519 and 573 for race, 594 for the intervention ethnicity block), the randomised total (1123), and the survey bases (42, 43, 45, 46, 24 and 26). The temperature, heart failure and sepsis values reproduce only on bases above the printed size. The intervention white cell count reproduces only on 615 and 616. The survey female share reproduces only on 45 and 46, and the paper states 42 respondents. No tested alternative base explains any sealed row.

The Table 2 fluid-reason block was not sealed. Its four percentages (63, 54, 17 and 13) reproduce on 24 but not on the printed 26. The Results text states that two of the 26 physicians gave the recommended 30 mL/kg, which leaves 24 who did not, and the reasons question reads as asked of that group. The header still prints 26, and 3 of 24 (12.5%) is printed as 13 under half-up rounding. This is recorded as explained by the text, with the header n left as printed.

The secondary p-values are printed after Bonferroni correction, as the Methods state. The uncorrected Pearson p-values, computed from back-solved counts, are 0.123 for IV fluids (printed 0.86), 0.094 for lactate (printed 0.75), 0.997 for the 30 mL/kg comparison (printed 1.0) and 0.471 for ICU transfer (printed 1.0). The implied multipliers are about 7.0 for IV fluids and 8.0 for lactate. These are not one number of tests, and the number of secondary tests is not stated, so these p-values were not tested against a single adjustment.

The Results text gives the intervention arm first. Read that way, the 30-day mortality values reproduce as 37 of 595 (6.2%) and 36 of 528 (6.8%). For patients already on broad-spectrum antibiotics, 66.3% reproduces as 350 of 528, but 66.0% matches no whole count out of 595: 392 gives 65.9% and 393 gives 66.05%, which rounds to 66.1%. A GRIM run on 0.660 with n = 595 fails by 0.000004 beyond the half-unit. It is listed here unsealed, because the article prints no constant 100 to which the proportion can be bound.

The registry record was compared with the paper's text, and the differences are recorded without sealed checks. The registry lists an actual enrollment of 1149, while the paper reports 1123 randomised, and the paper does not define its enrollment term. The Abstract gives enrollment as November 2014 to March 2015. The Methods give December 2014 to July 2016, and the registry completion date is 2015-03. The registered primary outcome matches the paper's primary endpoint wording.

## Limitations & Scope of Verdict

The verdict covers the printed Tables 1 and 2, the Results, Abstract and Discussion text, and the cached registry record. The online supplementary files (file 1 for the severity criteria, file 2 for the antibiotic definition and file 3 for compliance) were not retrieved, so the definitions they hold were not checked. The figures were not read, including Figure 2. The two Table 1 shortfalls (race and clinical service) are listed without sealed checks, because the paper does not state whether those blocks are complete. The registry comparison uses the cached record only, with no live check. No individual-level records were available, so the counts behind the primary endpoint were not verified directly.

The discrepancies in the sealed checks are descriptive and arithmetic. None of them uses the primary endpoint or its p-value, and the primary endpoint recomputes from the printed percentages. Each sealed check reports what the printed values show and what denominator or count would reproduce them, without inferring the cause.

# Audit Report: First Evaluation of an Index of Low Vagally-Mediated Heart Rate Variability as a Marker of Health Risks in Human Adults: Proof of Concept.

- Work ID: `nutr-pmc6912519`
- Track: `nutrition-epi`
- DOI: `10.3390/jcm8111940`
- PMCID: `PMC6912519`
- Journal: Journal of clinical medicine

## Target Work & Canonical Source Anchors

- `pmc_pmc6912519` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6912519&retmode=xml` (SHA-256: `1cf2cefc03dae498751599bf6dac6d8244f9746e804ecf5f40c9840a5d8264b7`)

The target is a cross-sectional analysis by Jarczok and colleagues of a voluntary health risk assessment in the Mannheim Industrial Cohort Study, published in 2019. The paper reports 19,985 eligible employees from 30 study sites. Its analysed sample is 9,550 participants from 19 sites with complete data on the variables of interest, and 8,425 of them have nighttime heart rate variability. Daytime and nighttime RMSSD are entered as binary cut points from 15 to 39 ms, and logistic models estimate odds ratios for clinical-range biomarkers. The audit uses the cached JATS full text and its two tables. The supplementary figures (S1 to S57) were not retrieved, and the forest-plot headings in the text were read only as printed in the body.

## Audited Claims & Verbatim Quotes

The audit compared the text's numeric claims with the two printed tables. Three text values disagree with the tables and are sealed as findings.

1. Fasting-glucose inclusion share. Results state: "the fasting glucose models included a total of 93.42% from 9550 participants, since 6.48% were in the preclinical range of FPG". Table 2's FPG row prints normal 92.50%, preclinical 6.48% and clinical 1.02%.
2. Daytime odds-ratio range. The abstract gives "odds ratios (OR) 1.5–3.5 across risk factors". The results give "(OR range from 1.35 to 3.45)".
3. Female share. Limitations state "there were nearly 2000 females (18%) in the study". Results state "18.9% were female".

Text values that agree with the tables were also checked and are listed under the verification section.

## Deterministic Forensic Verification

Precheck flagged no retractions, no nhst candidates and no leads from the count, percentage or estimate-versus-interval scans. Checks were therefore built from the text-against-table comparisons and from arithmetic on the printed Table 2 values.

Rows run and results. Twenty-five printed percentages in Table 2 were tested for arithmetic feasibility at n = 9,550 (the printed FPG, HbA1c, CRP, WBC, LDL, HDL, TC, triglyceride, systolic pressure and male-share cells). All 25 are attainable as k/9,550 at their printed decimals (GRIM-type test, derived by integer search), so none fails. Integer partitions reproduce each row that sums to 100 exactly, except the WBC, HDL and systolic pressure rows, whose printed cells sum to 100.01. Those sums lie inside the combined half-unit tolerance of ±0.015 and are not findings.

Eleven text-against-table comparisons were run. Eight pass: the night odds-ratio range 1.2–2.0 against 1.16–2.00; the HbA1c inclusion share 75.90% (74.36 + 1.54); the analysed share 48% of 19,985 (47.79%); the night share 42% (42.16%); the mean age 41.7 and SD 11.0; the daytime RMSSD mean and SD (27.8 and 12.2, against 27.8 and 12 in Table 2); the nighttime RMSSD mean and SD (38.9 and 19.3, against 38.9 and 19); and the male count 7,745 (81%). Three fail and are sealed: the fasting-glucose inclusion share (93.42% against 93.52%), the lower odds-ratio bound (1.5 against 1.35), and the female share (18% against 18.9%).

Sealed checks: three claim_consistency checks in matched mode, each with a separate text locator and table or text locator, a printed value on each side, and input bindings that point to the printed tokens. The fasting-glucose right-hand value is derived as the sum of two printed Table 2 cells (92.50 and 1.02), so the binding uses the sum operation.

Arithmetic checks that could not be sealed are listed in the falsification section, with the reason for each.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the three comparisons and how each printed value is tested against its counterpart.

Fasting-glucose share. The printed Table 2 cells (92.50% and 1.02%) sum to 93.52%, and 100 minus the printed preclinical 6.48% is also 93.52% (both derived). At n = 9,550 the only integer that prints as 93.42% is 8,922, and the only integer that prints as 93.52% is 8,931 (derived by integer search). The Table 2 normal and clinical counts derived at that n (8,834 and 97) sum to 8,931. The text value would leave nine of the 9,550 participants unassigned (9,550 minus 8,922 minus 619, derived), whereas the Table 2 value leaves none. The rounding intervals are 93.415 to 93.425 and 93.515 to 93.525, so they do not overlap.

Daytime odds-ratio lower bound. The printed 1.35 rounds to 1.4 at one decimal under both half-up and half-even rules. The abstract's 1.5 therefore differs by 0.15 (derived), against a tolerance of 0.055 (half a unit at one decimal plus half a unit at two decimals). Had the abstract printed 1.4, the two sections would agree at one decimal. The upper bounds (3.5 and 3.45) agree within rounding, so the range's direction and magnitude are unchanged.

Female share. Table 2 prints 7,745 males of 9,550 (81%), which leaves 1,805 females, or 18.90% (derived). The Limitations value of 18% would require between 1,672 and 1,766 females, which excludes the 1,805 implied by Table 2. The gap of 0.90 points exceeds the combined tolerance of 0.55 points.

## Falsification Checks & Alternative Explanations

For each sealed mismatch, the alternative explanations were tested where the paper permits it.

For the fasting-glucose share, a different denominator cannot reconcile the gap because the same three-way partition gives 93.52% under any denominator. A group of about ten participants with no FPG value, excluded from both the included and preclinical shares, is ruled out by the Table 2 FPG row, whose printed cells sum to 100.00%.

For the odds-ratio lower bound, a different set of risk factors or a different cut point would change the range. Both sentences name the same cut point and the same factors, and no other lower bound is printed. The abstract describes only age and sex adjustment, while Methods 2.4 adds heart period to the same models; both sides are entered with the same adjustment because the odds ratios come from the same models.

For the female share, a different base such as the 19,985 eligible participants would give a different figure, but the paper prints no female count for that base. The phrase "nearly 2000 females" does not identify a different base.

Arithmetic and reporting items that no kernel check could seal are listed here with their printed values.

- Exclusion flow (Section 2.2). Only the 12.84% denominator (of 19,985) is stated. The percentages 0.83%, 42.56% and 2.99% have no stated base, and no reading that subtracts them from 19,985 gives 9,550 (derived). Not sealed: the denominator is not stated.
- Blood pressure regression (Results). The text reports 2,907 participants and 1,954 cases. Table 2 prints blood-pressure distributions for the 9,550 daytime sample (10.71% normal and 14.06% clinical, 2,365 participants derived), but not for the nighttime sample used in the figure. Not sealed: the nighttime distribution is not printed, and 2,907 is 34.5% of 8,425 (derived).
- Model count (Section 2.4). The text gives 24 models per risk factor (12 daytime, 12 nighttime) and cut points from 15 to 39 ms in 2 ms steps. That range gives 13 cut points and 26 models (derived). No kernel mode tests model counts, so this is not sealed.
- Segment length (Section 2.3.3). The text gives "5.35-min averages" and "335 second (s) segment". 335 s is 5.58 min and 5.35 min is 321 s (both derived). The units differ and the kernel does not convert them, so this is not sealed.
- Recording minimum (Section 2.3.3). "About 2.5 hours" for 30 segments of 335 s is 2.79 hours, and "about 4.5 hours" for 50 segments is 4.65 hours (derived). These are approximate and not sealed.
- Sys BP rounding. The three printed cells (10.71, 75.24, 14.06) sum to 100.01, and their implied counts (1,023, 7,185 and 1,343) sum to 9,551 (derived). The one-participant excess lies inside the combined rounding tolerance, so it is not a finding.
- Approximate counts. "Nearly 2000 females" against 1,805 (derived) is approximate wording and is not sealed.

## Limitations & Scope of Verdict

The verdict rests on three text-against-table mismatches that the printed values support. The audit did not re-run the logistic models, because individual data are not available. It used the cached full text and the two tables only. The supplementary figures were not retrieved, so statements that refer to them were not tested. Table 2 prints percentages without counts, so the integer tests use n = 9,550 as the printed denominator, and the nighttime distributions are not printed at all.

The verdict is FINDING_CONFIRMED and has three sealed defects, none of which changes the paper's cut-point result, its direction, or its upper odds-ratio bound. The sealed defects are narrow text values, not errors in the models themselves. The paper's primary conclusion, that a daytime RMSSD cut point is associated with clinical-range risk markers, is outside what these checks can test.

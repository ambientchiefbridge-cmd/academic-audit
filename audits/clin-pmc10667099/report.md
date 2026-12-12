# Audit Report: Tirzepatide after intensive lifestyle intervention in adults with overweight or obesity: the SURMOUNT-3 phase 3 trial.

- Work ID: `clin-pmc10667099`
- Track: `clinical-trials`
- DOI: `10.1038/s41591-023-02597-w`
- PMCID: `PMC10667099`
- Journal: Nature medicine (2023)

## Target Work & Canonical Source Anchors

The target is the SURMOUNT-3 phase 3 trial of tirzepatide maximum tolerated dose (10 or 15 mg once weekly) against placebo in adults with obesity or overweight and at least one weight-related complication. All participants first completed a 12-week intensive lifestyle intervention, and only those who lost at least 5 percent of body weight were randomized, in a 1:1 design, to 72 weeks of double-blind treatment. The Results state that 806 participants were enrolled into the lead-in period, of whom 579 were randomized: 287 to tirzepatide and 292 to placebo.

The canonical source is the PubMed Central JATS full-text record listed below. It contains seven printed tables, of which Table 1 (lead-in changes), Table 2 (baseline characteristics), Table 3 (adverse events) and Table 4 (efficacy) carry numbers; the Extended Data tables appear only as captions in the cached XML, and Figure 1 (the participant flow) is an image that was not read. The trial registry record (NCT04657016) was cached but not compared with the reported outcomes.

- `pmc_pmc10667099` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=10667099&retmode=xml` (SHA-256 is recorded in the bundle's source snapshot)

## Audited Claims & Verbatim Quotes

The Results state the randomized sample: "to the next phase of the study were randomized to either tirzepatide maximum tolerated dose (MTD, n = 287) or placebo ( n = 292) (Fig. 1 )".

The coprimary endpoint is stated in the Results: "tirzepatide MTD was superior to placebo, with an estimated treatment difference relative to placebo of −20.8 percentage points (95% CI −23.2, −18.5; P < 0.001)".

Table 4 prints the same endpoint as "ETD -20.8 (-23.2, -18.5) <0.001" and the responder endpoint as "OR 34.6 (19.2, 62.6) <0.001". The Results text reads "odds ratio 34.6%; 95% CI 19.2%, 62.6%; P < 0.001".

Table 2 prints the sex distribution as "Female 181 (63.1) 183 (62.7) 364 (62.9)" and "Male 106 (36.9) 109 (37.3) 215 (37.1)", and the Results state "The majority of the 579 randomized participants were white (86.0%) and female (62.9%)".

## Deterministic Forensic Verification

Four checks were run through the forensic kernel. All four returned REPRODUCED_CLEAN.

1. `economics_forensics`, mode `cross_table_sample_conservation`: the printed arm sizes 287 and 292 sum to 579 (derived), equal to the randomized total printed in the Results (579). Relative difference 0.0 (derived).
2. `contingency`, sex by arm: the table rows 181 and 106 (tirzepatide) and 183 and 109 (placebo) reproduce the printed row totals 287 and 292 and column totals 364 and 215 (grand total 579, all derived and matching). The sex-by-arm p-value is 0.92 by chi-square, 0.99 with Yates correction, and 0.93 by Fisher exact (derived; no printed test to compare).
3. `regression_consistency`, primary weight-change treatment difference: printed estimate -20.8, interval (-23.2, -18.5). Derived standard error 1.1965 from the interval with a t critical value on 577 degrees of freedom. Midpoint -20.85 (derived), so beta minus midpoint is 0.05 (derived), inside the 0.1 tolerance for one-decimal printing. Derived z is -17.38.
4. `table_ratio_and_subgroup`, log-ratio midpoint: odds ratio 34.6 with interval (19.2, 62.6), one-decimal printing, P below 0.001. The geometric midpoint is 34.67 (derived), and the rounding range of the midpoint is 34.61 to 34.73 (derived), which overlaps the range 34.55 to 34.65 that rounds to the printed 34.6.

Further checks were computed by the auditor outside the kernel, all from printed values. The count-and-percentage pairs in Table 2 and Table 3 were checked against each arm's sample size: 178 cells carry a count and a percentage. All 178 reproduce when the printed percentage is computed as the count divided by the arm's denominator (287, 292, or 579), rounded to one decimal, with the three polycystic ovarian syndrome cells using the female denominators 181, 183 and 364 (derived; the denominator is inferred from the printed percentage). For the non-lipid secondary differences in Table 4 (body weight in kilograms, BMI, systolic and diastolic blood pressure, waist circumference, fasting glucose, HbA1c, SF-36 physical functioning, and IWQOL-Lite-CT), the printed estimated difference equals the difference of the printed least-squares means to within 0.1 (derived). For the eight per-cent-change lipid and insulin rows, the printed estimated treatment difference equals (1 + tirzepatide change) divided by (1 + placebo change), minus 1, to one decimal (for example total cholesterol gives -7.79, printed -7.8; fasting insulin gives -48.08, printed -48.1; derived). The Results text completion figures also reconstruct uniquely: 252 of 287 is 87.8 percent and 227 of 292 is 77.7 percent, summing to 479 (derived), matching the 479 stated. Likewise 226 of 287 is 78.7 percent and 203 of 292 is 69.5 percent, summing to 429, matching the text.

Discrepancies seen and not counted as findings:

- Responder denominator. The Results give "16.5% (48)" for placebo responders at 5 percent weight loss. The count 48 over 292 gives 16.4 percent (derived). The printed 16.5 would require a denominator of 291 (derived). Table 4 reports model-based least-squares percentages, so the text may mix a model estimate with a raw count. Not counted.
- Efficacy-estimand count. The Results give "94.4% (268)" for the efficacy estimand. Over 287 the count is 93.4 percent (derived); 94.4 percent corresponds to a denominator of about 284 (derived). The efficacy population size is not stated in the text. Not counted.
- Unit error in the odds ratio. The Abstract and Results write "odds ratio 34.6%", where an odds ratio is unitless. Not counted; it is a wording issue.
- Row label. The Table 4 row "Participants maintaining at least 80 percent of lead-in body weight lost" is labelled "ETD 19.7 (10.3, 37.6)". Its values form a symmetric interval on the log scale around 19.68 (derived), which is the pattern of an odds ratio, not a difference. Not counted.
- Non-randomized enrolees. The text attributes 17.5 percent of participants to failing the 5 percent threshold, which is 141 of 806 if the denominator is the enrolled group (derived). The 806 minus 579 gives 227 non-randomized participants (derived), so 86 would be explained by other reasons. Figure 1 was not read, so the other reasons cannot be checked. Not counted.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram summarizes the enrolment and randomization flow stated in the text. The primary contrast is the treatment difference between randomized arms after the lead-in, not the change from baseline. The lead-in step selected participants who had already lost weight, which the Discussion acknowledges as a limit on generalizability.

Counterfactual values for the discrepancies above, all derived:

- For the placebo responder count, a denominator of 291 would reproduce the printed 16.5 percent with the count of 48. The 292 randomized placebo participants give 16.4 percent.
- For the efficacy count, a denominator of 284 would reproduce 94.4 percent with the count of 268.
- For the sex contingency, the printed percentages would be reproduced at the printed denominators; no alternative is needed.
- For the primary estimate, a midpoint of exactly -20.8 would require the two printed bounds to sum to -41.6 (derived). They sum to -41.7, a difference of 0.1 that lies within the rounding of three one-decimal numbers (derived).
- For the odds ratio, the printed bounds give a geometric midpoint of 34.67 (derived), which rounds to 34.7 rather than 34.6. The printed 34.6 is reached only when the bounds sit at the low end of their rounding ranges (for example an upper bound of 62.5 gives 34.64, derived). The triple is therefore consistent only within rounding, and this is noted rather than counted.

Sensitivity to the degrees of freedom: the standard error used a t critical value of 1.9641 on 577 degrees of freedom (derived). Replacing it with the normal value of 1.9600 changes the expected bounds by about 0.005 (derived), which does not change any verdict.

## Falsification Checks & Alternative Explanations

Each REPRODUCED_CLEAN check cites a verbatim Methods or Results sentence. The primary treatment-difference check cites "Continuous endpoints were analyzed using a MMRM model". The odds-ratio check cites "categorical endpoints were analyzed by logistical regression". The sample-count check cites the randomization sentence, and the contingency check cites the Results sentence about the randomized sex distribution.

Alternative explanations for the responder-denominator mismatch include a model-based estimate reported beside a raw count, a different denominator for the responder endpoint in the analysis set, or a transcription error. The efficacy-estimand difference is most plausibly a smaller efficacy population, which the paper's Methods describe as separate from the randomized population. The unit error in the odds ratio and the ETD label on the maintenance row are typesetting explanations.

For the non-randomized enrolees, the 86 unexplained participants are most plausibly screening exclusions other than weight loss, which Figure 1 would show. Without the figure, this cannot be verified.

## Limitations & Scope of Verdict

REPRODUCED_CLEAN here means four checks passed: the randomized arm sum, the sex-by-arm contingency margins, the midpoint of the primary treatment difference, and the log-scale midpoint of the 5 percent responder odds ratio. The verdict does not assess the randomization procedure, the stratification, the missing-data model, the estimand choices, the adherence analyses, or the safety conclusions, which depend on the full methods and supplementary material not cached here.

The standard error in the primary check was derived from the printed interval, not taken from the paper, so the check tests midpoint symmetry and not the reported model standard error. No individual-level data were available, so no effect was re-estimated. The 178 count-and-percentage cells were checked for arithmetic consistency only.

The additional-efficacy and additional-safety tables appear only as captions in the cached XML, so their values could not be checked. Figure 1 and Figure 2 were not read.

Five discrepancies were seen and not counted: the responder denominator, the efficacy-estimand count, the odds-ratio unit, the ETD label on the maintenance row, and the non-randomized enrolee count. Each is a derived observation that depends on how the text pairs counts with percentages. The verdict does not depend on them, and a reviewer may decide whether any meets the bar for a confirmed finding.

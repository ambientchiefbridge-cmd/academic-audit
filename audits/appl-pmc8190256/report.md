# Audit Report: Considering lead-time bias in evaluating the effectiveness of lung cancer screening with real-world data.

- Work ID: `appl-pmc8190256`
- Track: `applied-econ`
- DOI: `10.1038/s41598-021-91852-6`
- PMCID: `PMC8190256`
- Journal: Scientific reports

## Target Work & Canonical Source Anchors

- `pmc_pmc8190256` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8190256&retmode=xml` (SHA-256: `00af8fc509834f5afedc704dd6c46dd646b8f347cd2c939ed2635521975d60f5`)

The canonical source is the PMC JATS XML record named above. Its SHA-256 digest is recorded in the source snapshot, and the cached copy used for this audit was the one retrieved for the checkout. The paper is an applied economics study of lung cancer screening in Taiwan. It uses the Taiwan National Cancer Registry, linked to national insurance catastrophic-illness registries, to build a cohort of 78,897 patients aged 55 to 82 diagnosed in 2002 to 2015. Each patient was matched one-to-ten to randomly selected referents, giving 788,820 referents. Life expectancy (LE) was extrapolated to lifetime, and a "loss-of-LE" was defined as the LE difference between cases and matched referents. Screening benefit was then projected by multiplying pathology-specific and stage-specific values by stage shifts borrowed from the National Lung Screening Trial (NLST), with 10,000 simulated participants over 1,000 iterations.

The audit used the printed Table 1, Table 2, and Table 3, the sentences in the Results section that state arithmetic on printed values, and the abstract's stated cohort and referent totals. Supplementary Tables S1 to S3 and Supplementary Figures S1 and S2 were not available in the cache, and the figure images were not inspected.

## Audited Claims & Verbatim Quotes

The audit tested four claims that can be recomputed from printed values.

1. Claim A: the eighteen subgroup cohort counts in Table 1 sum to the printed "All Referents" row cohort total of 78,897. The table row reads: "All Referents 78,897 788,820 63.9 52.5 47.5 7.8 0.0 0.3 0.9 0.1" (source: Table 1).
2. Claim B: the eighteen referent counts in Table 1 sum to the printed referent total of 788,820. The abstract states the matching as "78,897 Taiwanese nationwide lung cancer patients aged 55-82 were matched with 788,820 referents".
3. Claim C: the Results text states that stage IV adenocarcinoma has LE 1.9 years and stage IA has LE 14.5 years, a gain of "12.6 years", and that loss-of-LE saved is "11.4 (= 15.1–3.7) years", leaving "1.2 (= 12.6–11.4) years".
4. Claim D: the Results text states that LE gained "410.3" years and loss-of-LE saved "297.1" years, indicating that the former approach would "over-estimate the effectiveness by 38%".

Claims A and B are the subject of formal checks. Claims C and D are arithmetic on printed values and are reported in the verification section as derived results, not as formal checks.

## Deterministic Forensic Verification

Two formal checks were run with the denominator-conservation mode of the supplement conservation check type. Each used the printed row counts as inputs and the printed total as the reference.

- Check chk-1 (Claim A): the eighteen cohort counts sum to 78,897, equal to the printed total. Result: consistent. The check reproduced the printed denominator with no missing data declared.
- Check chk-2 (Claim B): the eighteen referent counts sum to 788,820, equal to the printed total. Result: consistent.

Derived results computed for this report, not counted as checks:

- The cohort-weighted mean of the printed male percentages across the eighteen rows that report one is 63.93 percent, against a printed All row value of 63.9 percent. The printed value is consistent at one decimal place.
- Claim C arithmetic: 14.5 minus 1.9 is 12.6 years, and 15.1 minus 3.7 is 11.4 years, so the difference is 1.2 years. With each printed value rounded to one decimal place, the bounds are 12.5 to 12.7 years for the LE gain, 11.3 to 11.5 years for the loss saved, and 1.0 to 1.4 years for the difference.
- Claim D arithmetic: 410.3 divided by 297.1 is 1.381, an over-estimate of 38.10 percent. Across the rounding bounds of the two printed values (410.25 to 410.35 and 297.05 to 297.15), the over-estimate lies between 38.06 and 38.14 percent, so the printed "38%" is consistent.
- In Table 3, LE gained exceeds loss-of-LE saved in all eleven printed rows that report both quantities.

Observations recorded but not counted as failed checks:

- The referent counts total 788,820, which is 150 fewer than ten times the cohort total of 78,897 (788,970). The paper describes the matching as one-to-ten. The shortfall may reflect unmatched cases, but the paper does not say so.
- Table 2 has no row for BAC (bronchioloalveolar carcinoma). Its study-cohort rows sum to 78,015, and adding the Table 1 BAC count of 882 gives 78,897. The omission is consistent with the total, but Table 2 does not state it.
- The IA and IB rows total 7,921 patients, against 7,930 in the stage I row. Nine patients are not in the listed substages.
- Weighting the printed IA and IB LE values (14.5 and 11.2) by their counts gives 13.06 years, against 13.6 years printed for stage I. Weighting the comorbidity-matched loss values (3.7 and 5.9) gives 4.66 years, against 4.0 years printed for stage I. These are not counted as arithmetic impossibilities, because each subgroup LE is a separate fitted extrapolation and the stage I row may have been fitted on a different population.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism is the contrast between two ways of scoring the same projected screening benefit. The first scores each stage shift by the LE gained from earlier diagnosis. The second scores it by the loss-of-LE saved, which compares cases with matched referents. Using printed values, the stage IA versus stage IV contrast is 12.6 years on the LE scale and 11.4 years on the loss scale. The difference of 1.2 years is the portion of the LE gain that the paper attributes to age, sex, calendar year, and comorbidity differences at diagnosis. These are printed values (Table 2 and Results text) combined by subtraction, so the bounds above apply.

At the projection level, the printed totals are 410.3 life-years for LE gained and 297.1 life-years for loss-of-LE saved, a difference of 113.2 life-years (derived). Table 3 reports how the two totals move under alternative assumptions. The derived gaps, each with rounding bounds of about 0.1 life-year from one-decimal inputs, are:

- over-diagnosis of 100 percent: 113.2 life-years;
- over-diagnosis of 50 percent: 120.2 life-years;
- over-diagnosis of 3 percent: 124.9 life-years;
- over-diagnosis of 0 percent: 125.3 life-years;
- test sensitivity of 80 percent: 95.9 life-years;
- test sensitivity of 60 percent: 72.4 life-years;
- NELSON stage shift: 106.4 life-years;
- smokers subgroup: 110.1 life-years.

The gap widens as the over-diagnosis proportion falls, which the Results text also states. The value that would reproduce the printed 38 percent over-estimate is any pair of totals whose ratio is 1.38; the printed pair satisfies this within rounding. No value was read from a figure image in this audit.

## Falsification Checks & Alternative Explanations

The methods quote recorded for both formal checks is "matched lung cancer patients with referents randomly selected from the general population", taken from the matching description in the methods section. It establishes that the cohort and referent totals are the matching output the table is meant to report.

The sum agreement in checks chk-1 and chk-2 shows that the printed row counts in Table 1 are internally consistent. It does not test the life-expectancy model, the extrapolation, or the stage shifts.

Alternative explanations for the observations recorded above were considered. The 150-referent shortfall could reflect unmatched cases, which the paper does not state. The absent BAC row in Table 2 could reflect a separate analysis of BAC that the text does not describe. The mismatch between the stage I row and the weighted IA and IB values could arise from separate extrapolations fitted to each subgroup, from a different population in the stage I row, or from different assignment of mixed-histology cases. The available text does not allow these to be separated, so the observations are recorded without a conclusion about cause.

The direction of the LE-versus-loss gap is the same in every printed Table 3 row. An alternative explanation that the gap is produced only by the chosen over-diagnosis assumption is not supported by the printed rows, because the gap remains positive when test sensitivity and the stage shift are varied.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN applies only to the two denominator-conservation checks on the printed Table 1 counts. It does not assess the validity of the loss-of-LE method, the rolling extrapolation, or the projections.

Not reproduced: the Kaplan-Meier survival estimates, the restricted cubic spline extrapolation, and the 100 bootstrap intervals, because they depend on registry microdata that are not in the cache. The 10,000-participant simulation and its prediction intervals could not be re-run. The extrapolation validation, which the paper reports as relative biases of 1.1 to 7.1 percent in Supplementary Table S3, was not available. Supplementary Figures S1 and S2 and Supplementary Table S2 were also unavailable.

Assumptions taken from the paper without verification: the NLST stage shift and pathology shift, the over-diagnosis proportions, and the LDCT sensitivity values. Figure images were not inspected, so no value in this report comes from a figure. Every number in this report is either printed in the source, computed in this audit from printed values, or a rounding bound computed from the printed precision.

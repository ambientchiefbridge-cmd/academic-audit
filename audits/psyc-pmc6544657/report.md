# Audit Report: Altered functional connectivity associated with time discounting in chronic pain.

- Work ID: `psyc-pmc6544657`
- Track: `psych-behavior`
- DOI: `10.1038/s41598-019-44497-5`
- PMCID: `PMC6544657`
- Journal: Scientific reports

## Target Work & Canonical Source Anchors

The article reports a behavioural and resting-state fMRI study of 19 patients with chronic neck pain and 19 age- and gender-matched healthy volunteers. Time discounting was estimated per subject with a hyperbolic model fitted by non-linear least squares. Behavioural measures (pain intensity, K6, AIS, TSK, the three Sense of Coherence subscales and financial strain) were compared between groups in Table 1. The canonical source is the PMC JATS XML for PMC6544657, with the source file SHA-256 recorded in the bundle manifest. The cached article contains one table (Table 1) and four figures. Figure images were not used for any number. The supplementary material (Supplementary Tables 1 to 10 and Supplementary Figures 1 to 4) was not downloaded. The 95 off-site healthy control data sets from the NITRC connectome project were not retrieved.

The precheck reported no retraction, no expression of concern, and no prior public scrutiny. The leads screen returned no count or estimate leads.

## Audited Claims & Verbatim Quotes

Table 1, quoted from the cached source, gives group means with SEMs and the group counts for the financial-strain row. The header reads "Healthy (n = 19) Patients (n = 19) p-value". The financial-strain row reads "High financial strain 7, 36.8 6, 31.6 0.74". The pain row reads "Pain intensity (1-10) - 4.53, 0.40". The table footnote states: "Age and gender adjusted regression analyses were performed for continuous data, and age and gender adjusted logistic analysis was performed for categorical data."

The Methods state the questionnaire battery: "Participants completed self-report questionnaire including NRS for pain intensity, Kessler Psychological Distress Scale (K6), Athens Insomnia Scale (AIS), Tampa Scale for Kinesiophobia (TSK), Sense of Coherence (SOC), financial strain, and time discounting questionnaire."

The Results state that the time discounting factor k showed no significant group difference. The Figure 1b legend gives p = 0.74, which matches the Table 1 value.

## Deterministic Forensic Verification

Rows run: 13 means from Table 1 (K6, AIS, TSK, comprehensibility, manageability, meaningfulness and pain, for each group where printed), each tested with GRIM at two decimals for n = 19; one contingency check on the high financial-strain counts and percentages (7 of 19 and 6 of 19); four count-only checks on group sizes and design counts (recorded as explained, not substantive). Sealed as REPRODUCED_CLEAN: 14 checks (13 GRIM, 1 contingency).

All 13 means are arithmetically possible for n = 19 when the score is a whole number. Each has exactly one integer total that rounds to the printed value (for example 22 gives 1.16, 115 gives 6.05, 513 gives 27.00, and 86 gives 4.53). Both printed financial-strain percentages reproduce: 7 of 19 is 36.84%, printed as 36.8; 6 of 19 is 31.58%, printed as 31.6.

Printed values and derived values are kept apart. The counts, means and percentages are printed values. The totals (for example 22 for K6 in the healthy group) are derived integers, and no such total is printed. The check does not test the scoring of the instruments, because the paper does not state how the instruments are scored. It states that the TSK has 11 items, and gives no item count for K6, AIS or the Sense of Coherence subscales. The checks assume that each participant's score is a whole number, as a sum of item ratings is.

Not sealed, with reasons. The nine printed p-values in Table 1 cannot be recomputed. The table footnote states that they come from age- and gender-adjusted models, and the adjustment data were not retrieved. The NHST kernel tests unadjusted p-values only, so it does not apply. An unadjusted approximation from the printed means and SEMs gives p near 0.73 for log k (printed 0.74) and near 0.08 for manageability (printed 0.12). The adjustment could account for the manageability difference, so it is recorded as a row that would need the adjusted model to test. The correlation coefficients, mediation coefficients, graph metrics and ANCOVA statistics appear only in figure panels or are not printed, so they were not tested.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the means, the sensitivity question is whether any other integer total would give the printed value. For n = 19, the spacing between achievable means is 1/19, or about 0.0526. A printed two-decimal value can therefore be reached by at most one integer total in most cases, and the check reports each one. The result would change if the scores were not whole numbers, for example if a subscale were a mean of items. The paper's scoring is not stated in the text, so that alternative is recorded as an assumption rather than a finding.

For the financial-strain row, the percentages are fixed by the counts. Changing the denominator to 19 leaves them unchanged, because both groups have 19 members. A different denominator (for example, the number of patients with complete questionnaires) would produce different percentages, but the paper states no such denominator, so no alternative is tested.

## Falsification Checks & Alternative Explanations

For the GRIM checks, the alternative explanations are a non-integer score, a different n, or a mean of item means. The Methods name the instruments but do not state the scoring rule, so the non-integer alternative cannot be excluded from the text alone. Each GRIM result is still a pass under the whole-number assumption, and none of the means fails.

For the financial-strain contingency check, the alternative explanation is a different denominator. Both counts are whole numbers within groups of 19, and both printed percentages reproduce, so no alternative changes the result.

For the group-size checks, count sums reproduce (6 + 13 = 19, 30 + 65 = 95, and 2 + 36 = 38 = 19 + 19). These are recorded as explained, and they are not substantive checks.

The adjusted p-values are not tested, and the reasons are given above. The unadjusted approximation was computed only to show that the printed values lie near that approximation. It is not a test of the stated analysis.

## Limitations & Scope of Verdict

The verdict covers the single table and the Methods, Results and Figure legends as they appear in the cached JATS XML. The supplementary tables and figures were not downloaded, so the regression, mediation and graph-metric statistics were not checked. The adjusted p-values were not recomputed because the covariate data were not retrieved. Figure values were not read. The verdict is REPRODUCED_CLEAN on the checks listed, with 14 substantive checks sealed. It does not assess the article's interpretation of the correlations, the mediation models, or the neuroscience conclusions.

# Audit Report: A pilot study investigating the effect of serum 25-hydroxyvitamin D on device-estimated sleep metrics in young black women: a single-arm open-label clinical trial.

- Work ID: `clin-pmc13592166`
- Track: `clinical-trials`
- DOI: `10.1093/sleepadvances/zpag096`
- PMCID: `PMC13592166`
- Journal: Sleep advances : a journal of the Sleep Research Society

## Target Work & Canonical Source Anchors

The paper reports a cross-sectional analysis of 43 young adult Black women and a single-arm, open-label intervention in the 16 participants with serum 25-hydroxyvitamin D below 30 ng/ml who completed an 8-week oral vitamin D3 course of 5000 IU per day. The outcomes are device-estimated sleep metrics from 14 days of wrist actigraphy, urinary 6-sulfatoxymelatonin, and the Pittsburgh Sleep Quality Index.

The canonical sources are the PMC JATS XML record for PMC13592166 and the ClinicalTrials.gov record for NCT05656742, both retrieved as structured data and pinned by hash:

- `pmc_pmc13592166` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13592166&retmode=xml` (SHA-256: `bf3aa873f959020ec25c0e9384e642d082f332f86058d03604c334e2dd473e39`)
- `ctgov_nct05656742` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT05656742` (SHA-256: `fc8cbf2c6d5768304cf87e42050a52ae96c3054482eafd0519bcdd6d5d6c67e2`)

The paper contains two tables and four figures. The figures (including the CONSORT flow diagram, Figure 1) are images and were not retrieved, so no value was read from them. Supplementary Table S1 was not downloaded.

## Audited Claims & Verbatim Quotes

The registration record names the study "Effects of Vitamin D on Cardiovascular Health in Black Women" and lists three primary outcomes. The first is "Change in 24-hour ambulatory systolic and diastolic blood pressure (mmHg) using an at-home ambulatory blood pressure monitor." The record lists the same two outcomes as the paper for sleep duration and efficiency, and 25(OH)D. The secondary outcomes include pulse wave analysis, carotid-femoral pulse wave velocity and carotid pulsatility.

The paper's description of blood pressure is: "Seated resting BP was assessed in triplicate for screening purposes only (Omron 5 Series, BP7200)." The words ambulatory, pulse wave, carotid and Sphygmocor do not appear in the paper.

The paper's intervention result is: "we did not observe any effect of vitamin D supplementation on device-estimated sleep metrics, Log(aMT6s:creatinine), or self-report sleep (Table 2)." The abstract states "Among intervention participants, paired-sample t-tests demonstrate a significant increase in [25(OH)D] (16.8 ± 7.0 vs. 55.3 ± 10.0, ng/ml; p < .001)".

Table 2 prints baseline and week 8 means and standard deviations, Cohen's d, 95% confidence intervals and p values for 18 outcome rows, with a footnote giving N = 12 for SOSD and N = 14 for aMT6s:creatinine.

## Deterministic Forensic Verification

Two checks were sealed. The first is a `registry_diff` comparison of the registered primary outcomes against the paper, which is a REGISTERED_ENDPOINT_DIVERGENCE finding (`chk-1`, tier 1, headline impact unclear). The paper names no primary outcome. The published outcomes entered for the comparison are the sleep duration, sleep efficiency and 25(OH)D outcomes that the paper reports. The registered blood pressure outcome has no counterpart in the paper, and the paper describes blood pressure only as a screening measure. The comparison used the current registry record only.

The second is a `contingency` check on the season of testing rows in Table 1 (`chk-t1-season-pct`, tier 2, headline not affected). The table prints N = 43. The season counts are 15 (48%), 4 (13%), 3 (10%) and 9 (29%). They sum to 31, and the percentages reproduce only on 31; over 43 they would be 35%, 9%, 7% and 21%. The table has no footnote or missing count for these rows.

Rows run by hand, not sealed:

- Table 2, 18 rows. The confidence interval midpoint equals Cohen's d within rounding in every row. The paired-test p values cannot be reproduced, because the test needs the standard deviation of change or the baseline-to-week-8 correlation, and neither is printed. For example, the sleep duration row (d = -0.05, n = 16) gives p = 0.84 if d is the paired effect size, against 0.89 printed. The half-widths of several rows are wider than the 16-person normal approximation allows (PSQI component 1: 0.525 against 0.493; PSQI sleep efficiency: 0.525 against 0.492; component 5: 0.535 against 0.499). The paper does not state the confidence interval method, so these rows were not sealed.
- Five Pearson correlations of change, with p values. Computed two-sided p values reproduce the printed values within rounding: sleep duration r = 0.08, p = .77 (N = 16; range 0.754 to 0.783); sleep efficiency r = 0.03, p = .90 (N = 16; range 0.898 to 0.927); SDSD r = -0.02, p = .93 (N = 16; range 0.927 to 0.956); SOSD r = -0.09, p = .79 (N = 12 from the footnote; range 0.769 to 0.793); log aMT6s r = 0.08, p = .78 (N = 14 from the footnote; range 0.773 to 0.799). The one-sided values do not match, so the two-sided reading is the consistent one. These were not sealed.
- Text percentages on N = 43: 30 (70%), 35 (81%), 15 (35%), 12 (28%) and 7 (16%) all reproduce with a denominator of 43. Vitamin D status groups 12, 12 and 19 sum to 43.
- Cross-sectional regression p values (B, 95% CI, p). These reproduce within the range of rounding and the unknown degrees of freedom, with one borderline row: SDSD, B = -0.38, 95% CI -1.02 to 0.26, p = .23. Its implied t of about 1.14 to 1.19 gives p of 0.24 to 0.26 at 36 degrees of freedom and 0.235 to 0.255 under the normal reference. Degrees of freedom are not stated, so this was not sealed.

Counts in total: two sealed checks; 18 Table 2 rows checked for midpoint and width; five correlations checked; five text percentages on N = 43 checked; one participant flow checked and not sealed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The primary-outcome conflict does not depend on any rounding. If the registered blood pressure outcome were published in an unlisted table or supplement, the divergence would be resolved, and the paper text makes no such reference. If the outcome was added to the record after the data were collected, the divergence would reflect a registration change rather than a reporting omission. The current record shows a last update on 2025-01-24, after the study's primary completion date of 2024-08-13, so the timing of the change cannot be determined from the retrieved record.

Derived values: the registry lists 22 enrolled participants (actual). The paper reports 16 completers, 8 discontinuers and 5 decliners. If the discontinued participants were enrolled, 24 participants started, which does not match 22. The registry enrollment definition is not stated, so this was not sealed.

Derived from the paper's own figures: the participant flow for the intervention sums to 29 (16 + 8 + 5) against 31 participants printed as eligible. The two unaccounted participants cannot be identified from the text. The CONSORT figure was not retrieved, and it may show them.

Season of testing counts sum to 31, against the table's N of 43. A denominator of 31 reproduces the printed percentages; a denominator of 43 gives 35%, 9%, 7% and 21%. The paper reports 12 participants with insufficient and 19 with deficient vitamin D, which also total 31 and were eligible for the intervention. The season rows may describe that group only, but the table does not say so.

## Falsification Checks & Alternative Explanations

The registered blood pressure outcome may be reported in a separate publication from the same trial. The paper does not point to one, and no search for one was made. Alternative explanations for the registry divergence were also searched in the paper itself: the paper contains no amendment, deviation or protocol-change statement, and the words ambulatory, pulse wave and carotid do not appear. The registration is cited only once, in the ethics paragraph, with the study identifier. The blood pressure sentence in the methods is the nearest statement, and it describes a screening use only. That sentence is quoted in the verification record.

The baseline_carlisle lead on Table 2 from the precheck is not applicable. The study is single-arm and not randomized, and Table 2 compares a participant's own baseline and week 8 values, so a baseline balance test does not apply.

The sleep-efficiency and SOSD findings from the cross-sectional analysis, and the adjusted results that lost significance, were not recomputed, because their degrees of freedom are not stated.

## Limitations & Scope of Verdict

The verdict is FINDING_CONFIRMED on one structural point and one table point. The table point is the undisclosed base of 31 in the season rows. The structural point is this: the registered primary outcome of 24-hour ambulatory blood pressure is not reported in the paper, and the paper does not disclose its omission. The finding is provisional. Only the current registry record was retrieved, and no archived or first-posted version was accessible, so it cannot be established whether the outcome was listed at registration. The registry history is needed to decide the question.

The finding does not establish any effect on sleep, on 25(OH)D, or on cardiovascular health, and it does not address the statistical methods of the sleep analyses. The sleep headline is not affected by the omission, so the impact is marked unclear pending review.

Unsealed items: the paired-test p values for Table 2, the confidence interval widths for the PSQI component rows, the intervention participant flow, the registry enrollment count, the 16% SOSD percentage (which equals 18% on N = 38), and the regression p values with unstated degrees of freedom. Figures 1 to 3 and Table S1 were not downloaded.

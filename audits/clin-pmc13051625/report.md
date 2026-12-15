# Audit Report: Efficacy of a smartphone game to increase age and condom use at first sex among adolescents in Kenya (Tumaini): a randomised controlled trial.

- Work ID: `clin-pmc13051625`
- Track: `clinical-trials`
- DOI: `10.1016/s2352-4642(25)00353-0`
- PMCID: `PMC13051625`
- Journal: The Lancet. Child & adolescent health

## Target Work & Canonical Source Anchors

The audited article is a two-arm, individually randomised trial of the Tumaini smartphone game against a maths-game control in Kisumu, Kenya. The canonical sources are the PMC JATS XML and the ClinicalTrials.gov record NCT04437667, both listed above with their SHA-256 digests. The JATS text, tables and footnotes were the only article sources used for arithmetic. The registry record was used for enrollment and outcome comparison.

The article reports 996 adolescents at baseline (499 intervention, 497 control) and 974 at endline (485 intervention, 489 control). Of the 974, 484 are female and 490 are male. The registry record lists an actual enrollment of 1000 and a status of SUSPENDED pending a renewal decision. The precheck found five tables, one figure, two supplement PDFs and one registry record. The figure and the two supplement PDFs were not opened in this pass, so the verdict covers the tables and running text only.

## Audited Claims & Verbatim Quotes

The primary outcome is high-risk sexual debut at endline. The abstract states: "10% (41 of 409) of participants in the control group reported a high-risk sexual debut compared with 6% (23 of 407) of participants in the intervention group". The reported risk ratio is 0.56 with a 95% CI of 0.34 to 0.92.

The unprotected first sex claim among participants who had sex during the study reads: "50% (41 of 82) of participants in the control group had had unprotected first sex, compared with 28% (23 of 81) of participants in the intervention group".

The hours-played claims are quoted from the Results. The first reads: "a mean total of 33·7 h (SD 17·6) of Tumaini and 32·6 h (18·4) of Brainilis was played". The second and third read: "mean hours played by those exposed: 19·8 [SD 15·0]" for the control arm and "mean hours played by those exposed: 11·0 [9·2]" for the intervention arm.

The denominator claims rest on the Table 1 footnote, "Socioeconomic status missing for four participants in the intervention group", the Table 2 footnote excluding "participants who had had sex at baseline (n=150)", and the Results sentence giving "484 female and 490 male".

## Deterministic Forensic Verification

Ten checks were sealed. All ten reproduce within the printed rounding, and none is flagged by the kernel. The values below are computed from the printed cells unless marked as read from text.

Denominator checks. The 974 endline participants split as 484 female and 490 male, which is printed in the text and sums correctly. Table 1 socioeconomic counts reconcile with the declared missing values: intervention 233 + 248 + 4 missing = 485, and control 238 + 246 + 5 missing = 489. The Table 2 footnote exclusions give 974 - 150 - 8 = 816, which equals 407 + 409, the two Table 2 arm denominators.

Contingency checks. For the primary outcome, 23/407 = 5.65% and 41/409 = 10.02%, which print as 6% and 10%. The risk ratio is 0.564, with a log-scale 95% CI of 0.345 to 0.922, which prints as 0.56 (0.34 to 0.92). For unprotected first sex, 23/81 = 28.40% and 41/82 = 50.00%, which print as 28% and 50%. The derived risk ratio is 0.568 (0.378 to 0.854), which prints as 0.57 (0.38 to 0.85).

Subgroup weighted-mean checks. Pooling the sex-specific Table 5 cells with sample SDs gives the following. Intervention Tumaini: mean 33.75, SD 17.63, printed 33.7 and 17.6. Control Brainilis: mean 32.60, SD 18.38, printed 32.6 and 18.4. Control Tumaini among those exposed: mean 19.78, SD 15.02, printed 19.8 and 15.0. Intervention Brainilis among those exposed: mean 10.99, SD 9.23, printed 11.0 and 9.2. The Tumaini intervention mean sits on a rounding edge (33.75). Letting each sex-specific mean and SD vary across its printed rounding interval moves the pooled mean between 33.71 and 33.80, which overlaps the printed 33.7 interval, so it is consistent with the inputs.

Discrepancies seen and not counted:

1. Control denominators differ between tables for the same population. Table 2 uses 409 control participants (207 female). Table 3 uses 408 (206 female). Neither change moves a printed percentage: 56/408 and 56/409 both print as 14%, and 24/206 and 24/207 both print as 12%.
2. The participant flow does not close from the text. 996 baseline minus 20 excluded gives 976, not the 974 analysed. By arm, 499 - 13 = 486 (printed 485) and 497 - 7 = 490 (printed 489). The flow figure was not read, so an unlisted category may account for this.
3. Four printed percentages and one ratio miss their rounding bound by 0.04 points or less. 467/484 = 96.49% (printed 97%); 281/489 = 57.46% (printed 58%); 408/483 = 84.47% (printed 85%); 184/208 = 88.46% (printed 89%). The ratio 408/315 = 1.2952 prints as 1.29, a 0.005 difference.
4. Age at first sex p values in Table 3 recompute to 0.22 for all participants (printed 0.19), 0.85 for female (printed 0.83) and 0.13 for male (printed 0.12). The group sizes for these tests are not printed, so these values assume the ever-had-sex counts. Every printed and recomputed p value is above 0.05, so no significance decision changes.
5. The registry lists three primary outcomes: age at first sex, percentage reporting condom use at first sex, and the binary risk outcome. The article designates the binary risk outcome as "The primary outcome" and describes the other two as "also assessed". All three are reported in Tables 2 and 3. The registry enrollment is 1000 (actual), against 996 at baseline in the article.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The primary risk ratio depends on the intervention numerator. Holding the control count (41 of 409) and the intervention denominator (407) fixed, only a numerator of 23 reproduces the printed 0.56. A numerator of 22 gives 0.539 and a numerator of 24 gives 0.588. The printed value therefore identifies the count exactly, and the count matches the printed 23.

Rounding bounds were derived, not assumed. The kernel flags a row only when the derived and printed values differ by more than twice a half-unit of the printed precision. For a printed whole-number percentage, that threshold is 1.0 percentage point. For a printed two-decimal ratio, it is 0.01. For a printed one-decimal mean, it is 0.10. The largest differences in this paper are 0.04 percentage points, 0.005 on a ratio and 0.05 on a mean. None comes close to the threshold, so none would be flagged.

The Tumaini intervention mean would be flagged only if the derived pooled mean lay outside 33.6 to 33.8. The derived value is 33.75, which is inside that range.

## Falsification Checks & Alternative Explanations

The hours-played checks depend on how the Table 5 cells are denominated. The text describes the control and intervention exposure means as applying to those exposed. For intervention Brainilis, the exposed reading (34 female and 49 male) reproduces the printed 11.0 and 9.2, while treating the cells as applying to all 241 and 244 participants gives 10.90 and 9.36, which do not reproduce. For control Tumaini, both readings reproduce the printed mean and SD, so that row does not discriminate between them. The exposed reading is therefore supported by one row and is not contradicted by the other.

The denominator discrepancy between Tables 2 and 3 could reflect one participant with missing age or missing sex in Table 3, but the paper does not state this. The effect on printed values is nil, as shown above.

The article states that "I don't know" responses were coded as no. That choice moves numerators in Tables 2 and 4 and is disclosed in the methods. It was not tested here, and the sensitivity analyses that exclude those responses are in the appendix, which was not read.

The risk ratios are unadjusted, as the methods state. The checks reproduce the unadjusted values from the printed counts, which is the only model the tables support.

The registry comparison could reflect a labelling choice rather than a change in analysed outcomes. All three registered primary outcomes appear in the reported tables, so no registered outcome is missing from the analysis.

## Limitations & Scope of Verdict

The verdict covers the PMC JATS XML tables and running text and the ClinicalTrials.gov JSON record. It does not cover the flow figure, the two supplement PDFs, or the appendix pages cited for sensitivity analyses. The age p-value recomputation assumes group sizes that the paper does not print. The registry record is dated 2025-09 for its last verification, and the article describes the trial as suspended pending extension.

The checks test arithmetic consistency between printed numbers. They do not test whether the trial was conducted as described, whether randomisation or masking was effective, or whether the chosen analysis is the right one. The verdict REPRODUCED_CLEAN means that the ten recomputed checks matched the printed values within rounding, and that the discrepancies listed above were reviewed and not counted.

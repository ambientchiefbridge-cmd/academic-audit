# Audit Report: Brain responses to biological motion predict treatment outcome in young children with autism.

- Work ID: `clin-pmc5314125`
- Track: `clinical-trials`
- DOI: `10.1038/tp.2016.213`
- PMCID: `PMC5314125`
- Journal: Translational psychiatry

## Target Work & Canonical Source Anchors

The target is a 2016 Translational Psychiatry report of a single-group pretest-posttest analysis of 20 children with autism spectrum disorder who received 16 weeks of pivotal response treatment. The paper reports that pretreatment fMRI responses to biological versus scrambled motion predicted the change in parent-reported Social Responsiveness Scale (SRS) total raw score, using mass univariate GLM and leave-one-subject-out kernel ridge regression. Two canonical sources were cached and hashed: the PMC JATS XML for PMC5314125 (SHA-256 `35cac667f3f250071240d7713d98cc7eb11e15609cbc42f33a0369b01cf783bf`) and the ClinicalTrials.gov record for NCT01908686 (SHA-256 `b2333a0ba031e4d9525f20542e2123e7ae7f8916db85d8ecfbd9352683fc8723`).

The registry record lists the primary outcome as the SRS total score at 16 weeks, which matches the paper. The registry record also lists an ACTUAL enrollment of 40 and a CROSSOVER intervention model, while the paper analyzes 20 participants in a pretest-posttest design with an 11-participant waitlist subgroup. This difference is recorded here and was not counted as a check. The registry also lists a study start of 2012-05 and a first submission date of 2013-07-22; the paper gives no registration date.

Value provenance in this report: printed values are quoted from the JATS XML or the registry JSON. Derived values were computed in this audit from printed values alone, using the formulas named in each paragraph. No value was read off a figure image.

## Audited Claims & Verbatim Quotes

Six printed statistics were checked. Each is quoted from the cached JATS XML through `desk.py quote`.

- Table 1 gives the sample composition as `Gender, male (0=f, 1=m) 0.65 (0.49)` and `Handedness, right (1=right, 0=ambi., -1=left) 0.70 (0.66)`. The table footnote states `gender=7 f/13 m; handedness=16 right/2 ambi./2 left`.
- The pre-post comparison is reported as `t (19)=-3.86, P =0.001 (two-tailed)`, with `Δ=-14.80, s.d. of Δ=17.14` and `95% confidence interval of Δ=[-22.82, -6.78]`.
- The waitlist comparison is reported as `t (10)=-1.47, P =0.17 (two-sided)`, with `Δ=-7.00, s.d. of Δ=15.79`.
- The pretest-posttest correlation with baseline SRS is reported as `r (18)=-0.35, P =0.13`.
- The Table 2 network row is reported as `r =0.85, P <0.0001; R 2 =0.72, P =0.0001; nMSE =1.33, P <0.0001`.

## Deterministic Forensic Verification

All checks were run as `grimmer`, `nhst`, or `regression_consistency` with the parameters in `proof.json`. Each verdict is REPRODUCED_CLEAN.

1. Gender descriptive (`grimmer`, n=20, mean 0.65, SD 0.49). The printed mean and footnote count (13 male of 20) give a sum of 13, which is the only integer sum in the 0.645 to 0.655 mean interval. For a 0/1 variable with 13 ones the sample SD is 0.4894 (derived), which rounds to the printed 0.49.
2. Handedness descriptive (`grimmer`, n=20, mean 0.70, SD 0.66, coded -1/0/1). The footnote counts 16 right, 2 ambidextrous, and 2 left. These give a sum of 14 (derived), which is the only integer sum in the 0.695 to 0.705 mean interval, and a sum of squares of 18. The sample SD is 0.6569 (derived), which rounds to the printed 0.66. The sum of squares consistent with the printed SD interval is exactly 18.
3. Pre-post paired t (`nhst`, t(19) = -3.86, two-tailed, printed P=0.001). Derived t = -14.80 / (17.14 / sqrt(20)) = -3.862. Derived two-tailed p = 0.00105. Across the printed rounding intervals for Δ and s.d. of Δ, t lies between -3.864 and -3.859 and p between 0.001045 and 0.001057. The printed 95% CI is reproduced: half-width 2.093 x 3.832 = 8.02 (derived), giving [-22.82, -6.78].
4. Waitlist paired t (`nhst`, t(10) = -1.47, two-sided, printed P=0.17). Derived t = -7.00 / (15.79 / sqrt(11)) = -1.470, with derived two-sided p = 0.172. Across the printed rounding intervals of the t value, p lies between 0.171 and 0.174. The printed CI [-17.61, 3.61] is reproduced as [-17.61, 3.61] (derived).
5. Pretest correlation (`nhst`, r(18) = -0.35, two-tailed, printed P=0.13). Derived t = -0.35 x sqrt(18) / sqrt(1 - 0.1225) = -1.585, and derived p = 0.130. Across the printed rounding interval for r, p lies between 0.125 and 0.136. The degrees of freedom of 18 are consistent with the 20 participants stated in the text.
6. Table 2 network row (`regression_consistency`, r = 0.85, R-squared = 0.72, n = 20). Derived r squared = 0.7225. Assuming R-squared equals r squared, the printed R-squared of 0.72 is consistent with r between 0.8456 and 0.8514 (derived), which overlaps the printed rounding interval for r.

The permutation P values (50,000 iterations), the nMSE values, the Shapiro-Wilk statistic, and the Table 2 inferior occipital gyrus and whole-brain rows were not counted as checks. For the whole-brain row (r = 0.16, R-squared = 0.02), the derived bound under the same assumption is r between 0.1550 and 0.1581, which is consistent with the printed values but was not counted separately.

Two discrepancies were observed and not counted. First, the printed Cohen's d for the pre-post comparison (0.65) equals the mean difference divided by the pooled SD of the two time points (derived 14.80 / 22.81 = 0.649). Dividing by the SD of the difference scores gives 0.86 (derived). The printed d for the waitlist comparison (0.24) equals the pooled-SD d with the Hedges small-sample correction (derived 0.257 x 0.923 = 0.237). Applying the same correction to the pre-post comparison would give 0.62 (derived), not 0.65. The two effect sizes therefore appear to use different conventions. Second, the registry enrollment (40, ACTUAL, CROSSOVER) differs from the 20 analyzed participants, as described above.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the reported chain from pretreatment BOLD responses, through the four-cluster neuropredictive network and leave-one-subject-out regression, to the predicted and actual change in SRS scores. It does not add a new computed value.

Sensitivity of the reported tests to the printed rounding is small. For the pre-post t, moving the printed Δ across its rounding interval changes t by about 0.005 (derived), which does not change the printed P of 0.001. For the waitlist t, the printed P of 0.17 remains correct across the full rounding interval (derived p 0.171 to 0.174). For the pretest correlation, the printed P of 0.13 remains correct across the full rounding interval (derived p 0.125 to 0.136). For the Table 2 network row, a value of r of 0.8456 would be needed for R-squared to round to 0.72 under the assumption used here, and any r between 0.8456 and 0.8514 is consistent. The reported result would not be reproduced with an r below 0.8456 or above 0.8514 under that assumption. Whether the CV R-squared equals r squared was not verified from the data, so this sensitivity bound applies only under the stated assumption.

## Falsification Checks & Alternative Explanations

Each REPRODUCED_CLEAN check carries a methods quote. The descriptive checks cite the Methods participant paragraph, which states 20 children and 7 females and 13 males. The t and correlation checks cite the Methods paragraph defining the outcome as the post-minus-pre change score. These quotes support the degrees of freedom and tailedness used.

Benign explanations for the printed values were considered. Rounding explains the small differences between printed and derived p values in checks 3 to 5. The Cohen's d convention difference could reflect use of different references for the effect-size formula rather than an error in the statistic; the paper cites reference 28 for its d_rm label, which was not retrieved. The registry enrollment difference could reflect screened or excluded participants, or counting conventions for the crossover registry field; the paper states two screened children did not qualify and two others were excluded for missing SRS data, but no registry-to-analysis participant flow was found in the cached sources. The retrospective registration timing (registry start 2012-05, first submission 2013-07-22) is a date fact from the registry and is not a statistical defect. None of these explanations changes a printed statistic that was reproduced here.

## Limitations & Scope of Verdict

The verdict covers only the six printed statistics listed above, checked for arithmetic consistency with the printed sample sizes and rounding. No raw fMRI, SRS, or treatment data were available in the cache, so the cross-validated predictions, permutation P values, nMSE values, and the Table 2 inferior occipital gyrus and whole-brain rows were not recomputed. The Shapiro-Wilk statistic was not recomputed. The Table 1 descriptive means and SDs were checked only for internal consistency with the footnote counts.

The verdict does not assess the design, causal inference, sample adequacy, masking, or the appropriateness of the cross-validation scheme. The registry comparison was not reconciled with the paper's participant flow, and the enrollment and design differences remain open for a domain reviewer. This report describes what was computed and does not characterize the authors or the study beyond the printed numbers.

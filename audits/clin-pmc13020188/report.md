# Audit Report: DLPFC rTMS is more effective than sham or orbitofrontal stimulation for smoking cessation and alters frontal brain activity

- Work ID: `clin-pmc13020188`
- Track: `applied-econ` (scaffold track; the paper is a randomized clinical trial)
- DOI: `10.1016/j.jpsychires.2026.02.053`
- PMCID: `PMC13020188` (NIH author manuscript)
- Journal: Journal of Psychiatric Research
- Trial registration printed in the article: NCT04903028

## Target Work & Canonical Source Anchors

The canonical source is the PMC author-manuscript JATS XML for PMC13020188. The article reports a double-blind, sham-controlled randomized trial of personalized, fMRI-guided, electric-field-dosed repetitive transcranial magnetic stimulation (rTMS) for treatment-seeking adults with tobacco use disorder. Forty-six people were randomized to sham, 10 Hz rTMS over the left dorsolateral prefrontal cortex (DLPFC), or 1 Hz rTMS over the left medial orbitofrontal cortex (mOFC). Thirty-five completed 15 sessions and both fMRI scans, with 9, 12, and 14 completers in the three groups (printed in Table 1). The primary outcome is the reduction in cigarettes per day (CPD).

The precheck reported one table, four figures, one supplement (not retrieved), one trial registration identifier, and no retracted references. The citation-integrity lookup was not completed in the cached run. The SHA-256 of the source is recorded in the cached source snapshot. Every value used here is either printed in the article or derived from printed values. No value was read off a figure image, although Figures 2 and 4 are discussed where their legends repeat numbers from the text.

## Audited Claims & Verbatim Quotes

The audited claims are the omnibus and follow-up F-tests for CPD (Section 3.3), the time effect on CPD, the QSU-B craving test, the paired t-tests for the cue-craving and resisting-urge regions of interest (Section 3.4.2), the baseline comparison in Table 1, and the partial eta-squared of 0.135 reported with the primary F-test. The abstract repeats the primary contrast (10 Hz DLPFC reduction of 11.14 cigarettes against 4.92 for 1 Hz mOFC and 6.43 for sham) and the partial eta-squared.

Verbatim anchors were confirmed with the quote tool. They are the primary F-statistic sentence, the time-effect F-statistic, the QSU-B F-statistic, the three paired t-test sentences, the Table 1 age row, and the statement that mixed models for repeated measures were used. The Methods state that the analysis used SPSS with a two-tailed alpha of 0.05 and that baseline differences used one-way ANOVA or chi-square tests.

## Deterministic Forensic Verification

Seven registered checks were run, all using the F-test or two-sided t-test kernel. Six use printed statistics and degrees of freedom. One uses a one-way ANOVA recomputed from the printed Table 1 means, standard deviations, and group sizes.

Check chk-1 recomputes the primary omnibus F-test, F(2,623) = 48.65, printed as p < 0.0001. The recomputed p-value is below 0.0001 (derived). The printed partial eta-squared of 0.135 equals 2 x 48.65 divided by (2 x 48.65 + 623), which is 0.1351 (derived). Check chk-2 recomputes the treatment-time F-test, F(18,623) = 1.96, printed as p = 0.01; the recomputed p is 0.0101 (derived). Check chk-3 recomputes the QSU-B F-test, F(2,157) = 4.49, printed as p = 0.013; the recomputed p is 0.0127 (derived). All three are REPRODUCED_CLEAN.

Check chk-4 recomputes the paired t-test for the 10 Hz cue-craving mOFC region, t = 2.34, printed as p < 0.05. Assuming the 12 completers in the 10 Hz group (Table 1), df = 11 and the two-sided p is 0.039 (derived). Check chk-5 recomputes t = -5.33 for the DLPFC resisting-urge region, printed as p < 0.001, with df = 11. The two-sided p is 0.00024 (derived). Check chk-6 recomputes t = 1.69 for the 1 Hz cue-craving mOFC region, printed as p = 0.11, with df = 13 (14 completers). The two-sided p is 0.115 (derived), which rounds to the printed 0.11.

Check chk-7 recomputes the baseline age comparison in Table 1 with a one-way ANOVA from the printed means and standard deviations (46.7 plus or minus 12.3, 55.1 plus or minus 8.9, 52.6 plus or minus 9.5, with group sizes 9, 12, and 14). This gives F(2,32) = 1.834 and p = 0.176 (derived). Across rounding of the means and standard deviations by plus or minus 0.05, F lies between 1.77 and 1.90 and p between 0.166 and 0.187 (derived). The printed label "Ns" is consistent with this.

Several printed values do not reconcile with the stated sample sizes or with each other. They are listed here as discrepancies and are not counted as check failures.

The sham cue-craving region reports t = -0.64 with p = 0.53. With df = 8 (nine sham completers) the two-sided p is 0.540 (derived), with rounding range 0.537 to 0.543 (derived). The printed 0.53 sits just outside that range.

The sham resisting-urge region reports t = -0.64 with p = -0.22. A p-value cannot be negative, and the same t-value appears in the cue-craving row with a different p-value. The value is most likely a transcription error, but it is a printed impossibility and is flagged for review.

The correlation between CPD reduction and change in mOFC activity in the 10 Hz group is reported as r = -0.81 with p < 0.001. With 12 pairs (df = 10) the two-sided p is 0.0014 (derived), and a p below 0.001 requires at least 13 pairs (derived; p = 0.00079 at n = 13). The outlier-removed value of r = -0.47 with p = 0.14 matches 11 pairs (derived p = 0.145), which supports 12 pairs in the full sample. The stated p-value therefore does not match the sample size the text implies.

The text reports the sham reduction as 36 percent of baseline CPD. Using the printed baseline mean of 17.6 (Table 1) and the printed sham reduction of 6.43, the proportion is 36.5 percent (derived), which would round to 37 percent. The 10 Hz value (49.96 percent, printed as about 50) and the mOFC value (31.95 percent, printed as 32) match. These proportions use Table 1 baseline means rather than the model-based baseline, so they are approximate.

The time-treatment test reported in the Results (F(18,623) = 1.96) differs from the one in the Figure 2 legend (F(29,623) = 2.23, p = 0.003). The Figure 2 legend also gives sham CO change as -3.45 with SE 0.86, while the Results give +3.45 with SE 1.94. The legend gives the 1 Hz CO change as 0.76 with SE 0.676, while the Results give -0.75 with SE 1.5. The CO model df are 480 in the Results and 490 in the legend (F(2,480) = 18.3 versus F(2,490) = 19.1). The session test is F(14,480) = 1.49 in the Results and F(14,493) = 1.54 in the legend. These differences do not change the reported direction of the CO comparisons, but they indicate that the figure and text were not generated from one analysis.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows how the printed statistics feed the recomputed p-values and the partial eta-squared, and where values do not reconcile. Sensitivity to the assumed sample sizes is the main issue. The paired t-test checks assume 12, 9, and 14 completers in the three groups, as printed in Table 1. If the regions of interest used a different number of participants, the df would change. For the 10 Hz mOFC cue region, the recomputed p-value would move from 0.039 at df = 11 to 0.047 at df = 8 (derived), which still falls below 0.05, so the printed claim is not sensitive to a df change of that size. The checks otherwise depend on the assumption that the fMRI completers match the Table 1 counts. The paper does not state the fMRI sample size for each region.

The correlation discrepancy is sensitive in the same way. At 12 pairs the printed p < 0.001 cannot be reproduced (p = 0.0014, derived). At 13 pairs it would be reproduced (p = 0.00079, derived). No sample size in the printed text gives 13 pairs for the 10 Hz group.

Under rounding of the printed statistics, none of the seven registered checks changes its verdict.

## Falsification Checks & Alternative Explanations

The principal alternative for the t-test checks is that the fMRI analyses used a different sample from the 12, 9, and 14 completers printed in Table 1. The fMRI analysis population is not stated. If the sample differed, the df and p-values would differ, and the checks as run would not apply. The consistency of chk-4 through chk-6 with the printed p-values under the Table 1 counts is evidence that the printed counts were used, but it is not proof.

For the F-tests, the alternative is that the mixed model used a different denominator df approximation, such as Satterthwaite or Greenhouse-Geisser, that the paper does not state. The methods mention Greenhouse-Geisser corrections when appropriate. The printed df of 623 cannot be reconciled with a simple count of observations from the printed information, so the exact model df cannot be checked. The recomputed p-values match the printed values under the printed df, which indicates that the printed F and df are internally consistent.

For the correlation discrepancy, an alternative is that the correlation was computed on pooled data across groups or on more observations than the 12 completers. That would make p < 0.001 reachable, but the paper does not say so.

The negative p-value is most plausibly a transcription error. It is flagged rather than classified, because a rounding or typographical explanation cannot be confirmed from the document alone.

The Cohen's d values (2.87 and 3.82) cannot be recomputed from printed quantities. A construction that treats the printed SEs as SDs scaled by the square root of the group size approximately reproduces 2.87, but that is an assumed construction and is not counted.

No falsification check produced an impossibility that the sample assumptions could not explain, except for the negative p-value, which is a printed impossibility of a transcription kind. The overall verdict is therefore REPRODUCED_CLEAN for the registered checks, with the discrepancies listed above for review.

## Limitations & Scope of Verdict

The verdict covers the printed F-tests and t-tests in Sections 3.3 and 3.4.2, the Table 1 baseline age comparison recomputed from summary statistics, and the internal consistency of the printed partial eta-squared. It does not reproduce the trial, the randomization, the blinding results, the MMRM models, the whole-brain fMRI analysis, the abstinence results, or the registry entry NCT04903028. The registry was not queried in this run.

The primary analysis population is ambiguous. The Figure 1 legend describes completer cases, the Methods describe a missing-at-random likelihood-based analysis, and the abstract reports 35 completers. The F-test df of 623 depend on which population was used, and the checks here do not resolve that. The sample is small (9 to 14 per group), so the trial's statistical power is limited, as the paper itself notes. The verdict does not evaluate clinical efficacy or the causal interpretation of the brain-behaviour correlations.

The discrepancies between the Results text and the figure legends (time-effect test, CO change signs and standard errors, and CO and session df) are listed in the verification section and are not resolved by this audit. Several of them are typographical in appearance, and their significance for the conclusions is for the reviewer to judge.

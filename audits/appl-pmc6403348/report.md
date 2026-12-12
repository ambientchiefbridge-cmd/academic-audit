# Audit Report: Hippocampal pattern separation supports reinforcement learning.

- Work ID: `appl-pmc6403348`
- Track: `applied-econ`
- DOI: `10.1038/s41467-019-08998-1`
- PMCID: `PMC6403348`
- Journal: Nature communications

## Target Work & Canonical Source Anchors

- `pmc_pmc6403348` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6403348&retmode=xml` (SHA-256: `c5657bcceb0f67bcc786248511cc27da32d803025a2e960e5b1ad2482bcbff60`)

The target is Ballard, Wagner and McClure (2019), 'Hippocampal pattern separation supports reinforcement learning', Nature Communications, DOI 10.1038/s41467-019-08998-1. The canonical source is the PMC JATS XML recorded above. The printed study reports 40 consenting subjects, 8 excluded from analyses for the reasons listed in the text, and 32 subjects in the analysis cohort. Because of a lost behavioral record for one subject, the text states that all behavioral analyses used 31 subjects. Figure images were not digitized for this audit. Every value in this report is either printed in the source text, derived by the deterministic kernel from printed values, or derived by the auditor from printed values with scipy.stats.

## Audited Claims & Verbatim Quotes

Three printed statistics that pair a test statistic, degrees of freedom and a p-value in the Results text were counted as checks. Each quote in proof.json was extracted with the desk.py quote tool and is verbatim from the JATS source.

- chk-1 (printed): t(31) = 49.7, p < .001, mixed-effects model with random intercepts for subjects, striatal outcome response.
- chk-2 (printed): t(31) = 4.1, p < .001, t-test of the conjunction prediction error response in the same voxels.
- chk-3 (printed): t(30) = 20, p < .001, correlation test on the mean correlation, Fisher corrected.

Two further printed lines were examined and are described below and in the limitations, but they are not counted as checks: t(31) = 2.49, p = .013 (hippocampal within-stimulus similarity and striatal conjunctive prediction error), and the behavioral F tests printed with df (1,26), for example F(1,26) = 43, p < .001, labeled a repeated measures ANOVA.

## Deterministic Forensic Verification

The nhst kernel recomputes an exact p-value from each printed statistic and its degrees of freedom and compares it with the printed p at the printed precision. For t(31) = 49.7 the recomputed two-tailed p is 3.98e-31. For t(31) = 4.1 it is 0.00028, and the rounding bounds of the statistic (4.05 to 4.15) keep it below .001. For t(30) = 20 it is 6.75e-19. All three agree with the printed bound p < .001, and the kernel returns REPRODUCED_CLEAN for each. The parameters used (test type, statistic, df, tails, p operator and decimal precision) are listed in proof.json. Values in this section are derived by the kernel or by scipy.stats from printed values.

The three counted checks confirm that the printed bounds follow from the printed statistics and df. Because each printed p is a bound well above the recomputed value, these checks test internal consistency of the printed triplets; they do not test the magnitude of the effects.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the path from a printed statistic to a recomputed p-value and a per-check verdict. For the counted checks, no plausible change in df near the 31 or 32 subject design moves any recomputed value above .001, so the clean verdicts are not sensitive to the exact df.

For the uncounted t(31) = 2.49 line, the recomputed two-tailed p is 0.0183 (0.0181 to 0.0186 across the rounding bounds of the statistic). With df 30 it is 0.0185, and the one-tailed value is 0.0092. None reproduces the printed .013, although the decision at the 0.05 level is the same. For the uncounted F(1,26) = 43 line, the recomputed p is 5.94e-07 with df 26 and 2.97e-07 with df 30, so the printed bound holds under either df.

## Falsification Checks & Alternative Explanations

The t(31) = 2.49 line was not counted as a finding because the same sentence states that the result depended on the exclusion of an outlier, the analysis that produced it is not fully specified in the main text, and a transcription slip in either the statistic or the p-value cannot be excluded. The difference does not change the significance decision.

The df of 26 was not counted because it appears consistently across all of the behavioral F tests, including several labeled mixed models, which indicates that the behavioral models were fitted on a consistent sample or with a model-based error df. The main text states 31 behavioral subjects, but the Supplementary Notes, which the text cites for analysis details, are not in the cached XML. An unreported exclusion or a model-based df is therefore a plausible benign explanation. Other printed lines (F(1,26) = 7.9 with p = .008, recomputed 0.0093; t(31) = 3.43 with p = .003, recomputed 0.0017) differ by less than the kernel's drift threshold and were not counted. Two t-tests printed as FDR corrected were not compared with uncorrected values.

## Limitations & Scope of Verdict

The overall verdict is REPRODUCED_CLEAN on three counted checks. It covers only those three printed triplets in the main-text Results of the cached JATS XML. It does not cover the uncounted t(31) = 2.49 line or the behavioral F tests, whose printed values do not fully reproduce as described above; a reader may want the authors' analysis outputs to resolve them. Figure images were not digitized, and the Supplementary Notes were not searched. The audit does not evaluate whether the analysis design is appropriate, whether model assumptions hold, or whether the conclusions follow from the data. Values in this report are printed in the source, derived by the kernel from printed values, or derived by the auditor with scipy.stats from printed values.

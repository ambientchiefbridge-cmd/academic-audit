# Audit Report: Neural mechanisms underpinning the association between visual arts education and creativity.

- Work ID: `educ-pmc12804192`
- Track: `education-policy`
- DOI: `10.1038/s41539-025-00388-1`
- PMCID: `PMC12804192`
- Journal: npj Science of Learning (2025)

## Target Work & Canonical Source Anchors

- `pmc_pmc12804192` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12804192&retmode=xml` (SHA-256: `e7894dd007e42bc789dc17e1754d03d27f684ae20d4348041628566bc1fd3802`)

Teng et al. (2025) report a quasi-experimental functional near-infrared spectroscopy (fNIRS) study comparing design-major university students and non-design peers across four creativity tasks: Product Design (PD), Book Cover Design (CD), the Alternative Uses Task (AUT), and the figural Torrance Test of Creative Thinking (TTCT-figural). The manuscript states that 86 students were recruited and 8 were excluded (one withdrew, two failed task instructions, one had excessive head movement, one had non-expert ratings, and three were left-handed), leaving 78 valid participants (39 design majors and 39 non-design majors). Optimal full propensity score matching (PSM) on gender, IQ, grade, age, and visuospatial working memory capacity yielded an effective sample size (ESS) of 22.09 for the non-design control group and 39 for the design group. The paper was received on 2025-06-19, accepted on 2025-11-25, and published on 2025-12-09 (159 days turnaround).

## Audited Claims & Verbatim Quotes

In the Results subsection "Group difference in brain connectivity" (Section 6, `.//sec[@id='Sec2']`), the paper reports ten weighted independent-samples t-tests comparing neural coupling (NC, Fisher-z-transformed Pearson correlations across 4,278 valid fNIRS channel pairs) between the design and non-design groups, all with reported FDR-corrected p-values `p_corr <= 0.010`:

1. CH3-CH52 (PD thinking phase II, first half): `"difference was observed in NC values for CH3-CH52 (Right frontal pole-Right premotor cortex), t (68.54) = 1.48, p corr = 0.005, Cohen’s d = 0.336."`
2. CH3-CH80 (PD revision phase, first half): `"(Right frontal pole - Right somatosensory association cortex), t (67.77) = 1.75, p corr = 0.009, Cohen’s d = 0.397"`
3. CH35-CH52 (PD revision phase, first half): `"CH35-CH52 (Left primary visual cortex - Right premotor cortex), t (67.77) = 1.75, p corr = 0.005, Cohen’s d = 0.397."`
4. CH71-CH80 (PD revision phase, second half): `"CH71-CH80 (Right V3 - Right somatosensory association cortex), t (73.10) = 1.08, p corr = 0.008, Cohen’s d = 0.244."`
5. CH10-CH61 (CD thinking phase I, second half): `"(Left dorsolateral prefrontal lobe - Right primary motor cortex), t (75.62) = 0.44, p corr = 0.008, Cohen’s d = 0.099, which represents a very small effect and should be interpreted with caution"`
6. CH11-CH88 (CD thinking phase I, second half): `"inferior frontal gyrus - Left somatosensory association cortex), t (75.62) = 0.44, p corr = 0.005, Cohen’s d = 0.099, again reflecting a weak effect size with limited practical significance."`
7. CH32-CH46 (CD thinking phase II, first half): `"secondary visual cortex - Left somatosensory association cortex), t (74.25) = 0.69, p corr = 0.005, Cohen’s d = 0.157."`
8. CH46-CH70 (CD drawing phase, second half): `"CH46-CH70 (Left Somatosensory association cortex - Right V3), t (66.62) = - 0.12, p corr = 0.007, Cohen’s d = -0.027"`
9. CH6-CH62 (CD drawing phase, second half): `"CH6-CH62 (Left frontal pole - Right primary somatosensory Cortex), t (66.62) = - 0.12, p corr = 0.005, Cohen’s d = -0.027."`
10. CH23-CH80 (AUT, second half): `"association cortex - Right somatosensory association cortex), t (75.40) = - 0.09, p corr = 0.010, Cohen’s d = -0.021. Although statistically significant, these three findings will not be a focus"`

Methods (`.//sec[@id='Sec9']`) anchors the testing procedure: `"4278 valid CH combinations remained. Fisher’s z-transformation was then used to convert the NC values (i.e., correlation coefficients). Similar to the analysis of the beta increment, a weighted independent samples t-test was performed for the NC group comparison, followed by correction for multiple comparisons using the FDR method."`

As clean control anchors from the same manuscript, Section 4 behavioral comparisons report TTCT-figural fluency (`t (72) = 3.47, p corr = 0.001, Cohen’s d = 0.79`), TTCT-figural originality (`t (74) = 3.47, p corr = 0.001, Cohen’s d = 0.79`), AUT fluency (`t (76) = 1.98, p corr = 0.051, Cohen’s d = 0.45`), and AUT originality (`t (74) = 0.82, p corr = 0.417, Cohen’s d = 0.19`), while Methods (`.//sec[@id='Sec10']`) discloses generative AI language editing in the Introduction and Discussion.

## Deterministic Forensic Verification

All 16 checks in `proof.json` were executed against the SHA-256-verified JATS XML (`pmc_pmc12804192`). Every one of the ten Section 6 functional-connectivity `nhst` checks returns `DECISION_P_MISMATCH`:

| Check ID | Channel Pair & Stage | Reported `t (df)` | Reported `p_corr` | Exact Two-Tailed `p` | Exact One-Tailed `p` | Verdict |
| --- | --- | --- | --- | --- | --- | --- |
| `nhst_fc_ch3_ch52` | CH3-CH52 (PD Think II-1) | `1.48 (68.54)` | `0.005` | `0.143455` | `0.071728` | `DECISION_P_MISMATCH` |
| `nhst_fc_ch3_ch80` | CH3-CH80 (PD Rev-1) | `1.75 (67.77)` | `0.009` | `0.084645` | `0.042322` | `DECISION_P_MISMATCH` |
| `nhst_fc_ch35_ch52` | CH35-CH52 (PD Rev-1) | `1.75 (67.77)` | `0.005` | `0.084645` | `0.042322` | `DECISION_P_MISMATCH` |
| `nhst_fc_ch71_ch80` | CH71-CH80 (PD Rev-2) | `1.08 (73.10)` | `0.008` | `0.283693` | `0.141846` | `DECISION_P_MISMATCH` |
| `nhst_fc_ch10_ch61` | CH10-CH61 (CD Think I-2) | `0.44 (75.62)` | `0.008` | `0.661192` | `0.330596` | `DECISION_P_MISMATCH` |
| `nhst_fc_ch11_ch88` | CH11-CH88 (CD Think I-2) | `0.44 (75.62)` | `0.005` | `0.661192` | `0.330596` | `DECISION_P_MISMATCH` |
| `nhst_fc_ch32_ch46` | CH32-CH46 (CD Think II-1) | `0.69 (74.25)` | `0.005` | `0.492345` | `0.246173` | `DECISION_P_MISMATCH` |
| `nhst_fc_ch46_ch70` | CH46-CH70 (CD Draw-2) | `-0.12 (66.62)` | `0.007` | `0.904844` | `0.452422` | `DECISION_P_MISMATCH` |
| `nhst_fc_ch6_ch62` | CH6-CH62 (CD Draw-2) | `-0.12 (66.62)` | `0.005` | `0.904844` | `0.452422` | `DECISION_P_MISMATCH` |
| `nhst_fc_ch23_ch80` | CH23-CH80 (AUT-2) | `-0.09 (75.40)` | `0.010` | `0.928526` | `0.464263` | `DECISION_P_MISMATCH` |

In contrast, six control checks in the same paper reproduce cleanly (`REPRODUCED_CLEAN`): TTCT-figural fluency (`t(72) = 3.47`, exact `p = 0.000883` vs. `p_corr = 0.001`), TTCT-figural originality (`t(74) = 3.47`, exact `p = 0.000872` vs. `p_corr = 0.001`), AUT fluency (`t(76) = 1.98`, exact `p = 0.051324` vs. `p_corr = 0.051`), AUT originality (`t(74) = 0.82`, exact `p = 0.414850` vs. `p_corr = 0.417`), the Simonsohn p-curve check across six anchored behavioral tests (`evidential_fragility_behavioral_pcurve`), and the full-text LLM prompt-residue screen (`llm_prompt_residue_clean`).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Under any Benjamini-Hochberg FDR procedure, adjusted p-values are bounded below by the unadjusted raw p-values (`p_corr >= p_raw`). In Section 6, every reported `p_corr` (`0.005` to `0.010`) is strictly smaller than the exact unadjusted two-tailed `p_raw` (`0.084645` to `0.928526`) implied by the published `t` and `df`. To yield an unadjusted two-tailed `p <= 0.05` at `df = 66.62` to `75.62`, `|t|` would need to exceed `1.992` to `1.996`; to yield an unadjusted `p <= 0.01`, `|t|` would need to exceed `2.643` to `2.652`. After FDR adjustment across 4,278 channel pairs, even larger `|t|` values would be required to reach `p_corr <= 0.010` (compare Section 5 activation tests, where `p_corr <= 0.046` corresponds to `|t| >= 3.18`).

A further structural anomaly reinforces that the discrepancy is not a rounding artifact: three pairs of distinct channel combinations within the same task stages report identical `(df, t, Cohen's d)` tuples (`t(67.77) = 1.75, d = 0.397` for CH3-CH80 and CH35-CH52; `t(75.62) = 0.44, d = 0.099` for CH10-CH61 and CH11-CH88; `t(66.62) = -0.12, d = -0.027` for CH46-CH70 and CH6-CH62) alongside differing `p_corr` values (`0.009` vs. `0.005`; `0.008` vs. `0.005`; `0.007` vs. `0.005`). Furthermore, across all ten tests, reported `Cohen's d` matches `t * sqrt(2 / 39)` to three decimal places (`0.336`, `0.397`, `0.244`, `0.099`, `0.157`, `-0.027`, `-0.021`), and the prose explicitly characterizes the small `d` values as weak or minimal effects, confirming that the printed `t` values are not isolated typographical errors relative to the reported effect sizes.

## Falsification Checks & Alternative Explanations

All required falsification checks for `DECISION_P_MISMATCH` (`model_adjustment_checked`, `methods_quote`, `tailedness_verified`) were evaluated:

1. Multiple-comparison adjustment: Methods explicitly specifies FDR correction after weighted independent-samples t-tests across 4,278 channel pairs. Because FDR correction increases or preserves raw p-values, it cannot turn `p_raw >= 0.0846` into `p_corr <= 0.010`.
2. Tailedness: Neither Methods nor Results specifies one-tailed tests, and reported `t` statistics take both positive and negative signs. Even if one-tailed tests had been used, eight of ten tests still yield `p_one >= 0.0717 > 0.05`, and all ten yield `p_one >= 0.0423`, exceeding every reported `p_corr` (`0.005` to `0.010`).
3. Propensity score weighting and Welch df: Fractional degrees of freedom (`66.62` to `75.62`) reflect Welch/Satterthwaite weighted t-tests with total `N = 78` (ESS `22.09` vs. `39`). Exact analytical p-values are computed directly from the reported `t` and `df` in the Student t-distribution, so weighting adjustments are already incorporated into the reported `t` and `df`.
4. Benign visual cross-check: Inspection of Figure 6 raincloud plots shows substantial visual separation between non-design and design medians in several panels (such as CH3-CH52 and CH35-CH52), whereas the text reports `t = 1.48`, `t = 1.75`, `t = 0.44`, and `t = -0.12` paired with matching small `Cohen's d` values and duplicated `(df, t, d)` entries within stages. Without raw participant-level fNIRS coupling matrices, the audit establishes only that the published `(t, df, p_corr)` tuples in Section 6 are mathematically inconsistent and reverse significance decisions.

## Limitations & Scope of Verdict

This audit verified the published JATS XML full text (`pmc_pmc12804192`) and inspected the published Figure 6 image and Supplementary Information tables (`MOESM1`). Participant-level fNIRS time series, weighted coupling matrices, and analysis scripts are not publicly deposited (available only upon request to the corresponding author), so raw microdata could not be re-executed. Consequently, the `FINDING_CONFIRMED` verdict is strictly scoped to the ten mathematically incompatible `DECISION_P_MISMATCH` tuples in Section 6; behavioral comparisons in Section 4, activation results in Section 5 (aside from opposite sign conventions between `t` and `Cohen's d`), dynamic network ANOVA/t-test tables in Section 7 and Supplementary Tables 2–10, behavioral p-curve adequacy, and text provenance checks did not exhibit p-value decision flips.

# Audit Report: Gamma frequency entrainment attenuates amyloid load and modifies microglia

- Work ID: `alzh-pmc5656389`
- Track: `alzheimers-neuro`
- DOI: `10.1038/nature20587`
- PMCID: `PMC5656389`
- Journal: Nature

## Target Work & Canonical Source Anchors

- `pmc_pmc5656389` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=5656389&retmode=xml` (SHA-256: `55f68a6619ce4dfbacbc8fb10a50c3463919fd5ec7d10f77589122d4ef907f67`)

Iaccarino et al. (Nature, published 2016-12-07) investigate 40 Hz gamma entrainment in 3-month-old and 6-month-old 5XFAD mice, 5-month-old APP/PS1 mice, 4-month-old TauP301S mice, and 9-month-old wild-type C57Bl/6 mice using hippocampal CA1 optogenetics (`PV-Cre` and `αCamKII-Cre`) and visual 40 Hz light flicker. The study reports ELISA measurements of Aβ1-40 and Aβ1-42 across 27 experimental rows in `Extended Data Table 1` (`table-wrap[@id='T1']`), alongside 13 figures (`F1`–`F9`, `F16`–`F19`). Precheck flagged 0 NHST text mismatches, 0 LLM residue hits, and 9 image subpanel candidate pairs (`s3_figure_scan`). All statistical, tabular, and figure claims were verified directly against the canonical JATS XML (`pmc_pmc5656389`) and cached NCBI figure JPEGs.

## Audited Claims & Verbatim Quotes

1. **Figure 1g (`PV-Cre` hippocampal CA1 Aβ1-42):** The Figure 1 caption reports four EYFP control mice and significant reduction by one-way ANOVA (`* p<0.05`):
> "to EYFP controls (n=8 EYFP, n=7 40 Hz, n=4 8 Hz n=6 random mice). f) As in i for A β 1-42 (n=4 EYFP, n=4 40 Hz, n=3 8 Hz n=3 random mice). g) Relative A β 1-40 levels in CA1 of 5XFAD/αCamKII-Cre mice in"
> "for A β 1-42 (n=3 mice per group). n.s. not significant, * p<0.05, ** p<0.01, *** p<0.001 by one-way ANOVA; circles indicate n, mean+SEM in bar graphs."

In `Extended Data Table 1`, the corresponding raw concentrations are:
> "Optogenetics PV-Cre EYFP 1:2 100.01, 61.598, 65.462, 82.509, 69.023, 70.831, 82.152, 74.314 58.777, 54.546, 30.585 PV-Cre 40 Hz 1:2 46.604, 31.041, 26.639, 55.612, 69.326, 17.711, 3.9951 27.271, 41.950,"

2. **Figure 4c and Methods (`1 hr` visual cortex light flicker):** The Figure 4c caption specifies a seven-arm one-way ANOVA (`** p<0.01` between Dark and 40 Hz for both Aβ1-40 and Aβ1-42), and the Statistics subsection specifies Tukey post-hoc testing:
> "exposed to dark, light, 40 Hz, 20 Hz, 80 Hz, 40 Hz with picrotoxin (PTX), and random conditions (n=12 dark; n=6 light, 40 Hz, 20 Hz, 80 Hz flicker and PTX; n=4 random mice; one-way ANOVA)."
> "normally distributed data consisting of three or more groups was analyzed by one-way ANOVA followed by Tukey's multiple comparisons test."

The Results text and `Extended Data Table 1` report:
> "One hour after 1 hr of 40 Hz flicker, we observed that A β 1-40 levels in VC were reduced by 57.96% and A β 1-42 levels by 57.97% compared to dark controls (as measured by A β ELISA, Fig. 4c"
> "VC 1:2 343.8, 245.3, 210.6, 343.8, 588.4, 394.9, 123.3, 336.3, 328.2, 579.1, 420.0, 339.2 449.5, 320.7, 275.2, 449.5, 769.2, 516.2, 449.4, 320.6, 275.2, 449.4, 769.1, 516.1"
> "40 Hz 1 hr VC 1:2 146.4, 143.6, 104.9, 99.6, 179.7, 219.8 191.4, 187.7, 137.2, 130.2, 234.9, 287.3"

3. **Extended Data Figure 6a (`APP/PS1` visual cortex):** The Results text states:
> "40 Hz flicker in APP/PS1 mice, another well-validated AD model, 26 and found significantly reduced A β 1-40 , by 20.80%, and a non-significant trend of reduced A β 1-42 by 37.68%( Ext. Data Fig. 6a )."

In `Extended Data Table 1`, `Dark APP/PS1` lists `1050.16, 1085.25, 1522.45, 1153.69, 1750.77` pg/ml (Aβ1-40) and `19.22, 30.68, 28.08, 14.25, 25.30` pg/ml (Aβ1-42), while `40 Hz APP/PS1` lists `512.42, 947.80, 850.45, 793.63` pg/ml (Aβ1-40) and `18.85, 15.58, 18.92, 11.44` pg/ml (Aβ1-42).

## Deterministic Forensic Verification

1. **Plot-geometry and dot-count verification (`fig1g-pv-cre-ab42-plot-geometry`, `PLOT_GEOMETRY_STAT_MISMATCH`):** Normalizing the three `PV-Cre EYFP` Aβ1-42 values (`58.777, 54.546, 30.585`; mean `47.9693` pg/ml) and four `PV-Cre 40 Hz` Aβ1-42 values (`27.271, 41.950, 18.790, 18.262`; mean `26.5683` pg/ml) to `%EYFP` yields `[122.5305, 113.7102, 63.7594]` (mean `100.0`, SEM `18.2995`) and `[56.8509, 87.4517, 39.1709, 38.0702]` (mean `55.3859`, SEM `11.5227`, a `44.61%` reduction matching the text's `44.62%`). Inspection of `nihms886326f16.jpg` confirms 3 plotted circles on the EYFP bar rather than the `n=4` stated in the caption. Furthermore, every standard comparison on these exact values exceeds `p < 0.05`: Student's t-test `p = 0.08149`, Welch's t-test `p = 0.11731`, Mann-Whitney U `p = 0.11429`, and four-group one-way ANOVA Tukey HSD `p = 0.83939` (`F = 3.8910, p = 0.04914` omnibus).

2. **Re-execution sandbox verification (`fig4c-vc-anova-subset-dependence`, `UNDECLARED_SUBSET_DEPENDENCE`):** Executing `repro.py` in an isolated sandbox over SHA-256 verified `PMC5656389_fullText.xml` confirms that the declared seven-arm one-way ANOVA (`N = 46`) with Tukey HSD yields `p = 0.38873` for Dark vs. 40 Hz Aβ1-42 (`F = 3.0690, p = 0.01476` omnibus) and `p = 0.10195` for Aβ1-40 (`F = 4.0684, p = 0.00292` omnibus). Neither passes `p < 0.05`, whereas dropping the five comparator arms (`Light`, `20 Hz`, `80 Hz`, `40 Hz + PTX`, `Random`) to run a two-group Student's t-test (`N = 18`) yields `p = 0.00163` (`Aβ1-42`) and `p = 0.00243` (`Aβ1-40`), reproducing `** (p < 0.01)`.

3. **Additional deterministic `Extended Data Table 1` anomalies (`repro.py`):** In `40 Hz 1 hr VC` (`n = 6`), every paired Aβ1-40 / Aβ1-42 ratio equals `0.7646`–`0.7651` (Pearson `r = 0.9999999, p = 1.69e-14`), and in `Dark 1 hr VC` (`n = 12`), entries 1–6 obey the same `0.765` ratio while Aβ1-42 entries 7–12 (`449.4, 320.6, 275.2, 449.4, 769.1, 516.1`) repeat entries 1–6 (`449.5, 320.7, 275.2, 449.5, 769.2, 516.2`) offset by `-0.1` (`0.0` at entry 3/9) despite independent Aβ1-40 values. Separately, `APP/PS1` Table 1 means (`1312.464` vs. `776.075` pg/ml for Aβ1-40; `23.506` vs. `16.1975` pg/ml for Aβ1-42) yield reductions of `40.87%` (`p = 0.0190`) and `31.09%` (`p = 0.0913`), matching the plotted bar heights in `nihms886326f6.jpg` (`~58.0%` and `~67.9%` of Dark) rather than the text's `20.80%` and `37.68%`.

4. **Clean screens (`table1-terminal-digit-uniformity`, `xml-llm-prompt-residue-screen`, `REPRODUCED_CLEAN`):** Across all 204 multi-decimal ELISA entries in `Extended Data Table 1`, terminal digits conform to a uniform distribution (`chi2 = 10.5098, p = 0.3108`), and the full-text LLM prompt-residue screen returned 0 hits.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For Figure 4c, the counterfactual mechanism is arm-subset restriction: keeping all seven arms (`N = 46`, within-group `df = 39`) inflates the pooled ANOVA error variance via the high-variance `20 Hz` (`SD = 478.1` pg/ml for Aβ1-42) and `80 Hz` (`SD = 292.8` pg/ml) groups, pushing Tukey HSD to `p = 0.38873` (`Aβ1-42`) and `p = 0.10195` (`Aβ1-40`). Dropping the five comparator arms isolates `Dark` (`n = 12`) vs. `40 Hz` (`n = 6`), reducing `p` by two orders of magnitude to `0.00163` (`Aβ1-42`) and `0.00243` (`Aβ1-40`). In addition, because `Dark 1 hr VC` Aβ1-42 duplicates its first six scaled values minus `0.1` and `40 Hz 1 hr VC` Aβ1-42 scales Aβ1-40 by `1 / 0.765`, the two endpoints yield nearly identical reductions (`57.958%` and `57.961%`). For Figure 1g, adding a hypothetical fourth `EYFP` observation at the group mean (`47.9693` pg/ml) would push an unadjusted two-group Student's t-test across `p < 0.05` (`p = 0.04205`, Welch `p = 0.04255`) while leaving the stated one-way ANOVA Tukey HSD at `p = 0.78255`; however, only three values exist in `Extended Data Table 1` and only three circles are plotted in Figure 1g.

## Falsification Checks & Alternative Explanations

We tested alternative statistical procedures that could explain the published stars without arm exclusion:
- **Alternative multiple-comparisons tests for Figure 4c (`Aβ1-42`):** Dunnett's test against Dark gives `p = 0.21125` (`p = 0.04280` for `Aβ1-40`), and uncorrected Fisher's LSD gives `p = 0.04494` (`p = 0.00798` for `Aβ1-40`). None produces `** (p < 0.01)` for `Aβ1-42`.
- **Alternative tests for Figure 1g (`PV-Cre Aβ1-42`):** Unpaired Student's t-test (`p = 0.0815`), Welch's t-test (`p = 0.1173`), Mann-Whitney U (`p = 0.1143`), Dunnett's test (`p = 0.7448`), and Fisher's LSD (`p = 0.4284`) all fail `p < 0.05`.
- **Wild-type cohort normalization (`Extended Data Fig. 6b`):** Although raw `WT` values span two orders of magnitude (`p = 0.3088` unnormalized), splitting `Dark WT` (`5 + 6`) and `40 Hz WT` (`4 + 5`) into two cohorts reproduces both the 11 plotted `Dark` circles and the reported `58.2%` reduction (`58.15%`, `p = 0.0435`), confirming `WT` is clean under batch normalization.
- **Precheck `s3_figure_scan` (`9` hits):** Visual inspection of `nihms886326f4.jpg`, `nihms886326f5.jpg`, `nihms886326f16.jpg`, `nihms886326f18.jpg`, and `nihms886326f19.jpg` confirms all nine algorithmic matches are false positives arising from shared bar-chart axes (`Fig. 1f/g`, `Fig. 1h/i`, `Fig. 3f/h`, `Fig. 4c`) or 1/f power spectral density baselines across recording conditions (`Ext. Data Figs. 4a, 5d`), not duplicated micrographs.

## Limitations & Scope of Verdict

This audit evaluates only the canonical PMC JATS XML full text, `Extended Data Table 1`, and the 13 cached figure JPEGs; raw electrophysiology LFP recordings, RNA-seq FASTQs (GEO `GSE77471`), Western blot raw films, confocal z-stacks, and per-litter animal IDs for non-7-day cohorts were not deposited in the PMC bundle and were not re-executed. Consequently, findings are strictly confined to arithmetic, plot-geometry, and statistical inconsistencies observable within the published data and figures and make no inference regarding author intent.

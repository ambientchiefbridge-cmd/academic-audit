# Audit Report: ml-pmc9447932

## Target Work & Canonical Source Anchors

This audit examines Timothy C. Sheehan and John T. Serences, "Attractive serial dependence overcomes repulsive neuronal adaptation," PLoS Biology 2022;20(9):e3001711 (`DOI: 10.1371/journal.pbio.3001711`, `PMCID: PMC9447932`, `PMID: 36067148`, `OpenAlex: W4294797268`, received `2021-11-11`, accepted `2022-06-14`, published `2022-09-06`, editorial turnaround `215 days`).

One canonical NCBI PMC JATS XML file is pinned by SHA-256 in `source_snapshot.json`:

- Target article (`pmc_pmc9447932`, `PMC9447932`, `316,306 bytes`): SHA-256 `5aa745b7cb9ea97dffbabecec6243c5ff0916680771e77f9c4fb867da0831e6a`, retrieved `2026-12-21T00:24:58Z` (`2026-12-20 18:24:58 CST`).

Author and editor elements were inspected directly in the JATS XML and cross-checked against OpenAlex metadata. Both article authors carry `contrib-type="author"` at University of California San Diego (ROR `0168r3w48`): Timothy C. Sheehan (ORCID `0000-0002-1412-0666`, first and corresponding author) and John T. Serences (ORCID `0000-0002-8551-5147`, last author). Front-matter editorial metadata lists Frank Tong (`contrib-type="editor"`, Academic Editor, Vanderbilt University). Two peer-review decision-letter `<sub-article>` stubs tag Gabriel Gasque (`sub-article[1]`) and Kris Dickson (`sub-article[4]`) with role `Senior Editor` and attribute `contrib-type="author"`; those entries are retained in `work_meta.editors` as PLOS Biology editorial staff from the decision-letter metadata rather than article co-authors. Funding disclosures cite NIMH `T32-MH020002`, NEI `R01-EY025872`, and NIMH `R01-MH087214`, and the competing-interests footnote (`coi001`) states that no competing interests exist.

In `priority_profile.json` (weighted priority score `39.36`), `ml-pmc9447932` carries a `same_author` confirmed link to `psyc-pmc13077717` (Janna W. Wennberg and John T. Serences, Journal of Vision 2026, `DOI: 10.1167/jov.26.4.8`), which documented a `MINOR_NHST_DRIFT` discrepancy (`F(1, 117) = 1.77, p = 0.17` versus exact `0.18597 -> 0.19`, delta `0.01597`, matching an adjacent Experiment 2 statistic). The same discrepancy class (`MINOR_NHST_DRIFT`) recurs here for a single V3 fMRI decoding statistic. Supplementary inspection also examined three saved analysis notebooks from the authors' public Open Science Framework repository (`https://osf.io/e5xw8/?view_only=e7c1da85aa684cc8830aec8d74afdcb4`): `fMRI_mainAnalysis.ipynb` (`1,266,161 bytes`, SHA-256 `9ea5bc789fb3bf5765aafbad20d1fe8f218d3fd8ccf054ac9333ce262fdde639`), `Behavior_mainAnalysis.ipynb` (`458,888 bytes`, SHA-256 `477e87dec685907fdc7fdcd5268da60add2209bc93fbbfae18ddee72e582843e`), and `fMRI_AnalyzeModeling.ipynb` (`1,147,297 bytes`, SHA-256 `498521f7711dbd511cf8245f4b30f1adc43c55b7b14bd551b0e79d92138407b7`). Those notebooks were parsed strictly as static JSON text without executing notebook code and are not committed to this repository.

## Audited Claims & Verbatim Quotes

Six checks spanning five distinct statistical statements in `PMC9447932_fullText.xml` are anchored verbatim in `proof.json`:

- Checks 1 and 2 (`c1_v3_bias_nhst_2tailed` and `c2_v3_bias_nhst_1tailed`, `/pmc-articleset/article/body/sec[2]/sec[2]/p[5]`): the V3 repulsive neural bias sentence reads `"(amplitude = −14.5° ± 2.9°, t (5) = −3.56, p = 0.0029; FWHM = 52.2° ± 2.94°"`.
- Check 3 (`c3_fmri_dog_1tailed_clean`, `/pmc-articleset/article/body/sec[2]/sec[2]/p[1]`): the fMRI cohort behavioral bias test reads `"amplitude = 3.50° ± 0.27°, t (5) = 11.93, p = 0.00004"`.
- Check 4 (`c4_beh_prec_1tailed_clean`, `/pmc-articleset/article/body/sec[2]/sec[1]/p[4]`): the behavioral precision test reads `"t (46) = −3.72, p = 0.0003, paired 1-tailed t test"`.
- Check 5 (`c5_enc_fit_2tailed_clean`, `/pmc-articleset/article/body/sec[2]/sec[4]/p[3]`): the encoding model fit test reads `"variance in decoding errors as a function of Δθ ( t (5) = 7.5, p = 0.0007)"`.
- Check 6 (`c6_model_baware_var_1tailed_clean`, `/pmc-articleset/article/body/sec[2]/sec[4]/p[5]`): the Bayes-aware decoder variance test reads `"Bayes-aware t (5) = 1.90, p = 0.058"`.

## Deterministic Forensic Verification

Running `tools/forensics/stat_consistency.py` (`verify_nhst`) against `PMC9447932_fullText.xml` confirms one non-rounding NHST discrepancy under both two-tailed and one-tailed specifications, paired with four reproducing controls:

- Check 1 (`c1_v3_bias_nhst_2tailed`): under the default two-tailed evaluation for an unannotated t-test, `t(5) = -3.56` produces exact `p = 0.01621456`, exceeding printed `p = 0.0029` by `0.01331456`. Because both values remain below `alpha = 0.05` (`decision_flip = false`), the kernel assigns `MINOR_NHST_DRIFT`.
- Check 2 (`c2_v3_bias_nhst_1tailed`): evaluating the same statistic as a one-tailed test (`tails = 1`, matching the authors' notebook code `this_p = this_t[1]/2`) yields exact `p = 0.00810728`, exceeding printed `p = 0.0029` by `0.00520728` (above the `0.005` kernel threshold, `decision_flip = false`), again yielding `MINOR_NHST_DRIFT`.
- Check 3 (`c3_fmri_dog_1tailed_clean`): one-tailed `t(5) = 11.93` gives `p = 0.00003647`, rounding to `0.00004` (`REPRODUCED_CLEAN`).
- Check 4 (`c4_beh_prec_1tailed_clean`): one-tailed `t(46) = -3.72` gives `p = 0.00027026`, rounding to `0.0003` (`REPRODUCED_CLEAN`).
- Check 5 (`c5_enc_fit_2tailed_clean`): two-tailed `t(5) = 7.5` gives `p = 0.00066625`, rounding to `0.0007` (`REPRODUCED_CLEAN`).
- Check 6 (`c6_model_baware_var_1tailed_clean`): one-tailed `t(5) = 1.90` gives `p = 0.05793165`, rounding to `0.058` (`REPRODUCED_CLEAN`).

![V3 versus V3AB row-splice mechanism diagram](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

Rounding propagation cannot explain `t(5) = -3.56, p = 0.0029`. Across the full two-decimal rounding interval `t in [-3.565, -3.555)` at `df = 5`, exact two-sided `p` spans `[0.016129, 0.016301]` and exact one-sided `p` spans `[0.008064, 0.008150]`. Neither interval approaches `0.0029`.

Static inspection of the saved outputs in `fMRI_mainAnalysis.ipynb` identifies the exact source of both numbers. Cell 51 prints V3 DoG amplitude `-14.508997 +/- 2.876224` deg and FWHM `52.222222 +/- 2.937857` deg, matching the published `-14.5° ± 2.9°` and `52.2° ± 2.94°`. Two cells later, Cell 53 runs a one-tailed one-sample t-test (`this_p = this_t[1]/2`) across six visual ROIs and prints: `V1 (6) - T=-5.32 p=0.0016`, `V2 (6) - T=-8.48 p=0.0002`, `V3 (6) - T=-4.60 p=0.0029`, `V3AB (6) - T=-3.56 p=0.0081`, `hV4 (6) - T=-4.06 p=0.0049`, and `IPS0 (6) - T=-5.70 p=0.0012`. The published V3 parenthetical therefore pairs the V3 row's p-value (`0.0029`, corresponding to `T = -4.60`, exact one-tailed `p = 0.002920`) with the immediately adjacent V3AB row's t-statistic (`T = -3.56`, exact one-tailed `p = 0.008107`). Note that this adjacent-row transcription pattern mirrors the prior `psyc-pmc13077717` finding (`F(1, 117) = 1.77, p = 0.17` printed next to Experiment 2's `F(1, 39) = 1.91, p = 0.17`) on a paper sharing last author John T. Serences.

## Falsification Checks & Alternative Explanations

All 20 NHST precheck candidates and five additional figure-caption tests were evaluated for rounding intervals, tailedness, and alternative degrees of freedom before issuing a verdict:

1. One-tailed reporting convention: 13 flagged or marginal tests resolve cleanly under `tails = 1`, directly matching the notebook code (`this_p = this_t[1]/2`) and explicit prose annotations. Examples include `t(5) = 3.41, p = 0.01` (`0.00952`), `t(5) = 2.25, p = 0.037` (`0.03714`, confirmed in `fMRI_AnalyzeModeling.ipynb` Cell 48 as `T(5)=-2.25 p=0.037098`), `t(5) = 1.90, p = 0.058` (`0.05793`, Cell 48 `T(5)=-1.90 p=0.058243`), `t(5) = 5.43, p = 0.001` (`0.00144`, Cell 48 `T(5)=-5.43 p=0.001431`), and `S3 Fig` `t(5) = -1.55, p = 0.09` (`0.09092`). Note that Cell 48 also shows `t(5) = 3.93, p = 0.005512`, truncated rather than rounded to `0.005`.
2. One-decimal t-statistic rounding intervals: precheck flagged `t(46) = 0.9, p = 0.39` as `MINOR_NHST_DRIFT` (`0.37281` at point value `0.90`). Over `[0.85, 0.95)`, exact two-sided `p` spans `[0.34708, 0.39973]`, which contains `0.39`. Similarly, `t(22) = 2.4, p = 0.02` spans `[0.02271, 0.02816]` two-sided and `[0.01135, 0.01408]` one-sided (marginal truncation/rounding rather than a clear error).
3. Supplementary figure df check: `S2 Fig` prints `t(24) = 3.14, p = 0.0023` and `t(24) = -3.54, p = 0.0009`. At `df = 24`, one-tailed exact values are `0.00222` and `0.00083`, both within `0.0001` of printed values; at `df = 23` (matching `t(23) = 9.4` in the same caption), they equal `0.00230` and `0.00087`, rounding identically to `0.0023` and `0.0009`.
4. Unreconciled rounding candidate: `S2 Fig` prints `t(45) = -2.5, p = 0.012` (two-sided interval `[0.01425, 0.01824]`, delta `0.00413`, below the `0.005` `MINOR_NHST_DRIFT` cutoff). Because `Behavior_mainAnalysis.ipynb` did not contain saved output for that specific `S2 Fig` panel, no finding code is issued for it.
5. Peer-review history and errata: all six `<sub-article>` decision letters and author responses in the XML were searched for `-3.56`, `0.0029`, and `14.5`, returning zero hits, and OpenAlex confirms `is_retracted = false`.

## Limitations & Scope of Verdict

This audit confirms a single non-flipping discrepancy (`MINOR_NHST_DRIFT`) for the published V3 repulsive neural bias tuple `t(5) = -3.56, p = 0.0029`, verified under both two-tailed and one-tailed evaluations and traced to adjacent-row transcription between V3 (`T = -4.60, p = 0.0029`) and V3AB (`T = -3.56, p = 0.0081`) in `fMRI_mainAnalysis.ipynb` Cell 53. This finding does not alter any `alpha = 0.05` inference, because both V3 (`p = 0.0029`) and V3AB (`p = 0.0081`) show negative bias below `0.05` (and even two-tailed `p = 0.0162` remains below `0.05`). Raw trial-level fMRI CSVs (`212 MB`) were not downloaded or re-executed, so upstream voxel decoding pipelines and DoG optimization fits were not re-run. All findings reflect observable printed text, static OSF notebook outputs, and analytical Student t evaluations.

## License & AI-Assistance Disclosure

Audit narrative, structured proof JSON, source snapshot, and SVG diagram are dedicated to the public domain under `CC0-1.0`. Verification kernel and CLI scripts are licensed under `Apache-2.0`. This audit bundle was prepared with AI assistance (`antigravity-hourly`) and verified deterministically against SHA-256-pinned NCBI PMC JATS XML and RFC 3161 cryptographic timestamping.

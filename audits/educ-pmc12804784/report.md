# Audit Report: Reading experience reveals shared and idiosyncratic neural patterns during text comprehension.

- Work ID: `educ-pmc12804784`
- Track: `education-policy`
- DOI: `10.1038/s41539-025-00390-7`
- PMCID: `PMC12804784`
- Journal: npj Science of Learning

## Target Work & Canonical Source Anchors

- `pmc_pmc12804784` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12804784&retmode=xml` (SHA-256: `ffc4d2e86e2cd74bf42c216d34bbbb832d147618198431b67bf18ba0751c4333`)

Song et al. (2025) examined how cumulative print exposure and topic-specific reading profiles relate to inter-subject neural similarity during narrative and expository text comprehension. The authors recruited 44 healthy adult native Chinese speakers (32 females, 12 males; stated age range 18 to 24 years, M = 22.18, SD = 1.63) who completed an fMRI reading task involving two narrative and two expository passages, followed by a 24-item multiple-choice comprehension test (6 questions per text) and a novel topicalized Author Recognition Test (tART) spanning 9 genres (90 real authors and 45 foils). Five participants were excluded: three for excessive head motion (maximum framewise displacement above 2 mm), one for comprehension accuracy below 0.667 (fewer than 16 correct items), and one for reporting little reading experience, leaving 39 participants (27 females, 12 males) in the primary analysis.

The canonical manuscript anchor is the PubMed Central JATS XML (`pmc_pmc12804784`), recording receipt on 2025-06-11, acceptance on 2025-11-25, and online publication on 2025-12-12 (167-day review turnaround). In addition to the canonical JATS XML, we inspected the published Supplementary Information PDF (`41539_2025_390_MOESM1_ESM.pdf`) and the public OSF repository (`https://osf.io/7h3y2/`), including `ART_results_target39subs.csv`, `foil.csv`, and the three analysis notebooks (`1-tART.ipynb`, `2-AnnaK Model.ipynb`, and `3-IS-RSA_24Only.ipynb`), to cross-verify sample conservation, scaling conventions, and denominator assumptions.

## Audited Claims & Verbatim Quotes

All audited numerical and metadata claims were anchored verbatim in `pmc_pmc12804784` using `tools/desk.py quote`:

1. **tART vs. self-reported exposure correlation** (`.//sec[@id='Sec2']`):
   > "measured using tART was significantly correlated with participants’ self-reported exposure, Spearman r = 0.744, p < 0.0001, suggesting that the tART could reliably assess their topic-specific reading experience."
2. **Post-reading comprehension vs. print exposure correlation** (`.//sec[@id='Sec4']`):
   > "The comprehension performance did not significantly correlate with print exposure quantity (Spearman rho = -0.109, p = 0.508)."
3. **Overall and median-split tART exposure distributions** (`.//sec[@id='Sec2']`):
   > "on exposure quantity in the tART is 360, with 40 in each of the 9 topics. The participants’ average exposure quantity is 45.844 ( SD = 24.975), ranging from 8 to 106."
   > "research and the potential variability in its impact, we median-split the participants into high-exposure ( M = 65.687, SD = 17.606) and low-exposure groups ( M = 24.958, SD = 9.398) in later analysis according"
   > "overall higher exposure in fiction topics than non-fiction topics, for the entire group ( N = 39, p < 0.001), the high- ( N = 20, p < 0.01) and low- ( N = 19, p < 0.05) exposure group (Fig. 1b )."
4. **Post-reading comprehension accuracy means and SDs** (`.//sec[@id='Sec2']`, `.//sec[@id='Sec8']`):
   > "Participants in the analysis showed acceptable accuracy ( M = 0.873, SD = 0.061). Participants’ performance for expository texts ( M = 0.917, SD = 0.063) was better ( p < 0.001) than that for narrative texts ( M = 0.829, SD = 0.098)."
   > "Six questions were created for each text (24 in total), and participants’ responses were manually scored by the researchers."

## Deterministic Forensic Verification

Nine deterministic kernel checks were executed against `pmc_pmc12804784`, and all nine reproduced cleanly (`overall_verdict`: `REPRODUCED_CLEAN`):

- **`nhst_tart_selfreport_corr` (`nhst`)**: For Spearman `r = 0.744` with `N = 39` (`df1 = 37`), the exact two-tailed t-approximation p-value is `6.0e-8`, consistent with the reported threshold `p < 0.0001`.
- **`nhst_comp_exposure_corr` (`nhst`)**: For Spearman `rho = -0.109` with `N = 39` (`df1 = 37`), the recomputed two-tailed p-value is `0.508914`, matching reported `p = 0.508` within three-decimal rounding and tie-adjustment bounds (`delta = 0.000914`).
- **`subgroup_tart_median_split` (`table_ratio_and_subgroup`, `subgroup_weighted_mean_conservation`)**: Combining the high-exposure (`N = 20`, `M = 65.687`, `SD = 17.606`) and low-exposure (`N = 19`, `M = 24.958`, `SD = 9.398`) groups yields `N = 39`, weighted mean `45.8447` (matching total `M = 45.844` within `0.0007`), and ANOVA pooled SD bounds `[24.9426, 24.9440]`, which lie within the kernel's rounding and 2% tolerance around reported `SD = 24.975`.
- **`grimmer_comp_overall` (`grimmer`)**: With `N = 39` and `items_per_score = 24` (`denom = 936`), integer sum `817` gives exact mean `0.872863` (`0.873`) and `sum_y2 = 17197` gives sample SD (`ddof = 1`) `0.061169` (`0.061`).
- **`grimmer_comp_expository` (`grimmer`)**: With `N = 39` and `items_per_score = 12` (`denom = 468`), integer sum `429` gives exact mean `0.916667` (`0.917`) and `sum_y2 = 4741` gives sample SD (`ddof = 1`) `0.063407` (`0.063`).
- **`grimmer_comp_narrative_ddof0` (`grimmer`)**: With `N = 39` and `items_per_score = 12` (`denom = 468`), integer sum `388` gives exact mean `0.829060` (`0.829`), and `sum_y2 = 3914` gives population SD (`ddof = 0`) `0.097965` (`0.098`). Note also the exact arithmetic identity `(0.917 + 0.829) / 2 = 0.873`.
- **`sprite_comp_overall` (`sprite_milp`)**: Exact MILP verifies that an integer-scored distribution on `[0, 1]` with `N = 39` and `24` items exists reproducing overall `M = 0.873` and `SD = 0.061`.
- **`llm_residue_clean` (`llm_and_reference_forensics`)**: Scanning the full JATS XML outside quotation marks detected `0` conversational AI assistant prompt or refusal artifacts.
- **`review_timeline_clean` (`editorial_and_cartel_forensics`)**: JATS publication dates (`2025-06-11` received, `2025-11-25` accepted, `2025-12-12` published) are chronologically ordered with a `167`-day turnaround.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Two sensitivity probes clarify minor numerical features observed during cross-verification against the OSF microdata (`ART_results_target39subs.csv`) and Python scripts (`1-tART.ipynb`):

1. **Population vs. sample variance (`ddof = 0` vs. `ddof = 1`) for narrative comprehension SD**: Under `sample_sd = true` (`ddof = 1`), the closest feasible 12-item GRIMMER SD at `N = 39` and `M = 0.829` (`sum_y = 388`) is `0.09739`, differing from `0.098` by `0.00061` (`0.00011` outside `[0.0975, 0.0985)`). Because `numpy.std()` defaults to `ddof = 0`—and `1-tART.ipynb` explicitly calls `np.std(foil_rates)` with `ddof = 0` to report Supplementary Fig. 1's foil `M = 0.024, SD = 0.014` (`0.023932, 0.014096`)—testing `sample_sd = false` resolves the narrative SD cleanly (`0.097965` rounds to `0.098`). Overall (`0.061113`) and expository (`0.062589`) SDs also reproduce cleanly under `ddof = 0`.
2. **High-exposure tART subgroup SD transcription**: Recomputing subgroup statistics directly from `ART_results_target39subs.csv` (`N = 39`, median `45.0`) reproduces total `M = 45.8444` and `SD(ddof = 1) = 24.9749`, low-exposure `M = 24.9579` and `SD(ddof = 1) = 9.3980`, and high-exposure `M = 65.6867`, but yields high-exposure `SD(ddof = 1) = 17.6957` (`17.696`) rather than the reported `17.606` (a `0.090` difference, consistent with a single-digit transposition `9` to `0`). This minor discrepancy explains why the paper's stated subgroup SDs yield a pooled ANOVA SD of `24.943` rather than `24.975`, yet leaves all t-tests, median splits, and inferential claims unchanged.

## Falsification Checks & Alternative Explanations

Before classifying any check, benign explanations were systematically tested:
- **Sample-size accounting**: `44 - 3 - 1 - 1 = 39` (and `32 - 5 = 27` females, `12` males) is exact. In `2-AnnaK Model.ipynb` and `3-IS-RSA_24Only.ipynb`, `excluded = [45,34,12,23,2, 39]` omits 6 IDs out of `1..45` because subject ID `45` never appears in `ART_results_target39subs.csv` (maximum ID `44`), leaving the exact 39 retained participants (`[2, 12, 23, 34, 39]` excluded). One retained participant (ID `19`) has recorded age `25` in the CSV (`M = 22.21, SD = 1.70, range = 18-25`) versus the recruited cohort description `18-24` (`M = 22.18, SD = 1.63`), consistent with an age-at-testing boundary or minor range typo rather than sample alteration.
- **Notebook naming and directory references**: `3-IS-RSA_24Only.ipynb` refers to the Friston 24-parameter motion nuisance model described in Methods rather than a 24-subject subset. Cell 56 in that notebook reads `PairedISCs_motor24Only/` for the low-exposure non-fiction narrative cell, which produced zero significant ROIs and did not alter the positive findings.
- **Tailedness and FDR correction**: Both Spearman correlations match standard two-tailed p-values; tART vs. self-report (`p = 6.0e-8`) remains invariant under one- or two-tailed evaluation, and comprehension vs. print exposure (`p = 0.5089`) remains non-significant. Benjamini-Yekutieli FDR (`method='fdr_by'`) in `2-AnnaK Model.ipynb` and `3-IS-RSA_24Only.ipynb` matches the manuscript's reported correction for the significant narrative and expository findings.

## Limitations & Scope of Verdict

This audit verifies the canonical JATS XML text, reported summary statistics, correlation tests, comprehension score granularity, editorial timeline, and deposited tART microdata and code notebooks (`https://osf.io/7h3y2/`). Two boundaries govern the scope of this clean reproduction verdict. First, raw fMRI BOLD time series and pairwise neural ISC matrices (`PairedISCs.zip`, `BOLD_ROIs.zip`) were not re-executed inside the sandbox, so voxel-level fMRIPrep smoothing, Schaefer-400 ROI extraction, and the exact 153-ROI Spearman/FDR p-values are accepted as executed in the authors' deposited Jupyter outputs rather than recomputed from raw NIfTI files. Second, as a methodological observation outside arithmetic consistency, the deposited `2-AnnaK Model.ipynb` and `3-IS-RSA_24Only.ipynb` scripts compute parametric `scipy.stats.spearmanr` p-values over vectorized pairwise distance triangles (`741` dyads across `39` participants; `190` dyads across `20` high-exposure participants) with permutation-test helpers commented out; because pairwise similarity matrices violate observation independence, parametric p-values can be anti-conservative relative to subject-level Mantel or row-column permutation tests, even though the paper accurately reports the analytical procedure it used.

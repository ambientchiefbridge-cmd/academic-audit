# Audit Report: Why Most Published Research Findings Are False

- Work ID: `clin-pmc1182327`
- Track: `clinical-trials`
- DOI: `10.1371/journal.pmed.0020124`
- PMCID: `PMC1182327`
- Journal: PLoS Medicine

## Target Work & Canonical Source Anchors

- `pmc_pmc1182327` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=1182327&retmode=xml` (SHA-256: `63ab0714b2cf19322cbaddcce0435294bdaeb177cf711be4c95c10e32fa5c196`)
- `pmc_s3_fig1` (`public_url_blob`): `https://pmc-oa-opendata.s3.amazonaws.com/PMC1182327.2/pmed.0020124.g001.jpg` (SHA-256: `864e0d4ea39cbaf434d6d468e87784553a1f692bd82351bedbdf675a51eee4a0`)

This theoretical methodology essay by John P. A. Ioannidis (published online August 30, 2005 in *PLoS Medicine*, 37 references) derives closed-form Bayesian positive predictive value (PPV) expressions across 2x2 contingency tables without bias (Table 1), with reporting or design bias parameter `u` (Table 2), and across `n` independent research teams (Table 3). It illustrates the equations through two multi-panel figures (Figures 1 and 2), nine simulated parameter combinations in Table 4, and a worked genomic association example in Box 1 (`R = 10/100,000 = 10^-4`, power `1 - beta = 0.60`, `alpha = 0.05`). Because the work is a mathematical modeling paper without patient enrollment or clinical trial registries (`nct_ids: []`), forensic verification targets algebraic identities, Table 4 simulation values, Box 1 worked arithmetic, pixel-calibrated curves in Figures 1 and 2, and bibliography DOI integrity.

## Audited Claims & Verbatim Quotes

Under `.//sec[@id='s3']`, the manuscript derives PPV in the presence of bias `u`:

> "In the presence of bias ( Table 2 ), one gets PPV = ([1 - β] R + u β R )/( R + α - β R + u - u α + u β R ), and PPV"

Under the same section, Figure 1 displays these curves across three power panels:

> "Figure 1 PPV (Probability That a Research Finding Is True) as a Function of the Pre-Study Odds for Various Levels of Bias, u Panels correspond to power of 0.20, 0.50, and 0.80."

In `pmed.0020124.g001.jpg`, the four-color legend specifies blue = `u=0.05`, red = `u=0.20`, green = `u=0.50`, and orange = `u=0.80`.

Under `.//sec[@id='s4']`, the multi-team PPV formula is stated as:

> "For n independent studies of equal power, the 2 × 2 table is shown in Table 3 : PPV = R (1 - β n )/( R + 1 - [1 - α] n - R β n )"

In `.//sec[@id='s5']` (Box 1, `1 - beta = 0.60`, `R = 10^-4`, `alpha = 0.05`), the paper states for single-study baseline (`12 x 10^-4`), bias `u = 0.10` (`4.4 x 10^-4`), and `n = 10` teams without bias:

> "when ten independent research teams perform similar experiments around the world, if one of them finds a formally statistically significant association, the probability that the research finding is true is only 1.5 × 10 -4 , hardly any higher than the probability we had before any of this extensive research"

Under `.//table-wrap[@id='pmed-0020124-t004']`, Table 4 notes:

> "The estimated PPVs (positive predictive values) are derived assuming a = 0.05 for a single study."

## Deterministic Forensic Verification

Pixel calibration of Figure 1 (`pmed.0020124.g001.jpg`, 416 x 929 px) in `fig1_legend_curve_shift` (`plot_geometry`, `bar_label_pixel_ratio`, `PLOT_GEOMETRY_STAT_MISMATCH`) establishes a linear Panel A (`power = 0.80`) y-axis spanning `y = 219 px` (`0%`) to `y = 50 px` (`100%`, `1.69 px` per percentage point), verified against tick marks at `20%` (`185 px`), `40%` (`151 px`), `60%` (`117.5 px`), and `80%` (`84 px`). At the exact `R = 0.4` x-axis tick (`x = 206 px`), three of the four curves deviate far outside the `4 px` (`2.37%`) tolerance from the paper's bias formula evaluated at the legend-assigned `u` values:

- Blue (`legend: u=0.05`, formula `76.87%`): plotted at `y = 72 px` -> `86.98%` (`+10.11` percentage points).
- Red (`legend: u=0.20`, formula `58.33%`): plotted at `y = 89 px` -> `76.92%` (`+18.59` percentage points).
- Green (`legend: u=0.50`, formula `40.68%`): plotted at `y = 120 px` -> `58.58%` (`+17.90` percentage points, crossing the `50%` threshold).
- Orange (`legend: u=0.80`, formula `32.16%`): plotted at `y = 165 px` -> `31.95%` (`-0.21` percentage points, matching cleanly).

The same one-step curve-to-legend shift appears at `R = 1.0` (`x = 374 px`) in Panel A (`94.1%`, `89.3%`, `77.5%`, `54.4%` vs formula `89.26%`, `77.78%`, `63.16%`, `54.24%`) and across Panels B (`power = 0.50`: `79.9%`, `68.0%`, `49.7%`, `30.8%` at `R = 0.4`) and C (`power = 0.20`).

In `repro_table4_and_box1` (`reexecution_sandbox`, `REPRODUCED_CLEAN`), `repro.py` verified all nine rows of Table 4 against the Table 2 bias formula (`table4_max_abs_diff = 0.004470 <= 0.005`), confirming `0.85, 0.85, 0.41, 0.23, 0.17, 0.20, 0.12, 0.0010, 0.0015` all round accurately. In Box 1, single-study baseline (`1.1986 x 10^-3` vs `12 x 10^-4`) and single-study bias `u = 0.10` (`4.412 x 10^-4` vs `4.4 x 10^-4`) reproduce cleanly, whereas `n = 10` independent teams yields `2.4912 x 10^-4` under the Table 3 formula rather than the reported `1.5 x 10^-4`. Check `llm_prompt_residue_screen` (`REPRODUCED_CLEAN`) and OpenAlex queries across all 30 DOI-bearing references (`is_retracted = false`) confirmed clean manuscript provenance, and Figure 2 (`n = 1, 5, 10, 50`) matched Table 3 (`94.8%, 82.1%, 71.7%, 52.0%` at `R = 1.0, power = 0.80`).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For Figure 1, evaluating the bias formula at `u = 0.00, 0.05, 0.20, 0.80` rather than the legend's `u = 0.05, 0.20, 0.50, 0.80` reproduces the plotted pixel coordinates across all three panels within `0.5` percentage points: at `R = 0.4` (`power = 0.80`), `u = 0.00` gives `86.49%` (plotted `86.98%`), `u = 0.05` gives `76.87%` (plotted `76.92%`), `u = 0.20` gives `58.33%` (plotted `58.58%`), and `u = 0.80` gives `32.16%` (plotted `31.95%`). The plotted series omitted `u = 0.50` and included `u = 0.00` while retaining legend labels starting at `u = 0.05`.

For Box 1 (`n = 10`), the exact Table 3 formula requires `(1 - beta^10) = 1 - 0.40^10 = 0.999895` in the numerator, producing `PPV = 2.491 x 10^-4`. Substituting single-study power `(1 - beta) = 0.60` in place of `(1 - beta^10)` in the numerator yields `R(1 - beta) / (R + 1 - (1 - alpha)^10 - R*beta^10) = 1.4949 x 10^-4`, rounding directly to the printed `1.5 x 10^-4`.

## Falsification Checks & Alternative Explanations

We tested alternative explanations for both findings:

1. **Axis miscalibration in Figure 1**: The orange `u = 0.80` curve calibrates to `31.95%` at `R = 0.4` (formula `32.16%`) and `54.44%` at `R = 1.0` (formula `54.24%`), confirming the y-axis linear transform (`0` to `100%`) is exact and does not shift the remaining three curves.
2. **Alternative `alpha` or `u` definitions**: Changing `alpha` away from `0.05` would shift the `u = 0.80` curve and would not map blue, red, and green simultaneously onto `u = 0.00, 0.05, 0.20` across all three power panels (`0.80, 0.50, 0.20`).
3. **Alternative multi-team conditioning in Box 1**: Conditioning on *exactly one* of ten teams achieving significance yields `10*(0.6)*(0.4^9)*10^-4 / (10*0.05*(0.95^9)) = 4.99 x 10^-7`, and conditioning on a single pre-specified team yields `12 x 10^-4`; neither yields `1.5 x 10^-4`, whereas omitting the `n = 10` exponent on `beta` in the Table 3 numerator reproduces `1.495 x 10^-4` exactly.
4. **Notation quirk in Table 2**: Table 2 Row 1 Column 2 prints `c*alpha + uc(1 - alpha)/(R + 1)` without outer parentheses; the text formula proves `(c*alpha + uc(1 - alpha))/(R + 1)` was intended, so this is treated as minor typography rather than a mathematical discrepancy.

## Limitations & Scope of Verdict

This audit evaluates the published mathematical derivations, tables, Box 1 worked example, reference DOIs, and raster figure images (`pmed.0020124.g001.jpg`, `pmed.0020124.g002.jpg`) from canonical PMC Open Access archives. Original plotting scripts and JATS peer-review history dates (`received_date`, `accepted_date`) are absent from the 2005 XML record, so the production stage at which the Figure 1 legend-to-curve shift occurred cannot be determined from public records. All findings reflect deterministic arithmetic and calibrated pixel measurements without implying any claim about intent.

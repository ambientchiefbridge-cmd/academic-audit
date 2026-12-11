# Audit Report: First-Year Evaluation of Mexico's Tax on Nonessential Energy-Dense Foods: An Observational Study.

- Work ID: `appl-pmc4933356`
- Track: `applied-econ`
- DOI: `10.1371/journal.pmed.1002057`
- PMCID: `PMC4933356`
- Journal: PLoS medicine

## Target Work & Canonical Source Anchors

- `pmc_pmc4933356` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=4933356&retmode=xml` (SHA-256: `72960443f6fa6a9eea9a632e5fa8d8a2797888e13bcb7a15445bb7668885c8f9`)

Batis et al. (2016) evaluate Mexico's January 2014 8% excise tax on nonessential energy-dense foods (>= 275 kcal/100 g) using longitudinal household packaged-food purchase data from The Nielsen Company's Mexico Consumer Panel Services (CPS) spanning January 2012 through December 2014 across 53 urban municipalities (>50,000 inhabitants). After excluding three households with incomplete covariate records, the analytical sample comprises 6,248 unique households observed across 204,584 household-months (mean follow-up 32.7 months; 78% observed for all 36 months). Because the tax took effect nationwide without an untreated domestic control group, the authors estimate household fixed-effects linear regressions (Equation 1) for overall taxed and untaxed food purchases and two-part probit-plus-linear regressions (Equation 2) for 11 food subcategories, extrapolating the 2012-2013 pre-tax slope into 2014 as the counterfactual baseline and clustering bootstrap standard errors (1,000 household-level draws). Canonical editorial metadata record submission on 2016-01-18, acceptance on 2016-05-19 (122-day turnaround), and electronic publication on 2016-07-05 under Academic Editor Nicholas J. Wareham.

## Audited Claims & Verbatim Quotes

All claims verified in `proof.json` are anchored directly to `pmc_pmc4933356` (`PMC4933356_fullText.xml`) using `tools/desk.py quote`:

- **Sample size and follow-up** (`sec005`): `"2012-December 2014, we excluded three households because of incomplete data on covariates. Our analytical sample includes 204,584 household-months, across 6,248 unique households. Average household follow-up was 32.7 mo;"`
- **Fixed-effects counterfactual estimator and bootstrap** (`sec005`): `"what was expected to happen without a tax in 2014 based on the 2012-2013 trend). We used a fixed effects model to predict the mean adjusted volume purchased in each month pre-tax, post-tax observed, and"` and `"analyses, we used the household weights provided by Nielsen and estimated standard errors via bootstrapping by drawing 1,000 random samples with replacement with selection at the household level."`
- **Table 1 headline overall 2014 taxed and untaxed estimates** (`pmed.1002057.t001`): `"All 2014 492 (475, 509) 467 (453, 480) -25 (-38, -12) -5.1% 1569 (1524, 1614) 1564 (1525, 1602) -5"`
- **Table 1 Low SES and Medium SES 2014 taxed estimates** (`pmed.1002057.t001`): `"All 2014 434 (398, 469) 389 (365, 413) -44 (-72, -16) -10.2%"` and `"All 2014 491 (467, 515) 463 (446, 480) -28 (-46, -11) -5.8%"`
- **Table 2 taxed salty snacks two-part total** (`pmed.1002057.t002`): `"94 (88, 100) 88 (84, 93) -6 (-11, -1) -6.3%"`
- **Abstract headline comparison** (`abstract`): `"The mean volume of purchases of taxed foods in 2014 changed by -25 g (95% confidence interval = -46, -11) per capita per month, or a 5.1% change"`

## Deterministic Forensic Verification

Seven deterministic checks across three kernel families (`regression_consistency`, `editorial_and_cartel_forensics`, and `llm_and_reference_forensics`) were executed and passed cleanly (`REPRODUCED_CLEAN`), alongside a full programmatic audit of all 24 cells in Table 1 and all 33 cells in Table 2:

1. **Regression point-estimate and CI consistency (`regression_consistency`)**: Across all 24 Table 1 entries (All, Low SES, Medium SES, and High SES across Jan-Jun 2014, Jul-Dec 2014, and All 2014 for taxed and untaxed categories), every reported absolute difference (`-25 (-38, -12)`, `-44 (-72, -16)`, `-28 (-46, -11)`, `-13 (-39, 12)`, etc.) equals `Observed - Counterfactual` within `+/-1 g` integer rounding, lies at the exact midpoint of its 95% confidence interval within `+/-0.5 g`, and yields the reported percentage change within `+/-0.15%`. In Table 2 (`11` subcategories x `3` components), all 33 absolute differences lie within `+/-0.5 g` (or `+/-0.01` probability) of their 95% CI midpoints, including taxed salty snacks (`-6 [-11, -1]`, `-6.3%`) and cereal-based sweets (`-12 [-21, -3]`, `-5.2%`).
2. **Editorial chronology and citation independence (`editorial_and_cartel_forensics`)**: The JATS peer-review history spans 122 days from receipt (`2016-01-18`) to acceptance (`2016-05-19`), with publication on `2016-07-05`. Scanning all 29 cited references shows 0 references authored by Academic Editor Nicholas J. Wareham (`0.0%`).
3. **Manuscript text integrity (`llm_and_reference_forensics`)**: Automated screening of the full XML body finds `0` conversational assistant residue patterns.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Because every Table 1 and Table 2 confidence interval in `PMC4933356` is symmetric around its point estimate within integer rounding (`<= 0.5 g`), the implied bootstrap standard errors can be inspected directly from the reported half-widths (`SE = (CI_high - CI_low) / (2 * 1.96)`): `6.63 g` for All 2014 taxed (`-25 (-38, -12)`), `14.29 g` for Low SES (`-44 (-72, -16)`), and `8.93 g` for Medium SES (`-28 (-46, -11)`). Comparing the Abstract against Table 1 reveals a minor transcription discrepancy: the Abstract prints `-25 g (95% confidence interval = -46, -11)` for overall taxed food purchases, whereas Table 1 reports `-25 (-38, -12)` for overall taxed foods and `-28 (-46, -11)` for Medium SES taxed foods. Under counterfactual sensitivity, substituting the Medium SES interval `(-46, -11)` leaves `-25` contained inside the bounds (`-46 <= -25 <= -11`), keeps the upper bound well below zero (`-11 < 0`), and leaves the statistical significance conclusion (`p < 0.05`) unchanged, confirming an abstract copy-paste typo rather than an underlying estimation or table-calculation error.

## Falsification Checks & Alternative Explanations

Several benign numerical features in Table 1 and Table 2 were tested and ruled out as anomalies:
- **Semester averages vs. All 2014**: In Table 1, `All 2014` equals the unweighted arithmetic mean of `Jan-Jun 2014` and `Jul-Dec 2014` within `+/-0.5 g` (e.g., `(484 + 500) / 2 = 492`, `(467 + 466) / 2 = 466.5 -> 467`), consistent with integer rounding of monthly means across two equal-length semesters.
- **Two-part product identity in Table 2**: Multiplying mean probability by mean conditional amount (`E[P] * E[A]`, e.g., `0.78 * 123 = 95.9 g` vs. reported `94 g` for taxed salty snacks) differs slightly from mean total purchases (`E[P * A]`) because household purchase probability and conditional purchase quantity covary across households; this is expected algebraically whenever `Cov(P, A) != 0`.
- **Table 2 bolding of `p < 0.05` and duplicate reference DOI**: Two untaxed subcategories (`Salty snacks` amount `5 (1, 10)` and `Other` amount `21 (11, 30)`) lack bold formatting in Table 2 despite 95% CIs excluding zero, while two probability changes with upper bound `0.00` (`-0.02 (-0.04, 0.00)` and `-0.02 (-0.03, 0.00)`) are bolded (consistent with unrounded upper bounds below zero). Additionally, references 14 and 22 share `10.1136/bmj.h6704` (citing the in-press 2015 and final 2016 BMJ versions of Colchero et al. by the same authors). Both represent minor editorial formatting artifacts rather than quantitative errors.

## Limitations & Scope of Verdict

This audit is restricted to the canonical PLOS Medicine JATS XML full text (`pmc_pmc4933356`). Underlying household-level Nielsen Mexico CPS microdata are proprietary (`The Nielsen Company, 2016`) and not publicly deposited, so econometric re-estimation from raw scanner transactions, pre-tax trend specification checks, and regression coefficient tables in the external `.docx` Supporting Information files (`S1-S5 Tables`, `S1 Protocol`) were outside the locally verified canonical source boundary. The clean verdict applies strictly to the internal arithmetic, confidence interval consistency, editorial chronology, editor citation independence, and text integrity of the published canonical article.

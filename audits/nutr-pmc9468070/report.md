# Audit Report: nutr-pmc9468070

## Target Work & Canonical Source Anchors

This audit evaluates Desai et al. (2022), "Cost Effectiveness of Inclisiran in Atherosclerotic Cardiovascular Patients with Elevated Low-Density Lipoprotein Cholesterol Despite Statin Use: A Threshold Analysis," published in American Journal of Cardiovascular Drugs (`DOI: 10.1007/s40256-022-00534-9`, `PMCID: PMC9468070`, `PMID: 35595929`, OpenAlex `https://openalex.org/W4281255296`, `CC BY-NC 4.0`). Primary kernel verification anchors to the canonical NCBI Entrez PMC JATS XML (`PMC9468070_fullText.xml`, `117,163` bytes, SHA-256 `da8c5d64c48a563084470469eff6b1f01eec74e7b40bd0f5e0767cb7ebde7a00`, retrieved `2026-12-11T10:00:30Z` / `2026-12-11 04:00:30 CST`). JATS front matter records acceptance on `2022-03-13`, electronic publication on `2022-05-21`, seven `contrib-type="author"` entries (`Nihar R. Desai`, `Caresse Campbell`, `Batul Electricwala`, corresponding author `Margaret Petrou`, `David Trueman`, `Fionn Woodcock`, and `Joaquim Cristino`), and zero handling editors (`editors: []`).

Live queries against OpenAlex (`is_retracted: false`, `55` citations), Crossref (`update-to: null`, `updated-by: null`, FundRef `10.13039/100008272`), and PubMed (`PMID 35595929`, zero `CommentsCorrections` entries) establish that no erratum, expression of concern, or retraction has been issued for this article. Catalog priority profiling yields `priority_score: 21.33` (`cited_by_count: 41`) with `confirmed_links: []`, `clean_links: []`, and tag `cluster:author(4)`. None of the four related catalog identifiers (`appl-pmc6816180`, `clin-pmc4768882`, `nutr-pmc13279551`, `nutr-pmc6335696`) have prior audit bundles under `audits/`.

## Audited Claims & Verbatim Quotes

Five deterministic checks anchor to verbatim passages in `PMC9468070_fullText.xml`:

1. Table 1, unstable angina year-2 disutility (`//table-wrap[@id='Tab1']//tr[contains(.,'UA') and contains(.,'0.001') and not(contains(.,'2+'))]`): `"UA-year 2 - 0.001 Normal (95% CI - 0.02 to - 0.01)"` (attributed to Bhatt et al. [30]).
2. Table 1, unstable angina year-2+ disutility (`//table-wrap[@id='Tab1']//tr[contains(.,'UA') and contains(.,'2+')]`): `"UA-year 2+ - 0.001 Normal (95% CI - 0.02 to 0.01)"` (directly below the year-2 row).
3. Table 1, standard-of-care treatment distribution (`//table-wrap[@id='Tab1']`): `"Not taking statins 1.9% NA Low-intensity statins 0.1% NA Moderate-intensity statins 1.4% NA High-intensity statins 6.1% NA Not taking ezetimibe Not taking statins 8.9% NA Low-intensity statins 0.6% NA Moderate-intensity statins 17.3% NA High-intensity statins 63.7% NA"`.
4. Table 1, ASCVD subpopulation distribution (`//table-wrap[@id='Tab1']`): `"ACS 0-1 1.9% NA Optum Clinformatics ® Data Mart analysis (data on file) ACS 1-2 1.8% NA ACS stable 1.8% NA IS 0-1 2.7% NA IS 1-2 2.6% NA IS stable 2.6% NA PAD 0-1 9.4% NA PAD 1-2 9.5% NA PAD stable 9.7% NA Other CHD 0-1 19.4% NA Other CHD 1-2 19.3% NA Other CHD stable 19.3% NA"`.
5. Competing interests and funding (`//notes[@id='FPar2']` and `<funding-group>`): `"Caresse Campbell, Batul Electricwala, and Joaquim Cristino are employees of Novartis Pharmaceuticals Corporation, USA, and shareholders of Novartis Pharmaceuticals Corporation stock."`

## Deterministic Forensic Verification

One confirmed regression-CI containment impossibility (`REGRESSION_CI_STAT_IMPOSSIBILITY`) and four clean supporting checks produce an overall verdict of `FINDING_CONFIRMED`:

```
check_id                                  kernel                 verdict                          summary
chk-table1-ua-year2-disutility-ci         regression_consistency REGRESSION_CI_STAT_IMPOSSIBILITY -0.001 outside [-0.02, -0.01] (+0.009 above -0.01)
chk-table1-ua-year2plus-disutility-ci     regression_consistency REPRODUCED_CLEAN                 -0.001 inside [-0.02, 0.01]
chk-table1-soc-treatment-contingency      contingency            REPRODUCED_CLEAN                 9.5% + 90.5% = 100.0% across 8 SoC cells
chk-table1-subpopulation-contingency      contingency            REPRODUCED_CLEAN                 5.5% + 7.9% + 28.6% + 58.0% = 100.0%
chk-coi-and-novartis-funding-disclosed    funding_coi            REPRODUCED_CLEAN                 Novartis FundRef & employee/grant COI disclosed
```

In [proof.json](proof.json), `verify_regression_parameter(beta=-0.001, ci_low=-0.02, ci_high=-0.01)` detects `point_estimate_outside_ci` because `-0.001` exceeds the upper confidence limit `-0.01` by `0.009`. Methods paragraphs `[P032]` and `[P033]` specify that health-state utility regressions and cardiovascular event disutilities derive from Bhatt et al. [30] on the ODYSSEY OUTCOMES EQ-5D dataset, and `[P045]` specifies that Table 1 defines the probability distributions sampled in the 1,000-iteration Monte Carlo probabilistic sensitivity analysis (PSA).

![Forensic Verification Diagram for nutr-pmc9468070](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

Under a `Normal` sampling distribution matching the printed `95% CI [-0.02, -0.01]`, the distribution mean equals the interval midpoint `(-0.02 + -0.01) / 2 = -0.015` (a disutility `15` times larger in magnitude than the base-case value `-0.001`), with standard error `0.005 / 1.95996 = 0.00255`. By contrast, the adjacent row `UA year 2+` prints the same point estimate `-0.001` alongside `Normal (95% CI -0.02 to 0.01)`, placing `-0.001` cleanly inside `[-0.02, 0.01]` and isolating the likely origin as a stray minus sign on the year-2 upper bound (`-0.01` instead of `0.01`).

Three secondary accounting discrepancies were identified outside the regression-CI kernel check:

1. Mislabelled incremental non-drug cost in Results (`[P047]` vs `Table 3`): Paragraph `[P047]` states that inclisiran produces `"incremental costs (excluding the cost of inclisiran) of $104,471."` However, `Table 3` lists `SoC` total costs of `$121,184` and total `Incremental costs ($)` (including inclisiran) of `$21,498`, `$42,990`, and `$64,482` at WTP thresholds of `$50,000`, `$100,000`, and `$150,000` per QALY (`Incremental QALYs = 0.43`, unrounded `~0.4295` per `MOESM1` `eTable 4`). Differencing the `$50,000`, `$100,000`, and `$150,000` rows yields a constant slope of `$21,492 / $3,590 = 5.9866` discounted inclisiran-treated years, implying inclisiran drug costs of `$38,213`, `$59,705`, and `$81,197` and a true non-drug incremental cost offset of `-$16,715` (`$104,471 - $121,184 = -$16,713`). Thus `$104,471` is the total non-drug cost of the `Inclisiran + SoC` arm, not the incremental cost excluding inclisiran.
2. Uniform `0.555%` cost offset between `Table 1` and `Table 2`: `Table 2` prints base-case MI costs of `$66,845` (acute), `$13,704` (year 1), and `$14,548` (year 2/stable) and stroke costs of `$47,298`, `$9,947`, and `$14,520`, each `1.00553` to `1.00558` times higher than `Table 1` (`$66,476`, `$13,628`, `$14,468`, `$47,037`, `$9,892`, `$14,440`).
3. Subgroup CI and sample-count mismatches: `[P005]` cites ORION-10's day-510 LDL-C difference as `52.3% (95% CI -55.7 to -48.8)`, whereas `Table 1` uses `Beta (95% CI 0.50-0.53)`. In addition, Springer's open `MOESM1` `eTable 5` (checked for sensitivity context, omitted from `source_snapshot.json` because the article license is `CC BY-NC 4.0`) lists ORION-10 subgroup counts `[30, 1, 21, 95, 130, 10, 269, 989]` totaling `1,545` (`130 / 1,545 = 8.41%`), whereas `eTable 5` and `Table 1` print `8.9%` (`138 / 1,553`).

## Falsification Checks & Alternative Explanations

Before confirming `REGRESSION_CI_STAT_IMPOSSIBILITY`, three benign explanations were evaluated and ruled out:

1. Two-decimal rounding of `-0.001` or CI endpoints: Even if `-0.001` were rounded to two decimals (`0.00`), it still exceeds `-0.01`. More strongly, for any point estimate `mu` rounding to `-0.001` (`mu >= -0.0015`) and any non-negative half-width `h >= 0`, `mu + h >= -0.0015 > -0.005`, so the upper limit of a symmetric interval can never round to `-0.01`.
2. Non-regression or skewed distribution parameterization: Both `[P032]` (describing Bhatt et al. [30] as a regression analysis) and `Table 1` explicitly designate `Normal` rather than a skewed distribution, and `[P045]` maps Table 1 parameters into the `1,000`-draw PSA.
3. Table footnotes or post-publication corrections: All footnotes (`a`, `b`, `c`) in `Table 1` were inspected (`table_footnotes_checked: true`) and address only subpopulation weighting, CV-death scaling, and index-time invariance, leaving `UA year 2` unmodified. PubMed, Crossref, and OpenAlex show no published errata.

## Limitations & Scope of Verdict

This audit evaluates the canonical PMC JATS XML (`PMC9468070_fullText.xml`) alongside cross-checks of publicly accessible `MOESM1` tables, without access to the proprietary Microsoft Excel Markov workbook or Optum Clinformatics data on file. While treatment-mix percentages (`100.0%`), subpopulation percentages (`100.0%`), weighted baseline LDL-C (`104.95` vs `104.97` mg/dL), Table 3 cost differences (`TotCost - SoC`), and Novartis funding and COI disclosures verify cleanly, Table 1's `UA year 2` tuple (`-0.001`, Normal `95% CI [-0.02, -0.01]`) fails deterministic point-estimate CI containment under `REGRESSION_CI_STAT_IMPOSSIBILITY`. Because the year-2 `UA` state transition affects only a single chronic secondary post-UA arm and threshold prices derive from deterministic runs (`Table 3`), the primary economic threshold conclusions (`$6,383`, `$9,973`, `$13,563` per year) are unlikely to shift substantially from this typo alone, whereas PSA draws parameterized from `[-0.02, -0.01]` directly shift the simulated year-2 `UA` mean away from `-0.001`.

## License & AI-Assistance Disclosure

This audit report (`report.md`), canonical snapshot (`source_snapshot.json`), proof record (`proof.json`), and SVG diagram (`diagrams/mechanism.svg`) are dedicated to the public domain under `CC0-1.0`. Verification kernel modules under `tools/` remain licensed under `Apache-2.0`. Automated inspection, forensic verification, and report drafting were assisted by `antigravity-hourly`, with every quote anchor and numerical identity verified deterministically against the pinned canonical source.

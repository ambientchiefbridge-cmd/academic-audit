# Audit Report: The genomics education partnership: successful integration of research into laboratory classes at a diverse group of undergraduate institutions

- Work ID: `educ-pmc2830162`
- Track: `education-policy`
- DOI: `10.1187/09-11-0087`
- PMCID: `PMC2830162`
- Journal: CBE life sciences education

## Target Work & Canonical Source Anchors

- `pmc_pmc2830162` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=2830162&retmode=xml` (SHA-256: `96da619e2238080b1df876285cc95bc3359de20fe3c49dc5ce5fda8136edb27e`)
- Supporting PMC Open Access S3 vector PDF (`PMC2830162.1.pdf`) and figure rasters (`cbe0011002320005.jpg` through `cbe0011002320012.jpg`) were inspected alongside the canonical JATS XML.

Shaffer et al. (2010) describe the Genomics Education Partnership (GEP), a multi-institution consortium led by Washington University in St. Louis in which undergraduates finish and annotate 40-60 kb *Drosophila* genomic regions in laboratory courses. During 2008-2009, 472 students were enrolled across 46 participating institutions (47 schools responded to an institutional survey). Student knowledge quizzes (pretest and posttest; 69% and 45% response rates, plus 61 non-GEP comparison students), student attitudinal surveys (75% pre, 49% post; `n = 77` for activity ratings in Figure 6), student project quality checks (58 finishing projects; 338 gene models across 44 *D. erecta* genes), and a voluntary faculty impact survey (48 of 50 eligible faculty, Figure 10) are reported. The article was received 2009-11-30, accepted 2010-01-04, and published in 2010.

## Audited Claims & Verbatim Quotes

- Faculty survey sample size and 15-item 1-to-5 scale (`pmc_pmc2830162`, `.//body`): `"Washington University computer staff and de-identified before forwarding to D.L. for analysis. Forty-eight faculty (of 50 eligible) voluntarily took the survey and the cumulative results are shown in Figure 10 . The respondents were asked on a 1 (strongly"`
- Single-item structure (`pmc_pmc2830162`, `.//body`): `"asked on a 1 (strongly disagree) to 5 (agree) scale if they felt that the GEP helped them on 15 different items. On all but one item the average faculty response was very positive, with a mean between 4"`
- Figure 10 caption (`pmc_pmc2830162`, `.//body`): `"GEP program again.” Figure 10. Faculty survey results on the impact of GEP participation. Faculty responded on a 1 (strongly disagree) to 5 (agree) scale to various statements. Mean and 1 SD are shown."`
- Finishing project congruence (`pmc_pmc2830162`, `.//body`): `"A recent analysis showed that of 58 submitted projects, 43 (74%) projects were completely congruent and acceptable, one project had only minor issues with the identification of putative polymorphisms, and 14 projects needed additional data."`
- Annotation quality control (`pmc_pmc2830162`, `.//body`): `"These 44 genes had 132 different isoforms, and students submitted a total of 338 gene models; of these models, seven (2%) models were judged to have major errors, often because of missing exons."`

## Deterministic Forensic Verification

Five deterministic forensic checks were executed against the canonical XML and vector geometry extracted from Figure 10 (`PMC2830162.1.pdf`, page 12, axis ticks `1` to `6` at `x = 196.784` to `293.678` pt, scale `19.3788` pt per unit):

1. **`fig10_item6_sprite` (`sprite_milp` -> `BOUNDED_DISTRIBUTION_INFEASIBLE`)**: Figure 10 Item 6 ("Provided a good network of technical support") plots bar width `71.162` pt (`mean = 4.672`, `4.7` to 1 decimal) and error-bar span `266.282` to `269.541` pt (half-width `0.0841`, `0.1` to 1 decimal) under the `"Mean and 1 SD are shown"` caption. With `n = 48`, `scale_min = 1`, `scale_max = 5`, `items_per_score = 1`, and `sample_sd = True`, exact MILP (`EXACT_MILP_INFEASIBLE_ALL_SUMS`) yields an achievable sample SD range of `[0.4491, 1.1172]` (or `[0.4764, 1.1172]` at `mean = 4.67`), requiring a minimum perturbation of `+0.3491` SD (`+0.3964` at 2 decimals).
2. **`fig10_item12_sprite` (`sprite_milp` -> `BOUNDED_DISTRIBUTION_INFEASIBLE`)**: Figure 10 Item 12 ("GEP gave me confidence for my own research") plots bar width `63.047` pt (`mean = 4.253`, `4.3` to 1 decimal) and error-bar span `258.029` to `261.496` pt (half-width `0.0895`, `0.1` to 1 decimal). Exact MILP yields an achievable SD range of `[0.4376, 1.5778]`, requiring a minimum perturbation of `+0.3376` SD (`+0.3476` at `mean = 4.25, sd = 0.09`).
3. **`fig10_item8_sprite_control` (`sprite_milp` -> `REPRODUCED_CLEAN`)**: Figure 10 Item 8 ("Plan to use program again") plots `mean = 4.815` (`4.8`) and `1 SD = 0.807` (`0.8`), satisfied by an exact `n = 48` integer histogram (e.g., `{1: 1, 2: 1, 4: 5, 5: 41}`). Items 1 (`4.275, 0.995`) and 13 (`3.273, 1.031`) also reproduce cleanly.
4. **`finishing_projects_contingency` (`contingency` -> `REPRODUCED_CLEAN`)**: Counts `43 + 1 + 14 = 58` and `43 / 58 = 74.14%` (reported `74%`) match exactly.
5. **`annotation_models_contingency` (`contingency` -> `REPRODUCED_CLEAN`)**: Counts `7 / 338 = 2.07%` (reported `2%`) match exactly.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Across the 15 items in Figure 10, 13 items plot `1 SD` half-widths between `0.791` and `1.326` Likert units. If those 13 bars represented standard errors of the mean (`SEM`), multiplying by `sqrt(48)` would imply SDs of `5.48` to `9.19`, violating the `[1, 5]` Bhatia-Davis ceiling (`SD <= 2.0`). By contrast, Items 6 and 12 plot half-widths of `0.0841` and `0.0895`. Multiplying those two half-widths by `sqrt(48)` yields `SD = 0.583` for Item 6 and `SD = 0.620` for Item 12, both inside the MILP-feasible ranges (`[0.449, 1.117]` and `[0.438, 1.578]`). The counterfactual substitution of `1 SEM` in place of `1 SD` on Items 6 and 12 reproduces the plotted bars within `0.001` Likert units. In an independent visual check of Figure 8 (middle panel, "Thinking independently"), both the GEP and SURE bar series sum to `88.9%` (`88.88%` and `88.98%`) on the printed `0-40%` axis, whereas scaling to `0-45%` gives `99.99%` and `100.10%`, consistent with an axis-label range mismatch (`40%` printed vs. `45%` plotted).

## Falsification Checks & Alternative Explanations

We tested all benign explanations required for `BOUNDED_DISTRIBUTION_INFEASIBLE`:
1. **Item non-response (`n < 48`)**: An exhaustive MILP sweep across every integer `n` from `2` to `50` found zero feasible sample sizes for `(mean = 4.7, sd = 0.1)` or `(mean = 4.3, sd = 0.1)`. By the integer Bernoulli variance bound `sqrt(f * (1 - f))`, any discrete integer sample with mean `4.25` to `4.67` has `SD >= 0.433` regardless of sample size.
2. **Multi-item composite scoring (`items_per_score > 1`)**: The text states faculty evaluated `"15 different items"` on a `"1 (strongly disagree) to 5 (agree) scale"`, and Figure 10 displays 15 bars corresponding one-to-one with those 15 single items.
3. **Chart-digitization rounding**: Both vector PDF coordinates (`PMC2830162.1.pdf`, p. 12) and the PMC raster (`cbe0011002320010.jpg`, `38.75` px/unit, error bars `6-7` px total width) agree within `0.007` units, and widening the MILP input intervals to 1-decimal tolerances (`+/- 0.05`) preserves infeasibility.
4. **Population vs. sample SD**: Dividing by `n` instead of `n - 1` lowers the minimum feasible SD by less than `1.1%` (`0.471` vs. `0.476`), leaving the `>5x` gap intact.

## Limitations & Scope of Verdict

This audit verified the JATS XML full text, embedded figure graphics (`Figures 5-10`, `Tables 1-2`), and vector PDF geometry (`PMC2830162.1.pdf`). Raw survey microdata, individual student quiz scores, and external wiki tables (`Table S1`, `Table S2`, and the live GEP `Table of Faculty`) were not deposited in the PMC archive and remain unexamined; because quiz test statistics in Figures 5 and 7 report only `p < 0.05` without `t`, `F`, or subgroup `n` values, exact NHST recomputation could not be run. The confirmed defect is localized to Figure 10 Items 6 and 12 (mixed error-bar definitions under a `1 SD` caption) and does not alter the study's directional finding of positive faculty ratings or student quiz score gains.

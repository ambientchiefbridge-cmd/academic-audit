# Audit Report: Adverse childhood experiences, adult depression, and suicidal ideation in rural Uganda: A cross-sectional, population-based study.

- Work ID: `nutr-pmc8153443`
- Track: `nutrition-epi`
- DOI: `10.1371/journal.pmed.1003642`
- PMCID: `PMC8153443`
- Journal: PLoS medicine

## Target Work & Canonical Source Anchors

- `pmc_pmc8153443` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8153443&retmode=xml` (SHA-256: `196eee564462004f2811fb66be12d1198463e19bb8f1eae15db14dde19cdc218`)

The target is a cross-sectional, population-based study from rural Uganda published in PLoS Medicine in 2021. The canonical source is the PMC JATS XML anchored above. Table 1 prints a total of 1,626 participants, of whom 908 are female and 718 are male. The youngest printed age band is 17 to 26 years. Tables 3 and 4 report adjusted linear and Poisson regression models, and each model prints 1,602 observations. The source contains four tables and no figures, so no value in this report was read from a figure image. Each value is labeled as printed (copied from a table), derived (computed by this audit from printed values), or a computed rounding bound.

## Audited Claims & Verbatim Quotes

Four statements are counted. The first is the Table 1 suicidal ideation row, which prints 22 (2.42%) of 908 female participants, 6 (0.84%) of 718 male participants and 28 (1.72%) of 1,626 in total. The other three are adjusted risk ratios with 95% intervals and p-values: the cumulative number of adverse childhood experiences on suicidal ideation in Table 3, printed as 1.146 (1.001-1.311) with p 0.048; and the highest ACE category (six or more) in Table 4, printed as 2.340 (0.844-6.488) with p 0.102 for suicidal ideation and 2.819 (2.030-3.916) with p below 0.001 for major depressive disorder. Each quote was extracted with `python tools/desk.py quote` and is anchored in `proof.json`.

## Deterministic Forensic Verification

The Table 1 row was checked with the `contingency` kernel. The counts give 2.4229%, 0.8357% and 1.7220% (derived), which round to the printed 2.42%, 0.84% and 1.72%, and the printed row totals 28 and 1,598 and column totals 908 and 718 sum exactly. The three ratios were checked with `table_ratio_and_subgroup` in mode `log_ratio_ci_midpoint`. The geometric midpoints of the printed limits are 1.1456, 2.3401 and 2.8195 (derived), each matching the printed ratio at three decimals. The Wald p-values implied by the printed intervals are 0.0477, 0.1023 and about 6.3 x 10^-10 (derived), consistent with the printed 0.048, 0.102 and below 0.001. All printed values are typed in the tables; nothing was read from a figure.

![Mechanism diagram](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

No counted check needs a counterfactual. The ratio checks are robust to rounding: varying each printed limit by half a unit in its last decimal moves the Wald p for the Table 3 estimate only between about 0.046 and 0.049, which still brackets the printed 0.048.

## Falsification Checks & Alternative Explanations

The religion block of Table 1 prints 2 (0.002%), 4 (0.01%) and 6 (0.004%) for the Other category. The count ratios are 0.22%, 0.56% and 0.37% (derived), while 2/908 = 0.0022, 4/718 = 0.0056 and 6/1626 = 0.0037 as fractions round to the printed 0.002, 0.01 and 0.004. The printed cells therefore match the counts written on a proportion scale under a percent header. Because this has a benign scale explanation, affects only a descriptive cell with six participants, and does not feed any model estimate, the audit records it here and does not count it as a defect.

## Limitations & Scope of Verdict

The verdict covers the four counted statements in the cached JATS record. It does not re-estimate the regression models, which need individual-level data, and it does not test the remaining Table 1 rows or the other ratios in Tables 3 and 4. A clean result means the checked printed values are internally consistent; it is not a statement about the study design or the data collection.

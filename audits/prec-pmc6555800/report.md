# Audit Report: Yuan et al. (2019), Nature Communications (`prec-pmc6555800`)

Verdict: `FINDING_CONFIRMED` (`PREPROCESSING_DATA_LEAKAGE`, `DECISION_P_MISMATCH`, `REGISTERED_ENDPOINT_DIVERGENCE`)

## Target Work & Canonical Source Anchors

- Title: Mesenchymal stem cell therapy induces FLT3L and CD1c+ dendritic cells in systemic lupus erythematosus patients
- Authors: Xinran Yuan (ORCID `0009-0008-3132-9200`), Xiaodong Qin (ORCID `0000-0002-9375-6063`), Dandan Wang (ORCID `0000-0002-9370-0668`), Zhuoya Zhang (ORCID `0000-0001-9481-7887`), Xiaojun Tang (ORCID `0000-0001-8757-0927`), Xiang Gao, Wanjun Chen, Lingyun Sun (ORCID `0000-0002-8563-2036`, corresponding)
- Affiliations: Nanjing Drum Tower Hospital (ROR `026axqv54`), State Key Laboratory of Pharmaceutical Biotechnology (ROR `043ea4m21`), Nanjing University (ROR `01rxvg760`), National Institutes of Health (ROR `01cwqze88`), National Institute of Dental and Craniofacial Research (ROR `004a2wv92`)
- Handling Editor: None disclosed in JATS XML (`editors: []`; Peer Review File letter on page 4 addresses Dr. Bondar, and XML acknowledgments thank reviewer Anne Davidson)
- Timeline: Received `2018-08-29`; Accepted `2019-05-14`; Published `2019-06-07` (turnaround `258` days)
- Identifiers: DOI `10.1038/s41467-019-10491-8`; PMCID `PMC6555800`; PMID `31175312`; OpenAlex `W2948725181`; Registry `NCT01741857`
- Canonical XML SHA-256 (`PMC6555800`): `0a6538be7ed383cb5d5c4cf067397d3e8ea82fda271a7b7be1117635e08002fa`
- ClinicalTrials.gov Snapshot SHA-256 (`NCT01741857`): `4803f8c99d93afe35da66d5b5a38e46c9b54755c7fb494d385f55fd9bcd9f525`
- Extracted Open Source Data (`data/`, derived from CC BY 4.0 Springer Nature Source Data workbook `41467_2019_10491_MOESM4_ESM.xlsx` and `41467_2019_10491_MOESM1_ESM.pdf`): `cohort_166_patients.csv`, `fig2a_flt3l_mrna.csv`, `fig3u_costim_mfi.csv`, `fig5a_flt3l_mrna.csv`, `fig5b_flt3l_mrna.csv`, `fig5c_flt3l_mrna.csv`, `fig5e_flt3l_mrna.csv`, and `fig5h_flt3l_mrna.csv`

Priority weighting (`35.54` total score) flagged `prec-pmc6555800` through same-journal association in Nature Communications with prior audited records `appl-pmc7360574`, `clin-pmc10984970`, `clin-pmc6898227`, and `prec-pmc9156717`. Crossref metadata shows no post-publication correction or retraction (`update-to: None`, `updated-by: None`).

## Audited Claims & Verbatim Quotes

Five structured claims and cohort anchors in `PMC6555800` were audited against the CC BY 4.0 Excel Source Data (72 sheets), clinical patient tables, and the `NCT01741857` registry record:

1. Figure 5e real-time PCR experiment (`/pmc-articleset/article/body/sec[2]/sec[5]/p/fig/caption`):

> SLE PBMCs were co-cultured with UC-MSCs with or without anti-IFN-γ monoclonal antibody for 72 h. The percentage of CD1c + DCs in PBMCs was analyzed by flow cytometry ( n = 7) ( d ), and the expression of FLT3L in UC-MSCs was assessed by real-time PCR ( n = 7) ( e ).

2. Figure 5h AG490 inhibition experiment (`/pmc-articleset/article/body/sec[2]/sec[5]/p/fig/caption`):

> UC-MSCs were cultured alone, or co-cultured with SLE PBMCs with or without AG490 (20 nM), or treated with IFN-γ with or without AG490. The expression of FLT3L in UC-MSCs was assessed by real-time PCR ( n = 7).

3. Figure 5b and Figure 3u significance markers (`/pmc-articleset/article/body/sec[2]/sec[5]/p/fig/caption` and `/pmc-articleset/article/body/sec[2]/sec[3]/p[2]/fig/caption`):

> (* p < 0.05, ** p < 0.01, *** p < 0.001, **** p < 0.0001 by t -test or one-way ANOVA)

4. Clinical trial registration (`/pmc-articleset/article/body/sec[4]/sec[1]/p[2]`):

> Clinical study of UC-MSCs transplantation for lupus patients was registered in Clinical Trial.gov (identifier: NCT01741857 ).

5. Baseline cohort demographic summary (`/pmc-articleset/article/body/sec[4]/sec[1]/p[1]`):

> Totally, 166 SLE patients and 78 healthy subjects were included in this study. The average age of the SLE patients and healthy controls were 35.42 ± 12.19 and 34.01 ± 15.18, respectively, and the gender ratio (female/male) of the SLE patients and healthy controls were 143/23 and 66/12, respectively.

## Deterministic Forensic Verification

Running `repro.py` in the offline isolated Python sandbox and executing deterministic verification checks across extracted CSVs separates clean demographic controls from cross-panel qPCR value copying, omnibus ANOVA failures, and clinical registry divergence:

| Check ID | Target Claim | Published | Recomputed Result | Outcome |
| --- | --- | --- | --- | --- |
| `chk-fig5e-qpcr-leakage` | Fig 5e independent `UC-MSC` qPCR arms | `n = 7` per arm (`p < 0.05`) | `0.0` unique per arm (`14/14` from Fig 2a) | `PREPROCESSING_DATA_LEAKAGE` |
| `chk-fig5h-ag490-leakage` | Fig 5h `AG490` arms (`IFN-γ`, `SLE PBMCs`) | `n = 7` per arm (`**`, `*`) | `1.0` unique per arm (`12/14` from Fig 5b/5c) | `PREPROCESSING_DATA_LEAKAGE` |
| `chk-fig5b-omnibus-anova-f` | Fig 5b one-way ANOVA (`MSCs`, `SLE`, `HC`) | `*` (`p < 0.05` by ANOVA) | `F(2, 18) = 2.5865`, `p = 0.1029` | `DECISION_P_MISMATCH` |
| `chk-fig3u-cd86-posthoc` | Fig 3u `CD86` (`No act` vs `+MSCs LPS`) | `*` (`p < 0.05` by ANOVA) | `LSD p = 0.2582` (`t_LSD(21) = 1.1623`) | `DECISION_P_MISMATCH` |
| `chk-nct01741857-registry-diff` | `NCT01741857` trial alignment | `n = 21`, `SLEDAI`, `24h-6 mo` | `N = 40` (`0.525`), `BILAG`, `12 mo` (`0.0` overlap) | `REGISTERED_ENDPOINT_DIVERGENCE` |
| `chk-cohort-age-reexec-clean` | `n = 166` SLE age & sex reconstruction | `35.42 ± 12.19`, `143/23` | `35.4217`, SD `12.1925`, `143/23` | `REPRODUCED_CLEAN` |
| `chk-baseline-age-grim` | SLE mean age integer granularity | `35.42` (`n = 166`) | Feasible (`sum = 5880`) | `REPRODUCED_CLEAN` |
| `chk-baseline-age-grimmer` | SLE SD integer dispersion | `12.19` (`n = 166`) | Feasible (`SD = 12.1925`) | `REPRODUCED_CLEAN` |
| `chk-baseline-sex-contingency` | SLE (`143/23`) vs HC (`66/12`) sex ratio | Age/sex matched | Fisher `p = 0.8450`, `chi2 p = 0.7506` | `REPRODUCED_CLEAN` |

Visual inspection of all 72 worksheets in `41467_2019_10491_MOESM4_ESM.xlsx` also confirms that baseline demographics, `Table 1` pre-treatment `SLEDAI` scores for patients `1` to `11` (`[15, 13, 14, 15, 21, 11, 14, 28, 13, 11, 13]`), and all five Pearson association coefficients reported inside Figures `1e`, `1g`, `1h`, `1i` (`n = 25`), and `2d` (`n = 11`) match exact Python computations cleanly.

![Forensic Reconstruction of Source-Data Duplication, ANOVA Violations, and Registry Divergence](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

Inspecting exact double-precision floats and their `-log2(x)` (`ddCt`) signatures across Figure 2 and Figure 5 pinpoints three quantitative anomalies:

1. Cross-experiment qPCR value recycling in Figure 5e (`14/14` cells) and Figure 5h (`12/14` `AG490` cells): Supplementary Table 3 assigns Figure 2a to Patient IDs `26-37` (uncultured `HC` `n = 13` and `SLE` `n = 11` PBMCs), Figures 5b and 5c to Patient IDs `74-80`, Figure 5e to Patient IDs `81-87`, and Figure 5h to Patient IDs `89-95`. In `41467_2019_10491_MOESM4_ESM.xlsx`, all `14` floating-point values reported in Figure 5e (`MSCs + SLE PBMCs` `n = 7` and `MSCs + SLE PBMCs + anti IFN-gamma` `n = 7`) match individual PBMC values in Figure 2a to `6` to `7` significant digits (`10` from `HC` and `4` from `SLE`). Because Figure 2a's `13`-control plate normalization left a signature `4/13` fractional remainder (`-log2` ending in `.xxx308` or `.xxx692`) on rows `1-8` and `SLE` rows `1-11`, and exact three-decimal `-log2` offsets (`-0.215`, `-0.065`, `-0.675`, `+0.920`) on `HC` rows `10-13`, all `14` values in Figure 5e preserve that foreign plate signature verbatim, repeat `HC` value `1.32162` twice inside the control column (`rows 3` and `6`), and produce a non-zero control mean `ddCt = +0.121209`. Grouping `6` high `HC` values into the control column (`mean = 1.0767`) and `3` low `SLE` values into the antibody column (`mean = 0.5756`) creates the plotted `p = 0.04358` difference (`t_pair p = 0.04486`, Mann-Whitney `p = 0.05502`). Similarly, in Figure 5h, `6` of `7` values in `MSCs + IFN-gamma + AG490` (`1.002202`, `1.003904`, `2.37799`, `2.891349`, `2.560176`, `2.786092`) duplicate Figure 5c serum values (`HC serum` rows `1-2` and `SLE serum` rows `2-5`, no `AG490`), while `6` of `7` values in `MSCs + SLE PBMCs + AG490` (`0.3068792`, `2.029667`, `1.5382`, `3.503369`, `6.077483`, `1.805247`) duplicate Figure 5b PBMC co-cultures (`HC PBMCs` rows `1, 2, 3, 5` and `SLE PBMCs` rows `4, 6`, no `AG490`). Inside Figure 5c itself, `4` of `7` values in `MSCs + HC serum` repeat untreated `MSCs` values from Figure 5a, and `2` of `7` values in `MSCs + SLE serum` (`2.029667`, `1.805247`) also appear in Figure 5b.
2. Unprotected Fisher LSD after non-significant omnibus ANOVA in Figure 5b and post-hoc mismatches in Figure 3u and Figure 3q: Across Figure 5b's three groups (`n = 7` each), one-way ANOVA gives `F(2, 18) = 2.5865`, `p = 0.102946`. Pairwise Tukey HSD (`p = 0.0856`), Bonferroni (`p = 0.1063`), unpaired Student `t` (`p = 0.05755`), Welch `t` (`p = 0.08062`), and paired `t` (`p = 0.07416`) all stay above `0.05`, so the single asterisk (`*`) on `MSCs` vs `MSCs + SLE PBMCs` relies solely on unprotected Fisher LSD (`p = 0.03543`). Elsewhere in the manuscript, Figure 3u (`CD86` MFI, `F(2, 21) = 23.6109`, `p = 4.24e-6`) plots `*` (`0.01 <= p < 0.05`) between unstimulated `SLE PBMCs` and `SLE PBMCs + MSCs (LPS)` when Fisher LSD (`0.25816`), Tukey (`0.48788`), and Bonferroni (`0.77448`) are all non-significant while pairwise `t`-tests yield `p = 0.00190` (`**`) and paired `t = 0.00532` (`**`), and Figure 3q leaves `CD40` (`LSD = 0.00199`, `t = 0.0302`) and `CD83` (`LSD = 0.04989`) unstarred while matching `CD86` `**` only under a paired `t`-test (`p = 0.00820`) rather than LSD (`0.02036`) or unpaired `t` (`0.10270`).
3. Clinical trial registration reuse (`NCT01741857`): `NCT01741857` was submitted `2012-11-26` (last updated `2013-11-01`, `UNKNOWN` status, start `2012-01`, completion `2013-12`) with target enrollment `40` and primary endpoint `BILAG` score up to `12` months, and those `N = 40` `BILAG` clinical results were already published by the same group in 2014 (`PMC4060570`, PMID `24661633`). By contrast, `PMC6555800` enrolled SLE patients from `January 2016 to January 2019`, treated `n = 21` U-MSCT patients (`11` followed `6` months, `10` followed `1` month), and reported `SLEDAI` and dendritic cell biomarkers (`0%` outcome token overlap with `BILAG` follow-up).

## Falsification Checks & Alternative Explanations

Four alternative explanations were evaluated against raw XML, `MOESM1`, `MOESM2`, and `MOESM4`:

1. Finite instrument precision or unit-conversion rounding: Integer creatinine conversion (`Scr` in umol/L divided by `88.4`) and standard-curve interpolation produce expected value collisions (`1.006673` in Fig `1i` vs `3l`; `46.96896` in Fig `2b`). However, independent `2^-ddCt` qPCR measurements normalized to separate plate reference averages cannot accidentally copy `14` of `14` values from uncultured PBMCs (`Figure 2a`, `N = 13` remainder `.xxx308`/`.xxx692` plus `-0.215`, `-0.065`, `-0.675`, `+0.920`) into an unrelated `UC-MSC` anti-IFN-gamma co-culture (`Figure 5e`, Patients `81-87`), nor copy `12` of `14` consecutive-row floats from `Figure 5b/5c` (`Patients 74-80`) into `AG490` inhibitor arms (`Patients 89-95`).
2. Legitimate baseline control sharing across Figure 5a, 5b, and 5c: Untreated `MSCs` columns in `5a`, `5b`, and `5c` share the exact same `7`-replicate control vector (`mean(-log2) = 0.000000`). That baseline sharing was whitelisted in `repro.py` and excluded from leakage counts; all reported `14/14` (`5e`) and `12/14` (`5h AG490`) overlaps occur across non-identical treatment conditions and distinct patient IDs.
3. Non-parametric alternative in Figure 5b: Kruskal-Wallis (`p = 0.04284`) and Mann-Whitney (`p = 0.01748`) yield `p < 0.05` on Figure 5b, yet the Methods and Figure 5 legend state parametric mean +/- SEM plots tested by one-way ANOVA followed by Fisher LSD, under which both the omnibus F-test (`p = 0.1029`) and Student `t`-test (`p = 0.0576`) fail to reject the null hypothesis.
4. Alternative subgroup Ns in clinical cohort counts: Extracting all individual rows from `Table 1` (`n = 11`), `Supplementary Table 1` (`n = 10`), and `Supplementary Table 2` (`n = 145`) gives `166` patients (`21` U-MSCT, `145` conventional), `32.52` mean years in `U-MSCT 21` and `35.84` in `ST2 145`, and overall mean `35.4217 ± 12.1925`, ruling out tabular extraction or patient-counting errors.

## Limitations & Scope of Verdict

This audit relies on the JATS full-text XML (`PMC6555800`), ClinicalTrials.gov APIv2 JSON (`NCT01741857`), and the publisher-hosted CC BY 4.0 Excel Source Data and PDF supplements (`MOESM1` to `MOESM4`). Raw ABI StepOne/7500 instrument `.eds` Ct export files, FCS flow-cytometry listmode files (`Fig 1-4`), and original full Western blot membranes beyond the `27` JPEGs embedded inside `MOESM4` sheets `S23` and `S24` (all `27` binary hashes unique) were not available. Findings establish deterministic mathematical duplication inside the source-data spreadsheets, parametric ANOVA/post-hoc inconsistencies, and trial registry mismatch; no assertion is made about author intent.

## License & AI-Assistance Disclosure

All structured verification records, JSON artifacts, CSV extracts, Markdown reports, and SVG diagrams in this bundle are dedicated under `CC0-1.0`, except `repro.py`, which is licensed under `Apache-2.0`. Source CSV files in `data/` extract data published under CC BY 4.0 in `PMC6555800` (`41467_2019_10491_MOESM1_ESM.pdf` and `41467_2019_10491_MOESM4_ESM.xlsx`). Extraction, sandboxed verification, and drafting were assisted by `antigravity-hourly`, with every quoted anchor, SHA-256 hash, and numerical test verified programmatically.

# Audit Report: ml-pmc8053968

## Target Work & Canonical Source Anchors

This audit examines Kadi Liis Saar et al., Learning the molecular grammar of protein condensates from sequence determinants and embeddings, Proceedings of the National Academy of Sciences 2021;118(15):e2019053118 (`DOI: 10.1073/pnas.2019053118`, `PMCID: PMC8053968`, received `2020-09-13`, approved `2021-02-17`, published `2021-04-07`, turnaround `157 days`, cited `213` times in the catalog snapshot). The study introduces the DeePhase sequence-based predictor of protein liquid-liquid phase separation (`LLPS`) combining engineered biophysical features with pretrained 200-dimensional word2vec embeddings.

One canonical NCBI PMC JATS XML record is pinned by SHA-256 in `source_snapshot.json`:

- Target article (`pmc_pmc8053968`, `PMC8053968`): SHA-256 `a2a945df58639eac185bed9a7972982bdf964c8908d11202ddc5f62c7aef4419`.

All seven JATS `<contrib>` entries carry `contrib-type="author"` with empty `<role>` elements, while the handling editor and review timeline appear in front-matter `<author-notes>/fn[@fn-type="edited-by"]` naming William A. Eaton (NIDDK, Bethesda, MD). No author entry is misclassified as an editor. Supplementary diagnostic checks also inspected the authors' public code and data repository (`https://github.com/kadiliissaar/deephase`, `CC-BY-NC-4.0`) in local cache without committing non-commercial third-party data files into the public archive.

## Audited Claims & Verbatim Quotes

Two construct-count partitions in `PMC8053968` were anchored verbatim against the canonical JATS XML:

- Check 1 (`chk-llps-minus-construct-sum`, XPath `//body/sec[1]/sec[1]/p[1]`): "The latter set (25 constructs) was then combined with the sequences from the LLPSDB that had not been observed to phase separate homotypically (72 constructs) and this created the L L P S - dataset (84 constructs from 52 unique UniProt IDs; Dataset S2 )." Preceding text in the same paragraph defines the high-propensity set as `LLPS+` (`137 constructs from 77 unique UniProt IDs; Dataset S1`), and Figure 1B repeats `137` (`LLPS+`), `25` remaining constructs, and `84` (`LLPS-`), summing to `221` constructs across both sets.
- Check 2 (`chk-ext-pos-disorder-filter`, XPath `//body/sec[1]/sec[4]/p[2]`): "we obtained a set of 196 LLPS-prone human sequences ( Dataset S5 ). A further examination of these 196 sequences highlighted that 35 of them included no intrinsically disorder regions." The same paragraph continues: "we eliminated fully structured sequences, which yielded a list of 161 sequences serving as our external test data ( Dataset S6 )."

## Deterministic Forensic Verification

Running `tools/forensics/stat_consistency.py` (`verify_contingency`) against the SHA-256-verified JATS XML of `PMC8053968` confirms one arithmetic conservation failure and one clean filtering control:

- Check 1 (`chk-llps-minus-construct-sum`): passing `table = [[25], [72]]` and `reported_col_totals = [84]` yields `computed_col_totals = [97]`, anomaly `col_total_mismatch` (`reported = 84`, `actual = 97`, excess `+13`), `feasible = false`, and verdict `CONTINGENCY_MARGIN_IMPOSSIBILITY`.
- Check 2 (`chk-ext-pos-disorder-filter`): passing `table = [[161], [35]]` and `reported_col_totals = [196]` yields `computed_col_totals = [196]`, zero anomalies, `feasible = true`, and verdict `REPRODUCED_CLEAN`.

Both verbatim quote anchors and all anchored numbers (`25`, `72`, `84` and `196`, `35`) verify cleanly against `PMC8053968_fullText.xml`.

![Mechanism diagram](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

Two independent internal statements inside `PMC8053968` isolate the exact arithmetic defect in Check 1. First, two subsections after `//body/sec[1]/sec[1]/p[1]`, section `//body/sec[1]/sec[2]/p[2]` states: "we first evaluated the saturation concentrations of all of the 149 constructs that had been seen to undergo homotypic phase separation (Fig. 1 B )". Subtracting the `137` `LLPS+` constructs (`mean concentration < 100 uM`) from `149` leaves `149 - 137 = 12` high-concentration homotypic constructs, rather than `25` (`137 + 25 = 162 != 149`). Adding `12` to the `72` constructs never observed to phase separate homotypically yields `12 + 72 = 84` (`LLPS-`), reconciling both sums (`+13` excess in the printed `25` figure).

Second, parsing the authors' deposited LLPSDB workbook (`LLPS.xls`) and filtered CSV files (`llps_plus.csv`, `llps_minus.csv`) in local cache confirms `681` filtered rows containing `221` unique sequences: `149` observed with `Phase separation == 'Yes'` (`137` in `llps_plus.csv` and `12` in `llps_minus.csv`) and `72` observed only with non-LLPS outcomes (`72` in `llps_minus.csv`), confirming `12 + 72 = 84`. Meanwhile, `Materials and Methods` (`//body/sec[3]/sec[1]/p[1]-p[2]`) prints an earlier pre-filter snapshot of `769` experimental rows, `231` unique constructs (`120` UniProt IDs), `137` `LLPS+`, and `94` `LLPS-` entries (`61` UniProt IDs), matching the workbook count before the `Phase diagram` exclusion filter is applied (`738` rows across `120` protein IDs).

## Falsification Checks & Alternative Explanations

We tested whether the `25` and `72` subsets could overlap by `13` constructs (`25 + 72 - 13 = 84`). The text explicitly defines the `72` subset as constructs "that had not been observed to phase separate homotypically", which is mutually exclusive with constructs observed to phase separate at `>= 100 uM`. Section `//body/sec[1]/sec[2]/p[2]` independently fixes the total positive homotypic count at `149`, and `LLPS.xls` confirms zero overlap between the `12` high-concentration positive sequences and the `72` negative-only sequences. No table footnote, supplementary note, or erratum explains the `25` versus `12` or `221` versus `231` (`84` versus `94`) discrepancies.

Supplementary checks on the cached GitHub prediction tables (`ext_pos` and `ext_neg`, `n = 161` each) show that string matching on `Uniprot_ID` in `dataset_generation.ipynb` missed isoform-suffixed training IDs (`P09651-1`, `P78352-3`), leaving `2` exact sequence matches and `13` 20-mer overlaps in `ext_pos`; however, removing those overlaps changes DeePhase external AUROC only from `0.9963` to `0.9961` (`0.8512` to `0.8465` against the `20,282`-row cached human Swiss-Prot predictions), so headline test discrimination does not depend on those duplicates.

## Limitations & Scope of Verdict

This audit establishes an internal dataset-partition arithmetic contradiction (`25 + 72 = 97` versus `84`, alongside `137 + 25 = 162` versus `149` and `221` versus `231`) inside `PMC8053968` under `CONTINGENCY_MARGIN_IMPOSSIBILITY`, paired with a verified clean filtering check (`161 + 35 = 196`). It reports only observable XML text counts, repository notebook behavior, and deposited CSV checks without inferring author intent. Because the PNAS supplementary files (`CC-BY-NC-ND-4.0`) and GitHub repository (`CC-BY-NC-4.0`) use non-commercial licenses incompatible with `CC0-1.0` redistribution, raw training/feature CSVs are not committed to this bundle and model retraining under `reexecution_sandbox` (`scikit-learn` / `gensim`) was not executed in CI.

## License & AI-Assistance Disclosure

Audit narrative, structured proof JSON, source snapshot, and SVG diagram are dedicated to the public domain under `CC0-1.0`. Verification kernel and CLI scripts are licensed under `Apache-2.0`. This audit bundle was prepared with AI assistance (`antigravity-hourly`) and verified deterministically against SHA-256-pinned NCBI PMC JATS XML and RFC 3161 cryptographic timestamping.

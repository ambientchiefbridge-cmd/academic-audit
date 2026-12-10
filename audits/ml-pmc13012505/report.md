# Audit Report: ml-pmc13012505

## Target Work & Canonical Source Anchors

This audit examines Marie-Claire Harrison, David C. Rinker, Abigail Leavitt LaBella, Dana A. Opulente, John F. Wolters, Xiaofan Zhou, Xing-Xing Shen, Marizeth Groenewald, Chris Todd Hittinger, and Antonis Rokas, "Machine learning identifies novel signatures of antifungal drug resistance in Saccharomycotina yeasts," PLoS Genetics 2026;22(3):e1012091 (`DOI: 10.1371/journal.pgen.1012091`, `PMCID: PMC13012505`, `PMID: 41843615`, `OpenAlex: W7137877505`, received `2025-09-10`, accepted `2026-03-10`, published `2026-03-17`, editorial turnaround `181 days`).

One canonical NCBI PMC JATS XML document is pinned by SHA-256 in `source_snapshot.json`:

- Target article (`pmc_pmc13012505`, `PMC13012505`): SHA-256 `bbad7242a8a70d6ef0350edc7d629e86667a7cfc594ed54f13334856e63611eb`.

Inspection of every `<contrib>` tag in JATS front matter confirms ten authors (`contrib-type="author"`) across eight institutions with OpenAlex ORCIDs mapped for all ten contributors, alongside one genuine handling editor in `contrib-group[2]` (`R. Blake Billmyre`, `contrib-type="editor"`, `<role>Editor</role>`, University of Georgia, `source_xpath: /pmc-articleset/article/front/article-meta/contrib-group[2]/contrib`). Public competing-interest disclosures (`AR is a Scientific Consultant for LifeMine Therapeutics, Inc. All other authors declare no conflicts of interest.`) align with the team's 2025 comparative genomics paper (`PMC12629084`), and grant awards (`NSF DEB-2110403`, `NSF DEB-2110404`, `DOE DESC0018409`, `USDA NIFA Hatch 7005101`, `WARF`, `NIH/NIAID R01 AI153356`) match the XML funding group without undisclosed corporate sponsorship.

In `priority_profile.json` (priority score `18.13`), `ml-pmc13012505` carries `cluster:team(2)` and `cluster:inst(27)` association tags naming related catalog records (`ml-pmc11182611`, `ml-pmc6528967`, `ml-pmc8476155`, `prec-pmc13727077`, `appl-pmc12366431`, `appl-pmc12603766`, `appl-pmc13451389`, `clin-pmc12799418`), with zero prior `confirmed_links`, zero `clean_links`, and zero previously merged audits among those linked works.

External CC-BY 4.0 PLOS Genetics supplementary tables (`pgen.1012091.s009.xlsx` through `pgen.1012091.s015.xlsx`, S1 Table through S7 Table) and the linked GitHub notebook (`https://github.com/mcharrison95/code_for_yeast_drug_res/blob/main/Sample_Drugres_code_git.ipynb`, SHA-256 `47c691268424ead4ba0a7210e6dcbe615ef711b14e3761dd7a7eb63b92857a9d`) were inspected locally in `.desk/cache/ml-pmc13012505/` without committing unlicensed repository files or external spreadsheets.

## Audited Claims & Verbatim Quotes

Five prevalence and subset claims were anchored verbatim against `PMC13012505_fullText.xml`:

- Check 1 (`c1_amp_b_voriconazole_margin_defect`, `/pmc-articleset/article/body/sec[2]/sec[1]/p[1]`): "Resistance to fluconazole was by far the most common, with 34.2% (182/532) of species tested being resistant ( S2 Table ). Resistance to voriconazole was the next most frequent (92/532 or 17.2%), followed by caspofungin (69/532 or 13.0%), amphotericin B (53/532 or 9.8%), itraconazole (46/532 or 8.6%), terbinafine (42/532 or 7.9%), 5-fluorocytosine (41/532 or 7.7%), and posaconazole (33/532 or 6.2%) ( S2 Table )."
- Check 2 (`c2_table1_pruned_tree_clean`, `/pmc-articleset/article/body/sec[2]/sec[1]/table-wrap`): Table 1 states counts `(not resistant: resistant)` for `Fluconazole 348:182`, `Caspofungin 461:69`, `Any azole 335:195`, `Amphotericin B 478:52`, `Voriconazole resistance 438:92`, `Terbinafine resistance 488:42`, and `Itraconazole resistance 484:46`.
- Check 3 (`c3_single_vs_multi_drug_clean`, `/pmc-articleset/article/body/sec[2]/sec[1]/p[1]`): "Out of 264 yeasts with resistance to any drug, over half (148) were resistant to two or more drugs. Of the yeasts that were resistant to a single drug, 42.2% (49/116) were resistant to fluconazole".
- Check 4 (`c4_mammalian_isolation_split_clean`, `/pmc-articleset/article/body/sec[2]/sec[1]/p[1]`): "the majority of strains were natural or environmental isolates (494 of 532 or 93%) with only 38 out of the 532 (7%) isolated from mammalian-associated environments ( S1 Table )."
- Check 5 (`c5_a313s_erg11_clean`, `/pmc-articleset/article/body/sec[2]/sec[4]/p[2]`): "variant A313S was present in the Erg11 sequences of 71 assayed yeasts and coincided with a fluconazole-resistance phenotype 71.8% of the time".

## Deterministic Forensic Verification

Running `tools/verify_audit.py` (`tools/forensics/stat_consistency.py`, `verify_contingency`) against `PMC13012505_fullText.xml` confirms one arithmetic and intra-document margin impossibility paired with four reproducing controls:

- Check 1 (`c1_amp_b_voriconazole_margin_defect`): For the eight-drug prevalence vector out of `532` yeasts in Results, `verify_contingency` returns `CONTINGENCY_MARGIN_IMPOSSIBILITY` with two percentage mismatches. First, `amphotericin B (53/532 or 9.8%)` gives exact percentage `53 * 100 / 532 = 9.9624%` (`10.0%` rounded to one decimal, `9.9%` if truncated), deviating by `-0.1624` percentage points from the printed `9.8%` outside the `0.05` half-ULP tolerance. Second, `voriconazole (92/532 or 17.2%)` gives exact percentage `92 * 100 / 532 = 17.2932%` (`17.3%` rounded), deviating by `-0.0932` percentage points from `17.2%`.
- Check 2 (`c2_table1_pruned_tree_clean`): All seven rows of `Table 1` sum identically to `530` taxa (`REPRODUCED_CLEAN`), matching the `n = 530` pruned-phylogeny sample size in `Fig 4A` and `S6 Fig`, and directly reporting `Amphotericin B` as `478:52` (`52` resistant, two fewer susceptible taxa than `S2 Table`).
- Check 3 (`c3_single_vs_multi_drug_clean`): `148 + 116 = 264` total resistant species and `49 / 116 = 42.2414% -> 42.2%` reproduce cleanly (`REPRODUCED_CLEAN`).
- Check 4 (`c4_mammalian_isolation_split_clean`): `494 + 38 = 532` strains (`92.857% -> 93%`, `7.143% -> 7%`) reproduce cleanly (`REPRODUCED_CLEAN`).
- Check 5 (`c5_a313s_erg11_clean`): `51 / 71 = 71.8310% -> 71.8%` yields an exact integer witness (`REPRODUCED_CLEAN`).

![Mechanism diagram](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

Cross-checking all seven CC-BY 4.0 PLOS supplementary workbooks resolves the exact origin of the `c1_amp_b_voriconazole_margin_defect` discrepancy. Row-by-row enumeration of the 532 assayed yeasts in `S2 Table` (`pgen.1012091.s010.xlsx`, SHA-256 `49f2019b4a38a27bd8bfcd0339039324de7cb6bb1d4d7bc628954f3f8c118f1a`) shows zero missing entries (`0` or `1` across all 532 rows) and yields exact resistant counts of `41` (`5-fluorocytosine`), `182` (`fluconazole`), `46` (`itraconazole`), `92` (`voriconazole`), `33` (`posaconazole`), `42` (`terbinafine`), `69` (`caspofungin`), and `52` (`amphotericin B`, with `480` susceptible). `S3 Table` (`pgen.1012091.s011.xlsx`) sums to the exact same counts across the 11 taxonomic orders (`52` amphotericin B, `9.77%`, and `92` voriconazole, `17.29%`), and the bottom summary rows of `S1 Table` (`9.77443609%` and `17.29323308%`) and `S2 Table` (`9.7744360902255636%` and `17.293233082706767%`) agree to 16 significant digits. Thus the `53` in `(53/532 or 9.8%)` is a transcription slip for `52` (matching `Table 1` and `S1` through `S3`), while `17.2%` in `(92/532 or 17.2%)` arose from truncating `17.2932%` instead of rounding to `17.3%`. All other supplementary checks in `S1`, `S4`, and `S7 Tables` also verify cleanly. Two-sided Fisher exact tests comparing the `38` mammalian-associated yeasts in `S1 Table` against the `494` non-mammalian yeasts in `S2 Table` return `p = 0.0766` (posaconazole) through `1.0000` (terbinafine), confirming non-significance across all eight drugs. All eight drug accuracy averages in `S4 Table` match exact column arithmetic, and `S7 Table` confirms `25` zero-Gini and `11` nonzero-Gini (`<= 0.003778`) clinical Erg11 mutations.

Direct inspection of `Sample_Drugres_code_git.ipynb` (Cell 7, `rf_iterations_nosp`) identifies a separate methodological sensitivity in the example random-forest script: `sklearn.utils.resample(nocact_messages, replace=True, n_samples=len(cact_messages))` downsamples non-resistant species with replacement before invoking `cross_val_predict(..., cv=10)` and `RepeatedStratifiedKFold(n_splits=10, n_repeats=3)`. Because `182` fluconazole-negative rows are drawn with replacement from a pool of `350` negative species, standard birthday-collision expectation yields `350 * (1 - (349/350)^182) = 142.07` unique negatives and `39.93` redundant duplicate rows (`21.9%` of the negative fold input, ranging from `3.1%` for posaconazole to `9.7%` for voriconazole across the remaining seven drugs) present during 10-fold CV partitioning.

## Falsification Checks & Alternative Explanations

Mandatory falsification tests for `CONTINGENCY_MARGIN_IMPOSSIBILITY` excluded three candidate explanations for the `53/532 or 9.8%` discrepancy:

1. Missing or omitted rows in `532` denominator: Checking `<table-wrap id="pgen.1012091.t001">` confirms zero table footnotes, and inspecting all `532` strain rows in `S2 Table` confirms zero blank or `NA` values in `Amphotericin_B_resistance`. Even allowing an unknown denominator other than `532`, `53` resistant strains can yield `9.8%` only for denominators `539` to `543`, contradicting both `532` (total phenotyped) and `530` (pruned tree in `Table 1`).
2. Variant percentage formatting in neighboring statistics: The other six drug prevalences in the same sentence (`34.2%`, `13.0%`, `8.6%`, `7.9%`, `7.7%`, `6.2%`) all follow standard half-up rounding, eliminating uniform truncation as an explanation for `53/532 = 9.9624% -> 9.8%`. In `sec[2]/sec[4]/p[2]`, `S506Q` (`191` yeasts, `84.2%` fluconazole-susceptible) would imply `161/191 = 84.2932%` (a parallel `.2932% -> .2%` truncation to voriconazole's `17.2932%`), yet `160/190 = 84.2105%` remains feasible if one Erg11 sequence lacked susceptibility data (`532` phenotyped vs `527` with high-quality Erg11 hits in `Fig 3`), so `S506Q` is excluded from defect claims.
3. Pruned-tree exclusion in `Table 1`: The uniform shift from `532` (`S2 Table`, `S3 Table`) to `530` (`Table 1`, `Fig 4A`, `S6 Fig`) subtracts `2` susceptible strains across every drug column, leaving resistant counts invariant (`52` amphotericin B resistant in both `Table 1` and `S2/S3`).

## Limitations & Scope of Verdict

This audit establishes one self-contained contingency inconsistency (`CONTINGENCY_MARGIN_IMPOSSIBILITY`, `53/532` vs `9.8%` with `Table 1`, `S1`, `S2`, and `S3` confirming `52/532 = 9.7744%`, plus `92/532 = 17.2932%` truncated to `17.2%`) alongside four verified clean contingency controls (`REPRODUCED_CLEAN`). The three Figshare data links (`https://figshare.com/s/739a5de80d5ce89dbd10`, `https://figshare.com/s/93423df01686403cee4e`, `https://figshare.com/s/2261a7989826892fe80c`) returned HTTP `202` with `x-amzn-waf-action: challenge` during scripted retrieval, and CI dependencies exclude `scikit-learn` and `xgboost`, so the raw `12,242`-feature InterPro and Erg11 matrices were not re-executed in an isolated sandbox to quantify any accuracy shift from Cell 7's `replace=True` bootstrap downsampling before cross-validation. The `53` vs `52` count typo (`1` species out of `532`) leaves all qualitative evolutionary and biochemical conclusions of the article unchanged.

## License & AI-Assistance Disclosure

Audit narrative, structured proof JSON, source snapshot, and SVG diagram are dedicated to the public domain under `CC0-1.0`. Verification kernel and CLI scripts are licensed under `Apache-2.0`. This audit bundle was prepared with AI assistance (`antigravity-hourly`) and verified deterministically against SHA-256-pinned NCBI PMC JATS XML and RFC 3161 cryptographic timestamping.

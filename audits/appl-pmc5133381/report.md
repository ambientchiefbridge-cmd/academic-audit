# Forensic Audit Report: appl-pmc5133381

## Target Work & Canonical Source Anchors

This audit examines Burgess, Bowden, Fall, Ingelsson, and Thompson (2017), "Sensitivity Analyses for Robust Causal Inference from Mendelian Randomization Analyses with Multiple Genetic Variants," in Epidemiology (DOI 10.1097/ede.0000000000000559, PMCID PMC5133381, OpenAlex W2528302205, 340-day turnaround). Text and references were extracted from cached PMC JATS XML (`pmc_pmc5133381`, SHA-256 `650612b50ffec630c242c68479e4a4660af96b83dbe46d605fd02c718928756d`). Audit registry records link Jack Bowden to `appl-pmc6734942`, University of Bristol to `appl-pmc6734942`, `appl-pmc8159796`, `appl-pmc8546498`, and `nutr-pmc2020496`, and University of Cambridge to `ml-pmc8053968`. Those links reflect shared affiliations only.

![Mechanism diagram](diagrams/mechanism.svg)

## Audited Claims & Verbatim Quotes

Because this methodological review stores both tables as raster images in PMC XML, verification targeted the body prose and bibliographic references:

1. Reference 1 (`/pmc-articleset/article/back/ref-list/ref[1]`): "1. Martens EP Pestman WR de Boer A Belitser SV Klungel OH Instrumental variables: application and limitations. Epidemiology 2006 17 260 267 16617274 10.1097/01.ede.0000215160.88317.cb"
2. Reference 2 (`/pmc-articleset/article/back/ref-list/ref[2]`): "2. Hernán MA Robins JM Instruments for causal inference: an epidemiologist’s dream? Epidemiology 2006 17 360 372 16755261 10.1097/01.ede.0000222409.00878.37"
3. Reference 3 (`/pmc-articleset/article/back/ref-list/ref[3]`): "3. Davey Smith G Ebrahim S ‘Mendelian randomization’: can genetic epidemiology contribute to understanding environmental determinants of disease? Int J Epidemiol 2003 32 1 22 12689998 10.1093/ije/dyg070"
4. Reference 5 (`/pmc-articleset/article/back/ref-list/ref[5]`): "5. Didelez V Sheehan N Mendelian randomization as an instrumental variable approach to causal inference. Stat Methods Med Res 2007 16 309 330 17715159 10.1177/0962280206077743"
5. Reference 6 (`/pmc-articleset/article/back/ref-list/ref[6]`): "6. Greenland S An introduction to instrumental variables for epidemiologists. Int J Epidemiol 2000 29 1102 11101554 10.1093/oxfordjournals.ije.a019909"

## Deterministic Forensic Verification

Automated screening across the XML body returned zero anomalies across contingency tables, regression intervals, null-hypothesis test statistics, and summary-decimal checks. Fifty of 53 DOI-bearing references matched cached OpenAlex canonical records with zero mismatches. All five bundled citation checks (`ref[1]`, `ref[2]`, `ref[3]`, `ref[5]`, `ref[6]`) achieved title Jaccard `1.0` and verified surname overlap (`Martens`, `Hernan`, `Ebrahim`, `Didelez`, `Greenland`).

## Counterfactual Mechanism & Sensitivity Analysis

No statistical or bibliographic defect triggered a counterfactual error mechanism. In prose, the sole empirical test figure reported outside image tables is the Egger directional pleiotropy p-value (`0.61`) for the 17-variant C-reactive protein and coronary artery disease example. Without a printed slope, intercept, or standard error in XML text, no algebraic contradiction arises, and perturbing surname parsing for compound names ("de Boer", "Davey Smith") leaves resolution clean because co-author surnames and titles match OpenAlex exactly.

## Falsification Checks & Alternative Explanations

We inspected `<table-wrap>`, `<boxed-text>`, and footnote nodes in the JATS XML to confirm no parseable numeric tables were missed. Both `T1` and `T2` contain only `<graphic>` pointers (`ede-28-030-g008.jpg`, `ede-28-030-g009.jpg`) with zero XML table cells. The footnote discloses no conflicts of interest and documents Wellcome Trust, UK Medical Research Council, and British Heart Foundation funding.

## Limitations & Scope of Verdict

This clean verdict covers machine-readable JATS XML text and 50 OpenAlex-checked DOI references. Because Table 1 (CRP-CAD causal estimates) and Table 2 are stored as raster JPEG images in PMC, numerical cells inside Table 1 and supplemental digital content were not audited here.

Licensed under CC0-1.0 (report prose) and Apache-2.0 (verification scripts); generated in workflow antigravity-batch50.

# Audit Report: Epidemiological and clinical characteristics of 99 cases of 2019 novel coronavirus pneumonia in Wuhan, China: a descriptive study

- Work ID: `nutr-pmc7135076`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(20)30211-7`
- PMCID: `PMC7135076`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target is the 2020 descriptive cohort report by Chen and colleagues in *The Lancet* (DOI `10.1016/s0140-6736(20)30211-7`), characterizing 99 patients with RT-PCR-confirmed 2019-nCoV pneumonia admitted to Wuhan Jinyintan Hospital from Jan 1 to Jan 20, 2020, with outcomes followed to Jan 25, 2020. The canonical source anchor is the PMC JATS full-text XML (`pmc_pmc7135076`), recorded with its SHA-256 digest in `source_snapshot.json`.

The JATS record contains three tables (`tbl1`, `tbl2`, `tbl3`) and one chest imaging figure (`fig1`). No clinical trial registration applies to this retrospective descriptive study, and no figure image was read for numeric extraction.

## Audited Claims & Verbatim Quotes

Four deterministic contingency checks verified the core patient partitions and proportions across Tables 1, 2, and 3. Table 1 prints age-group counts ("≤39 10 (10%) 40–49 22 (22%) 50–59 30 (30%) 60–69 22 (22%) ≥70 15 (15%)"), sex ("Female 32 (32%) Male 67 (68%)"), occupation ("Agricultural worker 2 (2%) Self-employed 63 (64%) Employee 15 (15%) Retired 19 (19%)"), and clinical outcomes ("Remained in hospital 57 (58%) Discharged 31 (31%) Died 11 (11%)"). Table 2 prints radiological findings ("Unilateral pneumonia 25 (25%) Bilateral pneumonia 74 (75%)"), and Table 3 prints elevated C-reactive protein with a reduced tested denominator ("Increased 63/73 (86%)", footnote: "* Data available for 73 patients").

## Deterministic Forensic Verification

1. `chk-t1-age-distribution` (contingency). The five mutually exclusive age-band counts (10, 22, 30, 22, 15) sum to 99, and every printed integer percentage (10%, 22%, 30%, 22%, 15%) matches exact half-up rounding. Verdict: REPRODUCED_CLEAN.
2. `chk-t1-sex-and-occupation` (contingency). The four occupation counts (2, 63, 15, 19) sum to 99 and reproduce 2%, 64% (63.64%), 15%, and 19% at zero decimals; sex counts (32 and 67) likewise sum to 99 and reproduce 32% and 68%. Verdict: REPRODUCED_CLEAN.
3. `chk-t1-clinical-outcomes` (contingency). The three mutually exclusive outcome counts at the Jan 25, 2020 cutoff (57 remained in hospital, 31 discharged, 11 died) sum to 99 and reproduce 58% (57.58%), 31% (31.31%), and 11% (11.11%). Verdict: REPRODUCED_CLEAN.
4. `chk-t2-imaging-and-t3-crp` (contingency). Unilateral (25) and bilateral (74) pneumonia counts sum to 99 (25% and 75%), and elevated C-reactive protein (63/73 = 86.30%) rounds cleanly to 86%. Verdict: REPRODUCED_CLEAN.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

With a cohort size of `n=99`, every integer count `k` corresponds to `1.0101 * k` percent, so every percentage from 0 to 99 is uniquely constrained to a single integer numerator. Scanning all remaining `n (%)` cells across Tables 1, 2, and 3 confirms that every printed percentage matches standard integer rounding with zero mismatches. For Table 3 C-reactive protein, the denominator reduction from 99 to 73 is explicitly marked by an asterisk and footnote ("Data available for 73 patients"), and 63/73 (86.30%) agrees with the printed 86%.

## Falsification Checks & Alternative Explanations

Continuous laboratory measurements in Table 3 (such as leukocytes, haemoglobin, albumin, and ferritin) are reported as mean (SD) or median (IQR) for continuous biochemical assays, so integer-granularity tests (GRIM/GRIMMER) were not applied. Exposure to Huanan seafood market splits cleanly into 47 long-term plus 2 short-term exposures totaling 49 (49%), matching the Results prose and Abstract. No contradictory denominators or undisclosed subset exclusions were found anywhere in the main text or tables.

## Limitations & Scope of Verdict

The REPRODUCED_CLEAN verdict covers the verified Table 1, Table 2, and Table 3 count and percentage checks against the canonical JATS XML. It does not audit raw hospital medical records, RT-PCR assay curves, or the chest radiograph images in Figure 1. The precheck reference lookup returned HTTP 429, so external DOI checks on references were not conducted.

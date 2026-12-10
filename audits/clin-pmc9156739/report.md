# Audit Report: clin-pmc9156739

## Target Work & Canonical Source Anchors

This audit examines Liu et al. (2022), "Multicenter phase II trial of Camrelizumab combined with Apatinib and Eribulin in heavily pretreated patients with advanced triple-negative breast cancer," in Nature Communications (DOI 10.1038/s41467-022-30569-0, PMCID PMC9156739, NCT04303741). Verification used the cached PMC JATS XML (SHA-256 prefix 2a727ec46148), the NCT04303741 ClinicalTrials.gov JSON (prefix 650360264a06), and OpenAlex metadata for all 38 DOI-bearing references.

Cross-audit metadata links co-authors Ying Lin and Jieqiong Liu as a team with clin-pmc9491115 (contingency margin and registered endpoint findings). That link served only for triage; every verdict rests strictly on primary checks of PMC9156739.

## Audited Claims & Verbatim Quotes

In Table 2 (efficacy-evaluable population, n = 44), row 9 prints "DCR 40 (87.0) 42 (90.9)", while component rows list CR 3 (6.8), PR 14 (31.8), SD 23 (52.3), and PD 4 (9.1). The preceding Results paragraph states: "Among the efficacy-evaluable population (n = 44), the ORR was 38.6% (17/44, 95% CI 24.4-54.5), the DCR was 90.9% (40/44, 95% CI 78.3-97.5)".

In Table 3 (N = 46), row 5 prints "Neutropenia 24 (52.2) 14 (30.4) 4 (8.9) 6 (13.0) 9 (19.6) 5 (10.9)". Control anchors include Table 2 row 7 ("ORR 17 (37.0) 17 (38.6)"), PLOD3 survival ("HR = 4.78, 95% CI 1.8-12.6"), and Reference 1 (Bonotto 2014, DOI 10.1634/theoncologist.2014-0002).

## Deterministic Forensic Verification

![Mechanism diagram](diagrams/mechanism.svg)

Deterministic contingency checks confirm two table impossibilities. First, in Table 2, 42 of 44 equals 95.455% (rounds to 95.5%), diverging by 4.555 percentage points from printed 90.9%. Adding 42 to 4 progressive-disease patients totals 46 (exceeding n = 44) and contradicts DCR = CR + PR + SD = 3 + 14 + 23 = 40. Second, Table 3 Grade 1 neutropenia prints 4/46 as 8.9%, whereas 4/46 equals 8.696% (rounds to 8.7%); the same 4 (8.9) cell recurs in Table 4.

Control checks reproduced cleanly: Table 2 ITT ORR (17/46 = 36.96%, printed 37.0%), the PLOD3 hazard ratio interval (4.78 within 1.8 to 12.6), and all 38 DOI-bearing references including Bonotto (2014, Jaccard 1.0).

## Counterfactual Mechanism & Sensitivity Analysis

Changing Table 2's printed count from 42 to 40 reconciles every figure: 40/44 equals 90.909% (90.9%), matching CR + PR + SD = 40, the ITT count (40), the Clopper-Pearson 95% CI (78.3 to 97.5), and Results prose (40/44). In Table 3, 4/46 rounds to 8.7% (matching leukopenia Grade 3 and constipation); 8.9% equals 4/45 (8.889%), pointing to a digit slip or undeclared denominator of 45.

## Falsification Checks & Alternative Explanations

Table 2's footnote ("Data are n (%), unless otherwise stated. Two patients discontinued study treatment before the first scheduled post-baseline assessment") confirms unweighted denominators 46 and 44. Table 3's footnote lists only laboratory abbreviations with no missing-data note. NCT04303741 matches the registered primary endpoint (ORR, n = 46), ruling out endpoint divergence. Automated parser flags on inline "95% CI" prose tokens were discarded as extraction artifacts.

## Limitations & Scope of Verdict

This audit documents two localized table discrepancies while confirming internal consistency of the primary ORR endpoint and prose DCR fraction (40/44). Patient-level data were not examined, and no inference extends beyond published arithmetic.

License and provenance: report text released under CC0-1.0, verification code under Apache-2.0, generated in antigravity-batch50.

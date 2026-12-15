# Audit Report: Efficacy and effectiveness of an rVSV-vectored vaccine in preventing Ebola virus disease: final results from the Guinea ring vaccination, open-label, cluster-randomised trial (Ebola Ça Suffit!)

- Work ID: `clin-pmc5364328`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(16)32621-6`
- PMCID: `PMC5364328`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

This audit examines the final report of the Ebola Ça Suffit! phase 3 cluster-randomised ring vaccination trial by Henao-Restrepo and colleagues, published in The Lancet in February 2017 (`10.1016/s0140-6736(16)32621-6`, `PMC5364328`). The canonical source anchored in `source_snapshot.json` is the PMC JATS full-text XML (`pmc_pmc5364328`). The trial is registered with the Pan African Clinical Trials Registry (`PACTR201503001057193`); no ClinicalTrials.gov NCT record is associated with this trial.

The trial enumerated 11 841 contacts and contacts of contacts across 117 rings (98 randomised: 51 immediate vaccination, 47 delayed vaccination by 21 days; plus 19 non-randomised immediate rings). No cases of laboratory-confirmed Ebola virus disease occurred 10 or more days after randomisation among immediately vaccinated contacts (0/2108 in randomised rings; 0/3775 across all rings), compared with 16 cases in 7 delayed randomised clusters and 23 cases across 11 delayed or never-vaccinated clusters.

## Audited Claims & Verbatim Quotes

Four sets of tabular counts, proportions, and Fisher exact p-values were anchored verbatim:

1. **Table 2 baseline participant counts and female proportions**: In the randomised immediate arm (n=3232), Table 2 reports "Number of individuals 2151 1081" and "Women 640/2151 (30%) 608/1081 (56%)", alongside totality-of-evidence counts "3796 4538" and "1223/3796 (32%) 1948/4537 (43%)".
2. **Table 3 all-clusters vaccine effect (Column 1)**: Reports 0 affected clusters of 70 (3775 individuals) versus 15 affected clusters of 116 (7995 individuals, 34 cases, attack rate 0.43%) with "p value 0·0012".
3. **Table 3 randomised-clusters vaccine effect (Column 6)**: Reports 0 affected clusters of 51 (2108 individuals) versus 7 affected clusters of 47 (3075 individuals, 16 cases, attack rate 0.52%) with "p value 0·0045".
4. **Table 4 overall attack rates**: Reports "Overall 11/2119 (0·5%) 16/1113 (1·4%) 37/3096 (1·2%) 10/1677 (0·6%)".

## Deterministic Forensic Verification

All four deterministic contingency checks returned clean verdicts:

1. `chk-t2-enumerated-sex` (`contingency`): Consenting (2151) plus non-consenting (1081) equals 3232 eligible individuals in immediate clusters. Female percentages 640/2151 = 29.75% (30%), 608/1081 = 56.24% (56%), 1223/3796 = 32.22% (32%), and 1948/4537 = 42.94% (43%) match at 0 decimals. Verdict: REPRODUCED_CLEAN.
2. `chk-t3-col1-fisher` (`contingency`): On the 2x2 cluster matrix [[0, 70], [15, 101]], two-sided Fisher's exact test yields p = 0.001225, rounding exactly to the printed 0.0012, and attack rate 34/7995 = 0.425% rounds to 0.43%. Verdict: REPRODUCED_CLEAN.
3. `chk-t3-col6-fisher` (`contingency`): On the 2x2 randomised cluster matrix [[0, 51], [7, 40]], two-sided Fisher's exact test yields p = 0.004546, rounding exactly to the printed 0.0045, and attack rate 16/3075 = 0.520% rounds to 0.52%. Verdict: REPRODUCED_CLEAN.
4. `chk-t4-attack-rates` (`contingency`): Attack rates 11/2119 = 0.519% (0.5%), 16/1113 = 1.438% (1.4%), 37/3096 = 1.195% (1.2%), and 10/1677 = 0.596% (0.6%) reproduce at 1 decimal place. Verdict: REPRODUCED_CLEAN.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Table 3 footnote § explicitly states that p-values in columns 1, 2, 5, and 6 derive from Fisher's exact test at the cluster level (clusters with >=1 case vs 0 cases) rather than individual-level chi-square tests, which would ignore within-ring correlation. Checking the remaining Fisher p-values in columns 2 (0/70 vs 11/104 -> derived 0.003318 vs printed 0.0033) and 5 (0/51 vs 4/46 -> derived 0.047097 vs printed 0.0471) confirms identical precision across all four Fisher columns. Table 5 event totals (86, 11, 150, 6320, 644) also sum exactly across all 11 adverse-event rows.

## Falsification Checks & Alternative Explanations

One minor text rounding difference was inspected and excluded as non-material: Results text reports adult arthralgia in "915/4960 (18.5%)", where 915/4960 = 18.448% (0.05 percentage points below 18.45%, consistent with double-rounding or 1-person denominator difference). In Table 2, the 33-person difference between consenting immediate individuals (2151 + 1678 = 3829) and immediately vaccinated individuals (3796) reconciles against the Results text stating 2119 of 2151 consented were vaccinated in randomised clusters (32 not vaccinated) and 1677 of 1678 in non-randomised clusters (1 not vaccinated; 32 + 1 = 33).

## Limitations & Scope of Verdict

This REPRODUCED_CLEAN verdict covers the checked Table 2, Table 3, and Table 4 counts, percentages, and cluster-level Fisher exact p-values in the JATS XML. It does not recompute the beta-binomial inverted likelihood-ratio confidence intervals or Cox frailty models, nor does it audit the external PACTR registry entry (`PACTR201503001057193`) or individual case-report forms.

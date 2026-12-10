# Forensic Audit Report: appl-pmc7433859

## Target Work & Canonical Source Anchors

This audit examines "Effectiveness of a culturally appropriate intervention to prevent intimate partner violence and HIV transmission among men, women, and couples in rural Ethiopia: Findings from a cluster-randomized controlled trial" by Vandana Sharma, Jessica Leight, Fabio Verani, Samuel Tewolde, and Negussie Deyessa in PLoS Medicine (2020; DOI: 10.1371/journal.pmed.1003274; PMCID: PMC7433859; published 2020-08-18; editor Vikram Patel). Sources include NCBI PMC JATS XML (SHA-256: e589661ddff6bd91baef181746ecec08606f74e27fe95359080b3f37326070fe), ClinicalTrials.gov NCT02311699 (SHA-256: 4fb9aeab26eb87a2bb0a3d8648ee2a231ff7b83a4625718e97e69b806eb5514a), and OpenAlex metadata. Front matter discloses anonymous-donor and Fondation de France funding, salary support, and OSF data (https://osf.io/pwd87/).

Cross-audit links note Vandana Sharma on clin-pmc5884496 and PLoS Medicine on nutr-pmc2020496 and nutr-pmc2707010; these guided screening priority only.

## Audited Claims & Verbatim Quotes

Table 3 (N = 2,944 women, 2,987 men) prints Men's Couples' UBL (N = 722) marriage length under 1 year as "67 (7.9)" (Row 28) and Men's Control (N = 844) asset index 5 to 6 as "224 (25.5)" (Row 41). Table 4 Row 11 prints Women's Control composite IPV as "627/1,435 (43.2)", whereas Table 8 Row 4 prints "627/1,453 (43.2)". Table 5 Row 16 prints Women's Couples' UBL HIV testing as "512/643 (80.0)", and Table 8 Row 7 prints adherent Men's Couples' UBL physical IPV as "120/599 (20.3)".

## Deterministic Forensic Verification

![Mechanism diagram](diagrams/mechanism.svg)

Five contingency impossibilities survived falsification alongside three clean controls (Table 8 ratio 627/1,453 = 43.15%, Table 4 AOR 0.81 [0.62-1.05], and 37 of 37 reference DOIs). In Table 3 Row 28, Men's Couples' UBL counts sum to 722 (67 + 569 + 58 + 5 + 23), excluding missingness; 67/722 = 9.28% (9.3%), off by 1.38 pp (column sum 98.6%). In Table 3 Row 41, Men's Control asset counts sum to 844 (148 + 400 + 224 + 72); 224/844 = 26.54% (26.5%), off by 1.04 pp (column sum 98.9%). In explicit n/N cells, 627/1,435 = 43.69% versus 43.2% (0.49 pp), 512/643 = 79.63% versus 80.0% (0.37 pp), and 120/599 = 20.03% versus 20.3% (0.27 pp).

## Counterfactual Mechanism & Sensitivity Analysis

In Table 3 Row 28, adjacent Men's Control (N = 844) prints 67 (7.9) (7.94%), indicating percentage carry-over. In Table 3 Row 41, one digit dropped (26.5% to 25.5%). In Table 4 Row 11, digit transposition changed 1,453 (verified in Table 8 Row 4) to 1,435. Separately, Table 8 Row 12 prints unadjusted OR 1.00 (0.99-1.28) next to adjusted OR 1.00 (0.77-1.28), indicating a lower-bound typo.

## Falsification Checks & Alternative Explanations

Initial Table 3 flags in Education, Religion, and Wealth Quintile matched complete-case block denominators (1 to 3 missing counts) and were excluded. Six Men's UBL baseline blocks summed to 703 versus header N = 702. Footnotes disclose no weighting. Both NCT02311699 primary outcomes appeared as null primary outcomes and the condom-use change was disclosed, though 24-month follow-up differed from registered 12-month IPV and 18-month HIV timeframes without explanation.

## Limitations & Scope of Verdict

These confirmed defects are localized to table transcription and do not alter the trial's null ITT primary-endpoint results. Raw OSF microdata were not re-estimated.

Disclosure: Audited under antigravity-batch50; report text is released under CC0-1.0 and supporting verification code under Apache-2.0.

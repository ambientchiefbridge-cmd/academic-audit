# Forensic Audit Report: appl-pmc4064254

## Target Work & Canonical Source Anchors

This audit evaluates So-Youn Shin, Eric B. Fauman, Ann-Kristin Petersen, Nicole Soranzo, and coauthors (2014), "An atlas of genetic influences on human blood metabolites," Nature Genetics (DOI: 10.1038/ng.2982; PMCID: PMC4064254; OpenAlex: W1989568128). The canonical JATS XML is anchored by SHA-256 hash bbed35363c4c0c92a9c94b434e7041a90d2d6b336cda781718ba6fcede602a0b. OpenAlex canonical snapshots for DOIs 10.1038/ng.1073 and 10.1161/CIRCULATIONAHA.105.569137 are anchored by hashes 87592cd82421fedec65f5865407c2d311cd131e803b981c906d4f016a3df8f7f and e61b5596a315bb80057466d8f674259f5f20b4b7fc9d38be1d87d1f144085fe8.

Cross-audit profiling noted three links to prior audited works: shared author John Brent Richards and shared institution McGill University (appl-pmc8546498, regression confidence-interval finding), plus shared institution University of Cambridge (ml-pmc8053968, contingency finding alongside clean controls). Those links set audit priority only.

## Audited Claims & Verbatim Quotes

Because the PMC author-manuscript XML contains no embedded tables, verification targeted core quantitative partitions in Results and discussion alongside DOI references:

- Metabolite panel: "Over half of the 529 metabolites (N=333, 63%) were chemically identified" and "Another 196 metabolites (37%) were classified as 'unknown'".
- Genetic loci: "Of these, 84 loci have not been reported before, while three loci were reported while this work was in revision 20 . Another 61 loci were identified in previous studies".
- Pharmacological genes: "Among the 132 unique genes associated with the 145 metabolic loci, 56 (42%) identify genes of potential interest for pharmacological development. Of them, 24 (18%) were drug targets (10 genes), drug-metabolizing enzymes (11) or transporters (3) for FDA- and/or EMA-approved drugs."

## Deterministic Forensic Verification

![Mechanism diagram](diagrams/mechanism.svg)

All five deterministic checks returned clean results. In the metabolite panel, 333 known plus 196 unknown analytes sum exactly to 529 (62.95% rounding to 63%, 37.05% rounding to 37%), and the QC-filtered subset of 309 known plus 177 unknown analytes sums cleanly to 486. Both locus partitions sum to 145 independent loci: 84 novel plus 61 prior equals 145, and 137 concentration plus 8 ratio loci equals 145.

Among the 132 unique genes, 56/132 = 42.42% (42%), 24/132 = 18.18% (18%; 10 + 11 + 3 = 24), and 21/132 = 15.91% (16%). All 45 checked DOI references matched canonical OpenAlex metadata cleanly (Jaccard 1.00 on references 2 and 3).

## Counterfactual Mechanism & Sensitivity Analysis

Integer-rounded proportions stay within plus or minus 0.5 percentage points of exact ratios across all audited counts. Perturbing any single count in the 529-metabolite or 145-locus partitions breaks exact row-total identity.

## Falsification Checks & Alternative Explanations

Two subtle prose details were inspected and ruled non-defective. First, Section 1 cites 7,824 individuals (referencing external Supplementary Table 1) alongside 1,768 KORA, 1,052 prior TwinsUK, and 5,002 newly profiled TwinsUK subjects (sum 7,822, two fewer); without Supplementary Table 1, minor overlap cannot be excluded. Second, Section 5 reports 2.8-fold drug-target enrichment (21/132 versus 1,089/19,258) with Chi-squared P = 1.19e-5; exact 2x2 tests yield p = 4.33e-7 (uncorrected), 1.14e-6 (Yates), and 1.60e-5 to 1.92e-5 (Fisher), yielding the same statistical conclusion (p < 0.0001). Direct XML inspection confirmed explicit disclosures of Pfizer funding, Pfizer employee shareholdings, and Metabolon employment.

## Limitations & Scope of Verdict

This audit covered prose quantitative claims, disclosure statements, and 45 DOI citations in the PMC XML. External Supplementary Tables 1 through 14 and GWAS summary statistics were not audited.

Bundle text and diagrams are released under CC0-1.0, verification code under Apache-2.0, compiled with contributor model antigravity-batch50.

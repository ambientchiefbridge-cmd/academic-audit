# Forensic Audit Report: appl-pmc6061876

## Target Work & Canonical Source Anchors

This audit examines "Evaluating the potential role of pleiotropy in Mendelian randomization studies" by Gibran Hemani, Jack Bowden, and George Davey Smith in Human Molecular Genetics (2018; DOI: 10.1093/hmg/ddy163; PMCID: PMC6061876; OpenAlex: W2810852503; received 2018-04-26, accepted 2018-04-30, published 2018-05-16). Canonical full-text JATS XML was retrieved from NCBI PubMed Central (SHA-256: a04c4eb47338235d72afbba768081cc0f3da28e087330f7751ebcb7184c8be0f) alongside OpenAlex bibliographic metadata for cited DOIs. No clinical trial registry applies. Funding metadata lists Wellcome Trust grant 208806/Z/17/Z and Medical Research Council grant MC_UU_12013/1.

Cross-audit priority links record Jack Bowden and George Davey Smith on appl-pmc6734942, George Davey Smith on appl-pmc8159796 and appl-pmc8546498, and the University of Bristol across those works plus nutr-pmc2020496. Those associations motivated priority review only and establish no error in PMC6061876.

## Audited Claims & Verbatim Quotes

XML inspection confirms that PMC6061876 is a methodological review covering vertical versus horizontal pleiotropy, single-instrument cis analyses, inverse-variance weighting, MR-Egger regression, outlier removal, polygenic risk scores, multivariable MR, negative controls, and mixture-of-experts frameworks. Structured elements consist of Box 1 through Box 3 and two conceptual tables: Table 1 ("Assumptions in 2SMR adapted from ref. (56)") and Table 2 ("Strategies for combining different MR methods in different contexts"). Neither table reports empirical counts, percentages, confidence intervals, or p-values.

Five verbatim reference entries were anchored for deterministic verification: Ref. 1 (Davey Smith and Ebrahim 2003, 10.1093/ije/dyg070), Ref. 2 (Davey Smith and Hemani 2014, 10.1093/hmg/ddu328), Ref. 3 (MacArthur et al. 2017, 10.1093/nar/gkw1133), Ref. 4 (Visscher et al. 2017, 10.1016/j.ajhg.2017.06.005), and Ref. 5 (Hartwig et al. 2016, 10.1093/ije/dyx028).

## Deterministic Forensic Verification

![Mechanism diagram](diagrams/mechanism.svg)

Automated screening parsed both conceptual tables and scanned body prose for contingency margins, regression confidence interval anomalies, NHST recalculation mismatches, and summary-statistic anomalies; zero empirical tables or quantitative leads existed. Out of 90 DOI-bearing references, 50 were checked against OpenAlex with zero mismatches. All five anchored deterministic citation checks (cite_ref1 through cite_ref5) achieved exact title Jaccard similarity of 1.0 and verified author surname overlap, reproducing cleanly.

## Counterfactual Mechanism & Sensitivity Analysis

Because the article presents no original empirical summary tables, confidence intervals, or inferential test statistics, numerical table-margin sensitivity bounds do not apply. For bibliographic verification, any single-character DOI typo or mismatched author-title pairing would reduce title Jaccard overlap below threshold or break surname intersection. Every tested DOI resolved cleanly to its cited publication without redirect ambiguity or metadata drift.

## Falsification Checks & Alternative Explanations

Full-text inspection ruled out empirical tables embedded inside boxed text or narrative paragraphs. Mentions of simulated pleiotropy scenarios summarize prior published methods (such as MR-MoE) rather than presenting new empirical outputs. OpenAlex indexing of compound surnames ("Davey Smith" stored under "Smith") did not affect verification because co-author surnames and full titles matched verbatim.

## Limitations & Scope of Verdict

This clean verdict is limited to verifiable claims in the published JATS XML and the 50 audited DOI-bearing references. It does not audit unindexed appendix derivations, external software repositories, or the remaining 40 unchecked references.

Disclosure: Audited under antigravity-batch50; report text is released under CC0-1.0 and supporting verification code under Apache-2.0.

# Forensic Audit Report: appl-pmc5711966

## Target Work & Canonical Source Anchors

This audit examines "Recent Developments in Mendelian Randomization Studies" by Jie Zheng, Denis A. Baird, Maria Carolina Borges, Jack Bowden, Gibran Hemani, Philip Haycock, David M. Evans, and George Davey Smith in Current Epidemiology Reports (2017; DOI: 10.1007/s40471-017-0128-6; PMCID: PMC5711966; OpenAlex: W2768238915; published 2017-11-22). Canonical JATS XML was retrieved from NCBI PubMed Central (SHA-256: fa8b3d8b95efc21780001a6293d5ae176a060b0af2693cec4590e19e7e7e5b3a) alongside OpenAlex metadata for cited DOIs. No clinical trial registry applies. Back-matter disclosures report Medical Research Council grants MC_UU_12013/1, MC_UU_12013/4, MR/P014054/1, and MR/N501906/1, Cancer Research UK grant C52724/A20138, and Australian Research Council grant FT130101709, and all eight authors declare no conflicts of interest.

Cross-audit priority links note Jack Bowden and George Davey Smith on appl-pmc6734942, George Davey Smith on appl-pmc8159796 and appl-pmc8546498, and the University of Bristol across those works plus nutr-pmc2020496. Those links motivated screening only and imply no defect in PMC5711966.

## Audited Claims & Verbatim Quotes

XML inspection confirms that PMC5711966 is a narrative methodological review containing four descriptive tables: Table 1 ("Recent Mendelian randomization studies"), Table 2 ("Potential pitfalls in the interpretation of MR Studies and suggestions for dealing with these"), Table 3 ("Databases and bioinformatic toolkits for performing MR"), and Table 4 ("Methods for dealing with limitations of MR"). None reports primary empirical counts, contingency margins, confidence intervals, or p-values. The single inline numeric remark summarizes an external figure (~8% of GWAS Catalog hits at p < 1e-5 relating to disease progression).

Five verbatim reference entries were anchored for deterministic citation verification: Ref. 2 (Lawlor et al. 2008, 10.1002/sim.3034), Ref. 4 (Holmes et al. 2017, 10.1038/nrcardio.2017.78), Ref. 5 (Wurtz et al. 2016, 10.1016/j.jacc.2015.12.060), Ref. 6 (Ference et al. 2015, 10.1016/j.jacc.2015.02.020), and Ref. 8 (Cohen et al. 2006, 10.1056/NEJMoa054013).

## Deterministic Forensic Verification

![Mechanism diagram](diagrams/mechanism.svg)

Automated parsers examined all four tables and body text for contingency margins, confidence interval anomalies, NHST mismatches, and summary-statistic signatures; zero quantitative leads appeared. Out of 79 DOI-bearing references, 50 were checked against OpenAlex with zero mismatches. All five anchored deterministic citation checks (cite_ref1 through cite_ref5) achieved exact title Jaccard similarity of 1.0 and verified author surname overlap, reproducing cleanly.

## Counterfactual Mechanism & Sensitivity Analysis

Because the review reports no original empirical tables or inferential statistics, table-margin and Wald-interval perturbation checks do not apply. For reference integrity, any misassigned DOI, mistyped suffix, or wrong author attribution would break title Jaccard parity or surname intersection against OpenAlex. Each tested DOI resolved accurately to its cited publication.

## Falsification Checks & Alternative Explanations

Inspection of all four tables confirmed that they summarize external studies, databases, and statistical methods rather than primary data. Minor typographical slips in the opening paragraph ("reserve causation" and "casual relationships") and shortened author parsing in Ref. 4 ("Davey SG") represent copyediting artifacts rather than quantitative or bibliographic errors. Funding and conflict-of-interest declarations are complete.

## Limitations & Scope of Verdict

This clean verdict covers the published JATS XML, four descriptive tables, disclosures, and 50 audited DOI references. It does not audit the remaining 29 unchecked DOI references, non-DOI citations, or statistical analyses inside external studies cited in Table 1.

Disclosure: Audited under antigravity-batch50; report text is released under CC0-1.0 and supporting verification code under Apache-2.0.

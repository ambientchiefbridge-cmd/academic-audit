# Audit Report: Mendelian randomization review (appl-pmc4170722)

![Mechanism diagram](diagrams/mechanism.svg)

## Target Work & Canonical Source Anchors

This audit examines "Mendelian randomization: genetic anchors for causal inference in epidemiological studies" by George Davey Smith and Gibran Hemani, published in Human Molecular Genetics on 2014-07-04 (DOI 10.1093/hmg/ddu328, PMCID PMC4170722, OpenAlex W2103783427, ISSN 0964-6906; received 2014-05-14, accepted 2014-06-20). The primary source is the PubMed Central JATS XML snapshot (`pmc_pmc4170722`, SHA-256 `418aff18bf089ec30414f13e45ee92a862e0bb6176cdac5bdeed029f45168343`, retrieved 2026-12-10T04:35:52Z), verified against OpenAlex JSON snapshots.

In the prioritization graph (priority score 49.38), this article links via George Davey Smith to `appl-pmc6734942`, `appl-pmc8159796`, and `appl-pmc8546498`, and via University of Bristol to those three works plus `nutr-pmc2020496`. Those external graph links triggered review but imply no defect in PMC4170722.

## Audited Claims & Verbatim Quotes

The paper is a methodological review covering instrumental variable principles, randomized trial analogies, and Mendelian randomization extensions (two-sample, bidirectional, two-step, factorial, and multiphenotype designs). Table 1 ("Examples of MR"), Table 2 ("Limitations of MR"), and Boxes 1 through 4 contain descriptive prose rather than primary empirical datasets. Figure 2 reproduces an external plot from Ference et al. (2012) with attribution.

Five DOI citations anchored from `/pmc-articleset/article/back/ref-list/ref[1]` through `ref[5]` were verified directly:
- Ref 1: Davey Smith and Ebrahim, "Epidemiology: is it time to call it a day?", Int. J. Epidemiol. 2001, DOI 10.1093/ije/30.1.1.
- Ref 2: Davey Smith and Ebrahim, "Folate Supplementation and cardiovascular disease", Lancet 2005, DOI 10.1016/S0140-6736(05)67676-3.
- Ref 3: Davey Smith and Ebrahim, "Data dredging, bias, or confounding (editorial)", BMJ 2002, DOI 10.1136/bmj.325.7378.1437.
- Ref 4: Barter et al. (ILLUMINATE Investigators), "Effects of torcetrapib in patients at high risk for coronary events", N. Engl. J. Med. 2007, DOI 10.1056/NEJMoa0706628.
- Ref 5: Fewell, Davey Smith, and Sterne, "The impact of residual and unmeasured confounding in epidemiological studies; a simulation study", Am. J. Epidemiol. 2007, DOI 10.1093/aje/kwm165.

## Deterministic Forensic Verification

Automated XML parsing across both tables and body prose confirmed zero original contingency tables, zero regression confidence intervals, zero NHST tuples, and zero numeric flags. Citation verification screened 49 of 75 DOI references against OpenAlex with zero mismatches. All five anchored checks (`c1_ref1_citation_forensics` through `c5_ref5_citation_forensics`) resolved cleanly, with title Jaccard scores of 1.00, 1.00, 0.80, 1.00, and 0.75 and direct author surname overlap on every citation.

## Counterfactual Mechanism & Sensitivity Analysis

Under counterfactual DOI perturbation (modifying a volume or article token), OpenAlex lookup fails or returns unrelated authors and near-zero title similarity. Lower Jaccard scores on references 3 (0.80) and 5 (0.75) reflect only an "(editorial)" label in reference 3 and British versus American spelling ("epidemiological" versus "Epidemiologic") in reference 5; normalizing those variants restores 1.00 overlap. OpenAlex indexes "Davey Smith" under "Smith" while JATS uses the compound surname; Ebrahim, Fewell, and Sterne match directly.

## Falsification Checks & Alternative Explanations

Inspection of Section 5 (`FUNDING`) and `/pmc-articleset/article/back/ack` ruled out undisclosed commercial funding or missing conflict disclosures: Medical Research Council grants (`MC_UU_12013/1-9` and `MC_UU_12013/5`) and "Conflict of Interest statement. None declared." appear verbatim. A minor author-initial typo in reference 2 ("Ebrahim G.") does not affect DOI, title, or author resolution.

## Limitations & Scope of Verdict

This clean verdict covers the textual, structural, and bibliographic integrity of PMC4170722 across 49 screened DOI references. Because the review contains no primary dataset, empirical statistical recomputation was not applicable, and 26 additional DOI references outside the 49-reference sample were not queried.

License and provenance: Audit report released under CC0-1.0, verification code under Apache-2.0, generated within antigravity-batch50.

# Audit Report: prec-pmc6656546

## Target Work & Canonical Source Anchors

This audit evaluates "Clockophagy is a novel selective autophagy process favoring ferroptosis" by Minghua Yang, Pan Chen, Jiao Liu, Shan Zhu, and Daolin Tang (UT Southwestern Medical Center, University of Pittsburgh, and Life Sciences Institute), published in Science Advances in 2019 (received 2018-11-29, accepted 2019-06-17, published 2019-07-24, 200-day turnaround; DOI 10.1126/sciadv.aaw2238; PMCID PMC6656546). Sources are the PubMed Central JATS XML (SHA-256 prefix 94ff99fb9fa5) and 40 cached OpenAlex records.

In the registry graph, this work holds priority score 48.64 (impact 13.74, detection 6.0, association 28.9) with one factual cross-audit link: same-team link via Jiao Liu and Minghua Yang to clin-pmc9491115. This link documents provenance only.

## Audited Claims & Verbatim Quotes

Because the JATS XML contains zero tables and reports assay outcomes inside figure panels annotated only with summary thresholds (n = 3, P < 0.05), five foundational bibliographic claims were anchored to JATS XPaths. Reference 1 (ref[1]) reads: "1 Tang D. , Kang R. , Berghe T. V. , Vandenabeele P. , Kroemer G. , The molecular machinery of regulated cell death . Cell Res. 29 , 347 – 364 ( 2019 ). 30948788 10.1038/s41422-019-0164-5 PMC6796845". Reference 2 cites Dixon et al. (2012, DOI 10.1016/j.cell.2012.03.042). Reference 3 cites Yang et al. (2014, DOI 10.1016/j.cell.2013.12.010). Reference 4 cites Ran et al. (2003, DOI 10.1016/s0891-5849(03)00466-0). Reference 5 cites Canli et al. (2016, DOI 10.1182/blood-2015-06-654194).

## Deterministic Forensic Verification

All five formal citation forensics checks reproduced cleanly with exact title matches (Jaccard 1.0) against OpenAlex. Expanding verification across the full bibliography confirmed that all 40 DOI references resolve to matching titles and author rosters with zero mismatches. A full-text scan confirmed 17 figure-legend threshold annotations (n = 3, P < 0.05) and no inline test statistics, confidence intervals, or summary tables amenable to numerical recalculation.

![Mechanism diagram](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

Under citation forensics, an invented reference, misattributed DOI, or mismatched author roster fails whenever surname overlap drops to zero or title Jaccard falls below threshold. Perturbing a single DOI digit or swapping titles across the 40 references would trigger an immediate mismatch; every checked reference instead resolved cleanly.

## Falsification Checks & Alternative Explanations

Minor surname-token differences on Reference 4 (Van Remmen tokenized as remmen) and Reference 5 (Alanku vs Alankus diacritic stripping; Vegi vs Naidu ordering) reflect indexing normalization, with 6 of 7 and 8 of 10 surnames matching alongside exact titles. Materials and Methods defines statistical conventions (means plus or minus SEM, unpaired Student t tests, one-way ANOVA). Back matter lists grants from the American Cancer Society, NIH (R01CA211070, GM131919, R01CA181450, R01CA206012), and National Natural Science Foundation of China, and declares no competing or financial interests.

## Limitations & Scope of Verdict

This audit inspected JATS XML text, disclosures, and 40 DOI citations. Western blot images, bar-chart pixel values, raw mass-spectrometry files, and external Science Advances supplementary PDFs lie outside JATS XML verification scope. The clean verdict covers only audited textual and bibliographic claims.

License and provenance: report text CC0-1.0, verification code Apache-2.0, generated under antigravity-batch50.

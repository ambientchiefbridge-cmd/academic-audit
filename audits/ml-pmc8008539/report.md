# Audit Report: The PRISMA 2020 statement (ml-pmc8008539)

![Mechanism diagram](diagrams/mechanism.svg)

## Target Work & Canonical Source Anchors

This audit evaluates "The PRISMA 2020 statement: an updated guideline for reporting systematic reviews" by Matthew J. Page, Joanne E. McKenzie, Patrick M. Bossuyt, Isabelle Boutron, David Moher, and co-authors, published in Systematic Reviews on 2021-03-29 (DOI 10.1186/s13643-021-01626-4, PMCID PMC8008539, ISSN 2046-4053). The primary source is the PubMed Central JATS XML snapshot (`pmc_pmc8008539`, SHA-256 `01afc631bdc4e53732d5f638f461a73dc89a3183f1586d39994231d2a8ae6b77`, retrieved 2026-12-10T04:36:34Z), cross-checked against OpenAlex canonical JSON snapshots.

In the prioritization graph (priority score 49.47), this work links via senior author David Moher to four previously audited works (`clin-pmc4921029`, `nutr-pmc2707010`, `nutr-pmc2714672`, and `nutr-pmc2844943`) with prior statistical findings. Those external graph links triggered review but imply no defect in PMC8008539.

## Audited Claims & Verbatim Quotes

PRISMA 2020 is a consensus reporting guideline containing a 27-item main checklist (Table 1), a 12-item abstract checklist (Table 2), a summary points table, and two explanatory boxes. Its development paragraph (`/pmc-articleset/article/body/sec[1]/p`) states: "Systematic review methodologists and journal editors were invited to complete the online survey (110 of 220 invited responded)" and notes feedback from 15 of 22 invited systematic reviewers. No table reports empirical patient cohorts, contingency counts, confidence intervals, or p-values.

Five DOI citations anchored from `/pmc-articleset/article/back/ref-list/ref[1]` through `ref[5]` were audited directly:
- Ref 1: Gurevitch et al., "Meta-analysis and the science of research synthesis", Nature 2018, DOI 10.1038/nature25753.
- Ref 2: Gough et al., "Clarifying differences between reviews within evidence ecosystems", Syst Rev 2019, DOI 10.1186/s13643-019-1089-2.
- Ref 3: Moher, "Reporting guidelines: doing better for readers", BMC Med 2018, DOI 10.1186/s12916-018-1226-0.
- Ref 4: Moher et al., PRISMA 2009 statement, Ann Intern Med 2009, DOI 10.7326/0003-4819-151-4-200908180-00135.
- Ref 5: Moher et al., PRISMA 2009 statement, BMJ 2009, DOI 10.1136/bmj.b2535.

## Deterministic Forensic Verification

Automated parsing of all three XML tables confirmed zero summary decimal statistics, zero contingency tables, zero regression intervals, and zero NHST tuples. Reference screening verified 50 of 64 DOI-bearing references against OpenAlex with zero mismatches. All five anchored checks (`c1_ref1_citation_forensics` through `c5_ref5_citation_forensics`) resolved cleanly with complete surname overlap (4/4, 3/3, 1/1, 4/4, and 4/4) and title Jaccard similarity of 1.00 for references 1 through 4 and 0.90 for reference 5 (where JATS concatenated "PRISMA Group" into the title string).

## Counterfactual Mechanism & Sensitivity Analysis

Under counterfactual perturbations of any audited DOI (such as digit transposition or suffix substitution), OpenAlex lookup either fails to resolve or returns zero surname overlap and near-zero title similarity. Stripping the JATS group-author prefix from reference 5 raises its title Jaccard from 0.90 to 1.00, confirming XML tag serialization rather than bibliographic error.

## Falsification Checks & Alternative Explanations

Simultaneous co-publication of reporting guidelines across multiple journals (visible in references 4 and 5 for PRISMA 2009 in Annals of Internal Medicine and BMJ, and true for PRISMA 2020) was accounted for so co-published DOIs were not misclassified as mismatches. Back-matter disclosures (`/pmc-articleset/article/back/notes[2]` and `notes[3]`) explicitly report fellowship funding and editorial board roles at Systematic Reviews, BMJ, PLOS Medicine, and Journal of Clinical Epidemiology alongside non-involvement in peer review.

## Limitations & Scope of Verdict

This clean verdict covers the JATS XML text, checklist tables, conflict disclosures, and 50 sampled DOI citations of PMC8008539. It does not audit the external PRISMA 2020 survey dataset (reference 35) or the 14 DOIs outside the 50-reference sample.

License and provenance: Audit report released under CC0-1.0, verification code under Apache-2.0, generated within antigravity-batch50.

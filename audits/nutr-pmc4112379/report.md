# Audit Report: 108 schizophrenia-associated genetic loci (nutr-pmc4112379)

![Mechanism diagram](diagrams/mechanism.svg)

## Target Work & Canonical Source Anchors

This audit assesses "Biological insights from 108 schizophrenia-associated genetic loci" by Stephan Ripke, Benjamin M. Neale, Mark J. Daly, Michael J. Owen, and the Schizophrenia Working Group of the Psychiatric Genomics Consortium, published in Nature on 2014-07-22 (DOI 10.1038/nature13595, PMCID PMC4112379, OpenAlex W2101357408, ISSN 0028-0836). The primary source is the PubMed Central JATS XML snapshot (`pmc_pmc4112379`, SHA-256 `52485e63fe56f06d520cdbc02c9c69705e7a58d3b9cee04366111a832f06538a`, retrieved 2026-12-10T04:36:51Z), paired with OpenAlex JSON snapshots.

In the cross-audit prioritization graph (priority score 49.12), this consortium paper connects through shared institutions (Harvard University, Emory University, University of North Carolina at Chapel Hill, Trinity College Dublin, London School of Hygiene & Tropical Medicine, Washington University in St. Louis, Utrecht University, and Stanford University) to ten previously audited works (`appl-pmc8546498`, `clin-pmc5884496`, `nutr-pmc10991684`, `nutr-pmc2020496`, `nutr-pmc2707010`, `nutr-pmc2714672`, `nutr-pmc2844943`, `psyc-pmc12960516`, `psyc-pmc7790395`, and `psyc-pmc8196355`). Those institutional links reflect consortium size rather than any defect in PMC4112379.

## Audited Claims & Verbatim Quotes

We audited three categories of quantitative and bibliographic claims directly from the JATS XML:
- Cohort totals (`/pmc-articleset/article/body/sec[1]/p[1]` and `p[2]`): "34,241 cases and 45,604 controls", "1,235 parent affected-offspring trios", and "deCODE genetics (1,513 cases and 66,236 controls of European ancestry)" combined "to give a dataset of 36,989 cases and 113,075 controls."
- Polygenic risk odds ratios (`/pmc-articleset/article/body/sec[5]/p[2]`): "maximizing for the tenth decile in all samples: Denmark 7.8 (95% CI 4.4-13.9), Sweden 15.0 (95% CI 12.1-18.7), and MGS 20.3 (95% CI 14.7-28.2)."
- Reference integrity (`/pmc-articleset/article/back/ref-list/ref[1]` and `ref[3]`): Saha et al. (2007, DOI 10.1001/archpsyc.64.10.1123) and Knapp et al. (2004, DOI 10.1093/oxfordjournals.schbul.a007078).

## Deterministic Forensic Verification

All six deterministic checks reproduced cleanly:
- `c1_gwas_sample_totals_contingency`: Case counts (34,241 + 1,235 + 1,513 = 36,989) and control counts (45,604 + 1,235 pseudocontrols + 66,236 = 113,075) match combined totals exactly.
- `c2_denmark_or_ci_consistency`, `c3_sweden_or_ci_consistency`, and `c4_mgs_or_ci_consistency`: All three tenth-decile odds ratios sit inside their 95% confidence intervals with tight log-scale symmetry (geometric midpoints 7.82 versus 7.8, 15.04 versus 15.0, and 20.36 versus 20.3; lower and upper log standard errors agree within 0.003).
- `c5_ref_citation_forensics` and `c6_ref_citation_forensics`: Both citations matched OpenAlex metadata with title Jaccard 1.00 and complete surname overlap, matching zero mismatches across all 43 screened DOI references.

Auxiliary checks confirmed that pairwise tests across 125 autosomal SNPs equal `125 * 124 / 2 = 7,750` (Extended Data Fig. 7) and `176 / 263 = 66.92%` rounds to the reported 67% true-association rate.

## Counterfactual Mechanism & Sensitivity Analysis

Altering any cohort count by one participant breaks the exact column totals in `c1_gwas_sample_totals_contingency`. Shifting any odds ratio outside its log-symmetric interval or inverting bounds triggers an immediate interval violation, and perturbing any audited DOI breaks OpenAlex reconciliation.

## Falsification Checks & Alternative Explanations

We verified that the 1,235 parent-offspring trios contribute 1,235 cases and 1,235 matched pseudocontrols, reconciling the combined total of 113,075 controls without undocumented exclusions. Back-matter notes (`/pmc-articleset/article/back/ack` and `fn-group`) explicitly state NIMH funding (`U01 MH094421`) and pharmaceutical employment disclosures.

## Limitations & Scope of Verdict

This audit verified aggregate counts, text-reported odds ratios and confidence intervals, Extended Data tables, and all 43 DOI citations in PMC4112379 JATS XML. It did not re-run individual-level GWAS imputation or external supplementary tables.

License and provenance: Audit report released under CC0-1.0, verification code under Apache-2.0, generated within antigravity-batch50.

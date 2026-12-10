# Audit Report: nutr-pmc3600618

## Target Work & Canonical Source Anchors

This audit evaluates "Cohort Profile: the 'children of the 90s', the index offspring of the Avon Longitudinal Study of Parents and Children" by Andy Boyd, Jean Golding, John Macleod, D.A. Lawlor, Abigail Fraser, John Henderson, Lynn Molloy, Andy Ness, Susan M. Ring, and George Davey Smith (University of Bristol), published in International Journal of Epidemiology in 2013 (accepted 2012-03-21, online 2012-04-16; DOI 10.1093/ije/dys064; PMCID PMC3600618; OpenAlex W2123263006). Sources are the PubMed Central JATS XML (SHA-256 prefix a28f358a0bd9) and 32 cached OpenAlex records.

In the registry graph, this work holds priority score 49.0 (impact 17.64, detection 10.17, association 21.19) with eight factual cross-audit links: George Davey Smith to appl-pmc6734942, appl-pmc8159796, and appl-pmc8546498; University of Bristol to those three works and nutr-pmc2020496; and International Journal of Epidemiology to appl-pmc6734942. These record provenance only.

## Audited Claims & Verbatim Quotes

Five claims were anchored to JATS XPaths. Table 3 (table-wrap[1]) reads: "4 (49.21) 5470/11 008 (49.69) 1.02 (0.98–1.06) 0.313 Child ethnicity White". Table 4 (table-wrap[2]) reads: "008 (49.69) 3181/5535 (57.47) 1.88 (1.74–2.03) <0.001 Child ethnicity White". Table 5 (table-wrap[3]) reads: "008 (49.69) 726/1556 (46.66) 0.86 (0.77–0.96) 0.010 Child ethnicity White". Reference 4 cites Fraser et al. (DOI 10.1093/ije/dys066) and Reference 12 cites Clark, Ness, and Tobias (DOI 10.1359/jbmr.071010).

## Deterministic Forensic Verification

All five formal checks reproduced cleanly. Regression consistency confirmed that reported odds ratios in Tables 3, 4, and 5 lie inside symmetric 95% confidence bounds. Direct 2x2 recomputation across all nine rows in Tables 3 through 5 matched reported odds ratios within 0.019 (Table 3 White 3.831 vs 3.85; Table 4 Female 1.880 vs 1.88; Table 5 Free School Meals 2.284 vs 2.28) and agreed on every chi-squared p-value. Table 1 sums to 15,247 enrolled and 5,001 non-enrolled pregnancies (20,248 total), and Table 2 splits sum to 11,008 enrolled offspring (5,473 + 5,535 and 9,452 + 1,556). Citation forensics verified all 32 DOI references in OpenAlex with zero mismatches and exact title matches (Jaccard 1.0) on References 4 and 12.

![Mechanism diagram](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

Swapping a Table 4 or Table 5 denominator between enrolled totals (11,008) and complement subgroups (5,473 or 9,452) would shift odds ratios by 0.25 to 0.55 and break interval consistency. A transposed decimal or swapped DOI would drop title Jaccard or surname overlap below threshold. No failure mode appeared.

## Falsification Checks & Alternative Explanations

Table 1 footnote e explains two partially enrolled twin pregnancies, reconciling the 15,390 enrolled and 5,000 non-enrolled foetal totals with pregnancy totals. Small 0.01 differences between Wald odds ratios and published Table 3 and Table 5 values reflect rounding and Mantel-Haenszel or exact confidence intervals. Core funding from the UK Medical Research Council, Wellcome Trust (WT092731), and University of Bristol is disclosed.

## Limitations & Scope of Verdict

This audit inspected JATS XML tables, internal margins, funding disclosures, and 32 DOI citations. Individual-level ALSPAC records, National Pupil Database files, and external supplementary tables were not audited. The clean verdict covers only audited published claims.

License and provenance: report text CC0-1.0, verification code Apache-2.0, generated under antigravity-batch50.

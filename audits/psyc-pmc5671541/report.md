# Audit Report: psyc-pmc5671541

Overall Verdict: REPRODUCED_CLEAN

All auditable quantitative demographic summaries in Aine et al. (2017) pass deterministic GRIM, GRIMMER, bounded integer MILP (SPRITE), and contingency verification against the canonical PubMed Central XML source. Because this article primarily describes the COBRE Phase I multimodal neuroimaging dataset and summarizes previously published project results rather than reporting primary hypothesis test statistics, the audited numerical surface consists of the baseline cohort demographics, sex counts, genotyping chip allocations, and sample counts across neuroimaging modalities.

## Target Work & Canonical Source Anchors

- Title: Multimodal Neuroimaging in Schizophrenia: Description and Dissemination
- Authors: Cheryl J. Aine, H. Jeremy Bockholt, Juan Bustillo, José M. Cañive, Arvind Caprihan, Charles Gasparovic, Faith M. Hanlon, Jon M. Houck, Rex Eugene Jung, John Lauriello, Jingyu Liu, Andrew R. Mayer, Nora Irma Perrone-Bizzozero, Stefan Posse, Julia M. Stephen, Jessica A. Turner, Vincent P. Clark, and Vince D. Calhoun (18 authors; zero JATS editor entries)
- Journal: Neuroinformatics (published online 2017-08-15)
- Identifiers: PMCID PMC5671541, PMID 28812221, DOI 10.1007/s12021-017-9338-9, OpenAlex W2747936636
- Canonical JATS XML SHA-256: df9ad6e16422aa7c090a1b7408cf044dcd9cebcf48179c5013bda294f8ab4585
- Canonical OpenAlex JSON SHA-256: 6bb91c6c301fc483a7ea8c3668bf6d7575839a5c19193f9a8ebec70925c144de
- Priority Profile Links: Zero confirmed findings and zero clean links among the seven linked works in priority_profile.json; all seven comparator identifiers remain un-audited in the repository catalog.

## Audited Claims & Verbatim Quotes

In the Methods and Results demographic paragraph at //body/sec[2]/sec[1]/p[4], the authors state:
"SP and HC groups were similar in age (37.9 ± 14 vs. 37.5 ± 11.8) and male/female proportion (81/19 vs. 72/26), respectively. The SPs had been chronically ill (age of first psychotic symptoms 21.2 ± 8) and had lower education compared to HCs (3.8 ± 1.4 vs. 4.6 ± 1.3, respectively; 3 = high school graduate or equivalent, 4 = some college)."

In the Introduction at //body/sec[1]/p[2], the cohort recruitment goal is stated as:
"The multimodal data to be released were acquired across four hypothesis-driven projects with a goal of imaging the same sample of approximately 200 volunteers within each project. This included 100 patients with schizophrenia (SPs) and 100 healthy controls (HCs)."

In the genotyping section at //body/sec[2]/sec[7]/p, the authors report:
"Saliva was collected from 100 SP and 100 HC subjects. Of these, 84 samples were genotyped using Illumina’s HumanOmni Quad 1 M Beadchips (Illumina, San Diego) spanning 1,140,419 SNPs and the rest were genotyped using Illumina’s HumanOmni Quad 5 M beadchips containing about 5 million SNPs and two samples were genotyped in both arrays."

## Deterministic Forensic Verification

![Verification summary diagram for PMC5671541](diagrams/mechanism.svg)

All ten base-branch kernel checks execute cleanly without mathematical or distributional inconsistencies:

1. Sex proportion contingency (chk-sex-proportion-contingency): The reported male/female counts yield exact group totals of N_SP = 81 + 19 = 100 and N_HC = 72 + 26 = 98 (total N = 198; 153 males, 45 females). The 2x2 contingency test computes uncorrected Pearson chi-square = 1.5983 (p = 0.20615), Yates-corrected chi-square p = 0.27368, and two-sided Fisher exact p = 0.23696. This confirms no statistically significant sex imbalance and matches the authors' statement that the groups were similar in male/female proportion.
2. Age and symptom-onset GRIM and GRIMMER checks (chk-sp-age-grimmer, chk-hc-age-grimmer, chk-sp-onset-grimmer): With N_SP = 100 and N_HC = 98, all reported means and standard deviations produce valid integer witnesses under sample standard deviation rounding. For SP age (37.9 +- 14), exact integer sum = 3,785 and exact SD = 13.50 satisfy one-decimal mean and zero-decimal SD rounding. For HC age (37.5 +- 11.8), integer sum = 3,671 and exact SD = 11.7501 satisfy one-decimal rounding. For SP onset age (21.2 +- 8), integer sum = 2,115 and exact SD = 7.50 satisfy zero-decimal SD rounding. An independent two-sample Welch t-test on the reported age summary moments gives t = 0.2175 (p = 0.8280), consistent with the reported group similarity.
3. Ordinal education GRIM, GRIMMER, and bounded MILP checks (chk-sp-edu-grim, chk-hc-edu-grim, chk-sp-edu-grimmer, chk-hc-edu-grimmer, chk-sp-edu-sprite, chk-hc-edu-sprite): Both education scores (3.8 +- 1.4 for SP, 4.6 +- 1.3 for HC) pass GRIM and GRIMMER granularity bounds. Because the text defines categories 3 and 4 as high school graduate and some college on an integer ordinal scale, HiGHS MILP (SPRITE) feasibility checks were run on [1, 7] and return exact feasible histograms ({1: 1, 2: 1, 3: 72, 6: 26} for SP; {1: 11, 5: 87} for HC). A two-sample Welch t-test on education yields t = -4.1677 (p = 0.000046), confirming the reported difference.

## Counterfactual Mechanism & Sensitivity Analysis

To account for ambiguity in the unprinted upper endpoint of the education coding scale, SPRITE MILP sensitivity sweeps were evaluated across integer domains [1, 5], [1, 6], [1, 7], [1, 8], [0, 6], and [0, 7] for both SP (N = 100) and HC (N = 98). Every domain yielded exact feasible integer histograms, demonstrating that the reported education moments do not depend on a single upper-bound assumption. Similarly, repeating HC demographic GRIM/GRIMMER checks at the nominal target size N = 100 instead of the sex-count denominator N = 98 also remains mathematically feasible.

## Falsification Checks & Alternative Explanations

Several cross-section reporting variations and minor editorial discrepancies were tested against alternative explanations and confirmed not to trigger base-branch defect thresholds:

- Cohort count variations across modalities: Table 1 lists Structural MRI as "HC = 200 SP = 224 (2 scans each)" and Project 1 Resting State fMRI as HC = 94, SP = 115, whereas //body/sec[2]/sec[8]/sec[4]/sec[2]/p reports "1H-MRS data analyzed for 156 subjects" (versus HC = 69, SP = 62 in Table 1, summing to 131). The text qualifies cohort enrollment as "approximately 100" and "up to 100", indicating that Table 1 sMRI counts reflect multi-scan totals and subgroup neuroimaging counts vary by scan availability and artifact quality control.
- Fig. 6 caption significance inequality: The Fig. 6 legend writes "static FNC effects at alpha > 0.001 level" next to "dynamic FNC effects at the alpha <= 0.001 level." This inverted inequality symbol reflects an editorial typographical error in a figure legend adapted from Cetin et al. (2014) rather than a numerical NHST mismatch, as no test statistic tuple is reported in the text.
- MLSP competition count discrepancy: Section 2.9.2 reports "291 investigators and 2087 entries" while the Summary at //body/sec[2]/sec[10]/p[3] describes "over 2200 participants." This wording conflates cumulative entries with competitor headcounts and is not a contingency or statistical estimation failure.

## Limitations & Scope of Verdict

This paper functions primarily as a dataset descriptor and multi-project narrative overview rather than a primary inferential report. No numerical test statistics (t, F, r, chi-square) with degrees of freedom and exact p-values, regression parameter tables, or ClinicalTrials.gov registry identifiers appear in the canonical XML. Public supplementary file Table 2 (31,233 bytes DOCX from Springer) was fetched and inspected, confirming it contains an 82-row bibliography of COBRE-based publications rather than numerical summary tables. Microarray, MRI, and MEG raw files reside behind COINS portal registration (http://coins.mrn.org/dx) and were not re-executed in sandboxed analysis. Consequently, the REPRODUCED_CLEAN verdict applies strictly to the audited baseline demographic statistics and contingency counts presented in the article text.

## License & AI-Assistance Disclosure

All audit metadata, provenance snapshots, and diagrams in this bundle are dedicated to the public domain under CC0-1.0. Any verification or analysis scripts produced alongside this audit are licensed under Apache-2.0. This audit was drafted with assistance from antigravity-hourly and verified against canonical public XML and OpenAlex API records using deterministic Python verification kernels.

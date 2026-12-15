# Audit Report: Prenatal exome sequencing analysis in fetal structural anomalies detected by ultrasonography (PAGE): a cohort study

- Work ID: `nutr-pmc6386638`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(18)31940-8`
- PMCID: `PMC6386638`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target is the 2019 prospective cohort study of prenatal whole-exome sequencing (PAGE) in 610 fetuses with ultrasound-detected structural anomalies, published in The Lancet (DOI 10.1016/s0140-6736(18)31940-8; PMCID PMC6386638). The canonical anchor is the NCBI PMC JATS full-text XML (`pmc_pmc6386638`), recorded with its SHA-256 hash in `source_snapshot.json`. No ClinicalTrials.gov identifier is present because PAGE is an observational cohort study.

All audited figures come from the JATS XML Abstract, Methods, Results, Figure 2 caption, and Tables 1 and 2.

## Audited Claims & Verbatim Quotes

Four deterministic contingency checks verify the pre-WES exclusion audit, pregnancy outcome breakdown, survival-stratified diagnostic yield Fisher test, and inheritance classification of diagnostic variants. In Results (`cesec80`), the exclusion review states: "retrospective review of 564 eligible fetuses (ie, fetuses with a structural abnormality) revealed that 134 (23·8%) samples were not sent for WES because of an abnormal quantitative fluorescence-PCR analysis (n=97) or chromosomal microarray (n=37) finding." Pregnancy outcomes state: "available for 474 (78%) of 610 fetuses. Of these, in 142 (30%) pregnancies, the parents opted for termination, 14 (3%) pregnancies ended in miscarriage, there were 22 (5%) stillbirths, 14 (3%) neonatal deaths, and 282 (59%) were livebirths." Survival yield states: "27 (14·1%) of 192 fetuses that did not survive beyond birth ... which was significantly more common than in the 20 (7·1%) of 282 fetuses that were liveborn (p=0·0181; figure 2)." Inheritance states: "32 (61·5%) of 52 fetuses with a diagnostic genetic finding ... had a de novo mutation ... 19 (36·5%) fetuses had inherited the relevant mutations ... and one (1·9%) fetus had a chromosome 15 uniparental disomy."

## Deterministic Forensic Verification

1. `chk-wes-exclusions` (contingency). 97 plus 37 equals 134 excluded out of 564 (23.76%, printed 23.8%), leaving 430 samples. Verdict: REPRODUCED_CLEAN.
2. `chk-pregnancy-outcomes` (contingency). 142 terminations plus 14 miscarriages plus 22 stillbirths plus 14 neonatal deaths plus 282 livebirths equals 474, matching all five zero-decimal percentages (30%, 3%, 5%, 3%, 59%). Verdict: REPRODUCED_CLEAN.
3. `chk-yield-survival-fisher` (contingency). 27 of 192 (14.06%, printed 14.1%) versus 20 of 282 (7.09%, printed 7.1%) gives a two-sided Fisher exact p of 0.01809, matching the printed p=0.0181. Verdict: REPRODUCED_CLEAN.
4. `chk-diagnostic-inheritance` (contingency). 32 de novo (61.5%) plus 19 inherited (36.5%) plus 1 UPD (1.9%) equals 52 diagnostic cases. Verdict: REPRODUCED_CLEAN.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

We also cross-checked the entire 52-row Table 1 listing against the Results text and Figure 2 phenotype counts. All 11 phenotypic subgroup denominators in Figure 2 (`45 + 69 + 81 + 23 + 32 + 33 + 93 + 16 + 65 + 10 + 143`) sum to 610, and the 52 Table 1 rows partition identically by phenotype (22 multisystem, 10 skeletal, 9 cardiac, 3 large nuchal translucency, 3 hydrops, 2 brain, 1 abdominal, 1 facial, 1 spinal) and inheritance (32 de novo including 2 presumed and 1 CNV, 19 inherited including 1 from an affected parent, and 1 UPD). Additionally, the 1202 matched parental samples reconcile cleanly with 596 trios (including two twin pairs, leaving 594 distinct parent pairs: `594 * 2 = 1188`) plus 14 dyads (`1188 + 14 = 1202`). Finally, diagnostic yields among de novo monoallelic variants (`15/20 = 75.0%` truncating; `15/60 = 25.0%` missense) match cleanly.

## Falsification Checks & Alternative Explanations

Minor rounding note (not counted): in the Results text for hydrops fetalis, three diagnostic cases out of 33 fetuses is printed as "three (9·0%) of 33 fetuses", whereas `3/33 = 9.091%` rounds to 9.1% (consistent with truncation to one decimal). No other numeric discrepancy was found across the cohort counts or Table 1 and Table 2 records.

## Limitations & Scope of Verdict

This audit verifies internal arithmetic conservation, percentage rounding, Table 1 row reconciliation, and Fisher exact p-value recomputation from the published JATS XML. Underlying WES sequencing calls in the European Genome-phenome Archive and Bonferroni-adjusted p-value calculations across all 11 phenotype classes (where the Results text reports `p=0.01893` for multisystem vs others, corresponding to `11 * Fisher p = 11 * 0.001721 = 0.01893`) were checked only via the printed counts; note that `11 * 0.00172119 = 0.018933` reproduces the printed Bonferroni-corrected p=0.01893 exactly.

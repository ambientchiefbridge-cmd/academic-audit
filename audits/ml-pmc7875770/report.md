# Audit Report: Sequencing of 53,831 diverse genomes from the NHLBI TOPMed Program.

- Work ID: `ml-pmc7875770`
- Track: `ml-compbio`
- DOI: `10.1038/s41586-021-03205-y`
- PMCID: `PMC7875770`
- Journal: Nature

## Target Work & Canonical Source Anchors

- `pmc_pmc7875770` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7875770&retmode=xml` (SHA-256: `26f58d94e16561aac02936405a9528cf98ade6bb0287e861d82114ed5f186bdb`)
- `ctgov_nct04126486` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT04126486` (SHA-256: `f05efbd5c83fbe62e30ac678a42bdefde503fb1cca261d5be1b596c1371c8526`)

Taliun et al. (Nature, 2021) present high-coverage (38.2x mean depth) whole-genome sequencing analyses of 53,831 individuals from 32 studies in NHLBI TOPMed freeze 5, including 40,722 unrelated individuals below third-degree kinship. The freeze 5 call set catalogs 410,323,831 genetic variants (381,343,078 SNVs and 28,980,753 indels), alongside analyses of putative loss-of-function (pLOF) constraint, 1-Mb genomic variation structure, singleton clustering, retained non-reference ancestral sequences, CYP2D6 haplotypes, rare-variant sharing, demographic inference, positive selection, and a 97,256-sample imputation reference panel. JATS editorial metadata record manuscript receipt on 2019-03-06, acceptance on 2021-01-07 (673-day turnaround), and publication on 2021-02-10. Precheck metadata also indexed `NCT04126486` (GUARD-AF, Bristol-Myers Squibb, n = 11,931), which was verified against the JATS `<notes>` Competing interests section as a co-author steering-committee disclosure rather than a trial registration for the TOPMed genomics study.

## Audited Claims & Verbatim Quotes

- **Table 1 overall and singleton variant counts (`pmc_pmc7875770`, `.//table-wrap[@id='Tab1']`, `.//sec[@id='Sec4']`)**: `"individual Total Singletons (%) Average 5th percentile Median 95th percentile Total variants 384,127,954 203,994,740 (53) 3,748,599 3,516,166 3,563,978 4,359,661 SNVs 357,043,141 189,429,596 (53)"`, `"4,125,740 Indels 27,084,813 14,565,144 (54) 195,176 180,616 183,503 233,928 Novel variants 298,373,330 191,557,469 (64)"`, and `"Among 40,722 unrelated participants (see Methods ), the proportion of singleton variants was higher at 53.1% (Table 1 )."`
- **Table 1 novel variants and coding-consequence singleton proportions (`pmc_pmc7875770`, `.//table-wrap[@id='Tab1']`, `.//sec[@id='Sec4']`)**: `"24,106 44,336 SNVs 275,141,134 177,410,620 (64) 25,027 17,520 20,975 36,861 Indels 23,232,196 14,146,849 (61) 4,175 2,747 3,145 7,359 Coding variation 4,651,453 2,523,257 (54) 23,909 22,158 22,557"` and `"protein-coding variants in unrelated individuals, the proportion of singletons was the highest for the 104,704 frameshift variants (68.4%), high among the 97,217 putative splice and truncation variants (62.1%), intermediate"`.
- **1-Mb segment common-versus-rare correlation (`pmc_pmc7875770`, `.//sec[@id='Sec6']`, `.//sec[@id='Sec16']`)**: `"Although levels of common and rare variation within segments are significantly correlated ( R 2 = 0.462, P ≤ 2 × 10 -16 ) (Supplementary Fig. 16 ), there are outliers."` and `"Variant counts were analysed across 2,739 non-empty (that is, with at least one variant) contiguous 1-Mb chromosomal segments"`.
- **Retained ancestral sequences in GENCODE v.29 genes (`pmc_pmc7875770`, `.//sec[@id='Sec8']`)**: `"Out of all 1,017 events, 551 (54.18%) occur within GENCODE v.29 15 genes (a proportion that is not significantly different from 54.80% of the current reference genome GRCh38 that is within genes)."`
- **Competing-interest trial reference (`pmc_pmc7875770`, `.//notes`)**: `"D.D.M. is also a member of the Operations Committee and Steering Committee for the GUARD-AF Study ( NCT04126486 ) sponsored by Bristol Meyers Squibb and Pfizer."`

## Deterministic Forensic Verification

Six independent deterministic checks in `proof.json` executed cleanly against the canonical JATS XML without discrepancies:

1. **`check_1_table1_singletons_contingency` (`contingency`)**: Cross-tabulated Table 1 variant counts by class (SNVs vs. indels) and singleton status across all 40,722 unrelated genomes (`[[189429596, 167613545], [14565144, 12519669]]`). Row sums equal `357,043,141` and `27,084,813`; column sums equal `203,994,740` singletons and `180,133,214` non-singletons (grand total `384,127,954`). Exact singleton shares are `53.0551%` (SNVs, rounded `53%`), `53.7761%` (indels, rounded `54%`), and `53.1059%` overall (`53%` in Table 1; `53.1%` in prose).
2. **`check_2_table1_novel_and_coding_contingency` (`contingency`)**: Cross-tabulated Table 1 novel variants absent from dbSNP build 149 (`[[177410620, 97730514], [14146849, 9085347]]`). Row sums match `275,141,134` SNVs (`64.48% -> 64%` singletons) and `23,232,196` indels (`60.89% -> 61%` singletons); column sums match `191,557,469` singletons and `106,815,861` non-singletons (total `298,373,330`, `64.20% -> 64%`). Four coding-consequence singleton proportions from Table 1 and Section 4 also matched exactly: frameshift `71,577 / 104,704 = 68.361%` (`68.4%`), stop/essential splice `60,347 / 97,217 = 62.075%` (`62.1%`), nonsynonymous `1,648,672 / 2,965,093 = 55.603%` (`55.6%`), and synonymous `715,254 / 1,435,058 = 49.841%` (`49.8%`).
3. **`check_3_segment_variation_correlation_nhst` (`nhst`)**: Converted `R^2 = 0.462` across `2,739` non-empty 1-Mb segments (`df = 2,737`) to `r = 0.6797058`, yielding `t = 48.4776` and an exact two-sided p-value below `1e-300`, consistent with the reported threshold `P <= 2e-16`.
4. **`check_4_ancestral_genic_proportion_nhst` (`nhst`)**: Evaluated the one-sample proportion test comparing `551 / 1,017 = 54.179%` (`54.18%`) genic ancestral sequences against the GRCh38 genic baseline `54.80%`, yielding `z = -0.39798` and two-sided `P = 0.69064 > 0.05`, confirming the reported null conclusion.
5. **`check_5_review_timeline_forensics` (`editorial_and_cartel_forensics`)**: Verified strict chronological ordering across `2019-03-06` (received), `2021-01-07` (accepted, 673 days), and `2021-02-10` (published, +34 days), with zero date inversions or rapid-acceptance anomalies.
6. **`check_6_llm_residue_screen` (`llm_and_reference_forensics`)**: Scanned the full JATS XML body and found zero conversational language-model assistant prompts, cutoff disclaimers, or refusal strings.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

No arithmetic or statistical discrepancy was observed across any verified pathway. In Table 1, every SNV + indel decomposition—total variants (`357,043,141 + 27,084,813 = 384,127,954`), total singletons (`189,429,596 + 14,565,144 = 203,994,740`), per-individual mean (`3,553,423 + 195,176 = 3,748,599`), novel variants (`275,141,134 + 23,232,196 = 298,373,330`), novel singletons (`177,410,620 + 14,146,849 = 191,557,469`), and novel per-individual mean (`25,027 + 4,175 = 29,202`)—holds to the exact integer. Similarly, full-cohort freeze 5 totals (`381,343,078 + 28,980,753 = 410,323,831`), placed ancestral sequences (`713 + 304 = 1,017`), CYP2D6 alleles (`66 + 33 = 99`), and imputation panel super-population assignments (`24,267 + 17,085 + 47,159 + 1,184 + 644 = 90,339`, `92.89% -> 93%` of `97,256`) conserve exactly. For the 1-Mb segment correlation (`n = 2,739`), any `R^2` above `0.025` already satisfies `P <= 2e-16`, so `R^2 = 0.462` sits far inside the valid significance region. For ancestral genic overlap (`n = 1,017`), the observed count `551` lies within 0.40 standard errors of the `557.3` expectation under `54.80%`; significance at alpha = `0.05` would require counts outside `[526, 588]`.

## Falsification Checks & Alternative Explanations

Three potential false-positive triggers were explicitly tested and ruled out against Methods definitions and XML annotations:

1. **Table 1 coding-subcategory sum difference (+2,616 sites)**: Summing the five listed coding-consequence rows (`1,435,058 + 2,965,093 + 97,217 + 104,704 + 51,997`) yields `4,654,069` versus `4,651,453` for `Coding variation` (and `2,524,960` vs. `2,523,257` singletons). This reflects standard VEP/GENCODE multi-transcript and multi-allelic variant annotation where a single genomic variant can carry more than one coding consequence across overlapping isoforms, rather than a mutually exclusive partition.
2. **Indexed trial ID `NCT04126486` (`ctgov_nct04126486`)**: Automated precheck extracted `NCT04126486` (GUARD-AF, Bristol-Myers Squibb, enrollment `11,931`), which differs from the `53,831` sequenced TOPMed participants. Inspection of the JATS XML `<notes>` confirms `NCT04126486` appears solely inside co-author D.D.M.'s Competing interests disclosure and is unrelated to the TOPMed WGS cohort design.
3. **UK Biobank variant counts (`Sec13` vs. `Sec16`)**: The `463,182` (`MAF > 0.05%`) and `3,587,193` (`MAF <= 0.05%` non-singleton) variant counts reported in the main text differ from the `3,052,260` autosomal variants in Methods because the latter filters specifically to matched variants with imputation quality `r^2 >= 0.3` across all MAF bins.

## Limitations & Scope of Verdict

This audit verified internal arithmetic conservation, proportion and correlation hypothesis tests, editorial chronology, and manuscript text provenance using the canonical PMC JATS XML (`pmc_pmc7875770`) and ClinicalTrials.gov JSON (`ctgov_nct04126486`). Extended Data Tables 1–5 are embedded as external raster images rather than structured XML `<table-wrap>` cells in the JATS file, and the five external supplementary files (`NIHMS1675193-supplement-*`) and eight linked GitHub repositories were not fetched or re-executed in a live genomic compute environment; individual-level TOPMed CRAM/VCF data require controlled dbGaP access. Within the audited canonical text and quantitative tables, all tested statistics and counts reproduced cleanly without discrepancy.

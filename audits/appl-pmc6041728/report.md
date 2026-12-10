# Audit Report: appl-pmc6041728

## Target Work & Canonical Source Anchors

This audit evaluates Neil M Davies, Michael Vaclav Holmes, and George Davey Smith, Reading Mendelian randomisation studies: a guide, glossary, and checklist for clinicians, BMJ 2018;362:k601 (`DOI: 10.1136/bmj.k601`, `PMCID: PMC6041728`, accepted `2017-12-04`, published `2018-07-12`, cited 4,557 times in OpenAlex). The article is a clinical tutorial and appraisal framework for Mendelian randomisation studies in the applied economics and causal inference track (`stratified_random` stratum). No non-author handling editor appears in the JATS front matter, so `editors` is recorded as empty.

Five canonical public sources are SHA-256-pinned in `source_snapshot.json`:

- Target article JATS XML (`pmc_pmc6041728`, `PMC6041728`): SHA-256 `2cadec1bdb391a5310db7cd35a7bb4ca091e49306fe7cdfe1d0ad3e4fa534e3e`.
- OpenAlex canonical record for Reference 1 (`oa_ref1_ddu328`, `10.1093/hmg/ddu328`): SHA-256 `7232c6834593d1ab20a0921d6366c41557468bfb2eff48cfe1e20fb680891075`.
- OpenAlex canonical record for Reference 2 (`oa_ref2_smmr2015`, `10.1177/0962280215597579`): SHA-256 `70006d1ac6b7ab63309465cbcfdc9e27f9be7297b15afe8a18f1713ebff21c05`.
- OpenAlex canonical record for Reference 3 (`oa_ref3_ajcn2016`, `10.3945/ajcn.115.118216`): SHA-256 `046cd69a492f3c86aea714f6e8ab2df907ce15c22a518dc179aade8a060cd116`.
- OpenAlex canonical record for Reference 64 (`oa_ref64_jacc2012`, `10.1016/j.jacc.2012.09.017`): SHA-256 `5d12090395d97c3a1a50f549460f4fba89efaa21267216cf289b26f8983e8c35`.

Cross-audit catalog records link co-authors and affiliated institutions to both prior findings and prior clean controls. Co-authors Neil M Davies and George Davey Smith share an audited work with confirmed tabular and CI defects (`appl-pmc8159796`), and Neil M Davies also co-authored `appl-pmc8546498` (STROBE-MR in BMJ, which carried over two upstream CI defects from a prior BMJ table). Institutional links include University of Bristol (`appl-pmc8159796`, `appl-pmc8546498`, `nutr-pmc2020496`) and University of Oxford (`nutr-pmc2844943`). Prior clean controls sharing co-author or institutional links include `appl-pmc4995441` (George Davey Smith, University of Bristol), `ml-pmc8005924`, `ml-pmc8005925`, `ml-pmc11019967`, and `nutr-pmc7383595`. Each paper is evaluated strictly on its own canonical text.

## Audited Claims & Verbatim Quotes

Because `PMC6041728` is a methodological primer rather than an original empirical regression paper, its quantitative surface consists of two clinical illustrative statistics in the body text, three descriptive tables (Table 1 assumptions, Table 2 sample sizes of 12 public GWAS consortia, and Table 3 counts of traits in three GWAS databases), two glossary and checklist boxes (Box 1 and Box 2), four schematic or illustrative figures, and 86 cited references (82 with DOIs). We anchored six primary deterministic checks directly in the JATS XML:

- Check 1 (`c1_aldh2_cohort_margin_clean`, `/pmc-articleset/article/body/sec[1]/p[3]`): "In a study of 4057 people selected from the general population, 170 of 1919 men carried two copies of the A allele and drank an average of 1.1 g of alcohol a day, whereas those with no copies drank 23.7 g."
- Check 2 (`c2_ldl_chd_or_ci_clean`, `/pmc-articleset/article/body/sec[5]/p`): "odds ratio 0.46, 95% confidence ratio 0.41 to 0.51 per 1mmol/L lower LDL cholesterol"
- Check 3 (`c3_ref1_davey_smith_hemani_clean`, `/pmc-articleset/article/back/ref-list/ref[1]`): Davey Smith and Hemani (2014), `10.1093/hmg/ddu328`.
- Check 4 (`c4_ref2_burgess_iv_clean`, `/pmc-articleset/article/back/ref-list/ref[2]`): Burgess, Small, and Thompson (2015), `10.1177/0962280215597579`.
- Check 5 (`c5_ref3_haycock_best_practices_clean`, `/pmc-articleset/article/back/ref-list/ref[3]`): Haycock, Burgess, Wade, Bowden, Relton, and Davey Smith (2016), `10.3945/ajcn.115.118216`.
- Check 6 (`c6_ref64_ference_ldl_clean`, `/pmc-articleset/article/back/ref-list/ref[64]`): Ference, Yoo, Alesh et al. (2012), `10.1016/j.jacc.2012.09.017`.

## Deterministic Forensic Verification

All six anchored kernel checks execute cleanly against the SHA-256-verified JATS XML and canonical OpenAlex snapshots and return `REPRODUCED_CLEAN`:

- Check 1 (`verify_contingency`): The ALDH2 rs671 alcohol-intake exemplar reports 170 homozygous A-allele men out of 1,919 men in a 4,057-person sample (`170 + 1,749 = 1,919 <= 4,057`), satisfying margin conservation (`anomalies = []`, `feasible = true`). A supplementary GRIM check on the reported 1-decimal mean (`n = 170`, mean `1.1` g/day) is also feasible (`187 / 170 = 1.1000`).
- Check 2 (`verify_regression_parameter`): The cited LDL-cholesterol causal estimate (`beta = 0.46`, `ci_low = 0.41`, `ci_high = 0.51`) satisfies point-estimate containment (`0.41 <= 0.46 <= 0.51`, `anomalies = []`, `feasible = true`).
- Checks 3 through 6 (`verify_citation_forensics`): Every pinned reference DOI appears verbatim in the XML reference string, normalizes identically to the canonical OpenAlex DOI, achieves `title_jaccard = 1.0`, and matches canonical author surnames (`hemani`; `burgess, small, thompson`; `bowden, burgess, haycock, relton, wade`; `alesh, ference, yoo`).

![Mechanism diagram](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

To test whether the LDL-cholesterol odds ratio (`0.46`) and its 95% confidence bounds (`0.41 to 0.51`) exhibit hidden log-scale asymmetry that could mask a transcription error, we computed both log-scale half-widths: `ln(0.46) - ln(0.41) = 0.11507` and `ln(0.51) - ln(0.46) = 0.10318`. The ratio of the lower to upper log half-width is `1.115`, well within expected 2-decimal rounding variation. Taking the mean log standard error `SE = 0.05568` reproduces `exp(-0.77653 +/- 1.96 * 0.05568) = [0.412, 0.513]`, which rounds directly to `[0.41, 0.51]`.

Beyond the four SHA-256-pinned citation checks in `proof.json`, we swept all 86 references in the JATS XML. Four entries (References 12, 13, 22, and 43) are textbooks or an ACC press release without DOIs. Of the 82 references carrying DOIs, 80 passed `verify_citation_forensics` automatically with matching titles and surnames. The two remaining entries were audited manually against OpenAlex and confirmed benign: Reference 30 (`10.1101/274654`, Yengo et al., bioRxiv 2018) was canonicalized by OpenAlex to its peer-reviewed Human Molecular Genetics DOI (`10.1093/hmg/ddy271`) with identical title and authors, and Reference 32 (`10.1016/S1474-4422(16)00102-2`, CHARGE/SiGN/ISGC consortium, Lancet Neurology 2016) uses a corporate group author without individual `<surname>` tags while its OpenAlex title matches verbatim.

## Falsification Checks & Alternative Explanations

We tested every alternative defect channel covered by the verification kernels before finalizing `REPRODUCED_CLEAN`. First, in section 5 paragraph 1, the text prints "95% confidence ratio 0.41 to 0.51" rather than "95% confidence interval". That wording slip is purely editorial and does not alter the numerical interval or point-estimate containment. Second, we verified the funding and competing-interest disclosures (`back/notes[2]`): all declared funders are public academic or medical charity bodies (Medical Research Council `MC_UU_12013/1` and `MC_UU_12013/9`, University of Bristol, Economic and Social Research Council `ES/N000757/1`, British Heart Foundation `FS/18/23/33512`, and NIHR Oxford Biomedical Research Centre), and `verify_undisclosed_coi` returned `REPRODUCED_CLEAN` with zero industry FundRef conflicts. Third, automated precheck screening confirmed zero NHST test-statistic mismatches, zero spinbot tortured phrases, and zero synthetic dispersion or terminal-digit leads across Tables 1 through 3.

## Limitations & Scope of Verdict

This `REPRODUCED_CLEAN` verdict applies strictly to the verifiable quantitative statements, descriptive tables, disclosures, and DOI-bearing citations inside the canonical JATS XML of `PMC6041728`. Because `PMC6041728` is a narrative methodological guide, it contains no original individual-level dataset, clinical trial registry entry, or multi-row empirical regression table, and we did not audit the underlying empirical code of the 86 cited primary studies or the external web-extra supplementary files referenced in `back/notes[1]`.

## License & AI-Assistance Disclosure

Audit narrative, proof JSON, source snapshot, and SVG diagram are dedicated to the public domain under `CC0-1.0`. Verification code in `tools/` is licensed under `Apache-2.0`. This audit bundle was prepared with AI assistance (`antigravity-top10`) and verified deterministically against SHA-256-pinned NCBI PMC JATS XML and canonical OpenAlex metadata snapshots with RFC 3161 cryptographic timestamping.

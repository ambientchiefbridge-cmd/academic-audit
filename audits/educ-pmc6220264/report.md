# Audit Report: The stability of educational achievement across school years is largely explained by genetic factors

- Work ID: `educ-pmc6220264`
- Track: `education-policy`
- DOI: `10.1038/s41539-018-0030-0`
- PMCID: `PMC6220264`
- Journal: NPJ science of learning (2018)

## Target Work & Canonical Source Anchors

Rimfeld et al. (2018) examine longitudinal stability and change in educational achievement across compulsory UK schooling—Key Stage 1 (KS1, age ~7), Key Stage 2 (KS2, age ~11), Key Stage 3 (KS3, age ~14), and General Certificate of Secondary Education exams (GCSE, age ~16)—in 6,000 twin pairs from the Twins Early Development Study (TEDS), linked to National Pupil Database (NPD) records, alongside genome-wide polygenic score (`EduYears` GPS) and GCTA SNP-heritability analyses in up to 6,710 unrelated genotyped participants.

Canonical source pinned in `source_snapshot.json`:

- `pmc_pmc6220264` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6220264&retmode=xml` (SHA-256: `0d1f7664b99077bc1b140cc70142d1cfd97c6883ecf943814493996ef08e35ac`)

Supplementary PDFs (`41539_2018_30_MOESM1_ESM.pdf`, 31 pages; `41539_2018_30_MOESM2_ESM.pdf`, 6 pages) and five HTML figures (`Fig1`–`Fig5`) were also retrieved from the PMC Open Access S3 archive (`PMC6220264.1`) into the local cache for full-document inspection.

## Audited Claims & Verbatim Quotes

All Gate-A-verified `source_locator` anchors in `proof.json` resolve directly against `pmc_pmc6220264`:

1. **Peer-review and publication chronology (`chk_review_timeline`)**:
   > "and Hearing Sciences, University of New Mexico, Albuquerque, USA 4 9 2018 2018 3 323573 16 5 12 2017 10 7 2018 18 7 2018 04 09 2018 10 01 2019 03 10 2023 © The Author(s) 2018 https://creativecommons.org/licenses/by/4.0/"
2. **Competing-interests and funding declarations (`chk_funding_coi`)**:
   > "Competing interests The authors declare no competing interests."
   > "https://doi.org/10.13039/501100000265 Medical Research Council (MRC) MR/M021475/1 Plomin Robert"
3. **Full-text analytical prose and modeling specification (`chk_llm_prompt_residue`)**:
   > "equation modeling, which also provides 95% confidence intervals and estimates of model fit. The structural equation modeling program OpenMx was used for all model-fitting analyses. 57 These univariate analyses can be extended to multivariate"

In addition, two core quantitative modeling passages in Results (`Sec2`) were checked against Figures 3 and 4:
> "squared (A s ) by the overall heritability. For example, for GCSE in Fig. 3a , 17% (i.e., 0.31 2 /0.58) of the heritability of core GCSE performance is innovation (there is no age-specific genetic"
> "Supplementary Figure 5 ). The results of the common pathway model are presented in Fig. 4 . Seventy percent of the overall stability of core educational achievement across compulsory education (heritability of the latent factor)"

## Deterministic Forensic Verification

Three deterministic checks anchored to `pmc_pmc6220264` executed through `tools/verify_audit.py` and returned `REPRODUCED_CLEAN`:

1. **`chk_review_timeline` (`editorial_and_cartel_forensics`, `review_timeline_impossibility`)**: Submitted `2017-12-05`, revised `2018-07-10`, accepted `2018-07-18`, and published `2018-09-04`. Chronology is strictly monotonic with a `225`-day receipt-to-acceptance turnaround (`8` days post-revision), showing no impossible turnaround or inverted dates.
2. **`chk_funding_coi` (`funding_coi`, `intra_xml_industry_funder_omission`)**: The competing-interests statement declares no competing interests, while the FundRef metadata and Acknowledgements document public and charitable support only (UK Medical Research Council `MR/M021475/1` and `G0901245`, NIH `AG046938`, ERC `602768` and `295366`, ESRC, and a David Wechsler early-career grant), with zero industry parent sponsors.
3. **`chk_llm_prompt_residue` (`llm_and_reference_forensics`, `llm_prompt_residue`)**: Full-text scanning across `PMC6220264_fullText.xml` detected `0` conversational assistant prompt or refusal artifacts.

Outside the automated JATS-XML checks, manual verification confirmed that main-text simplex and common-pathway path equations reproduce cleanly: `0.31^2 / 0.58 = 0.1657` (`17%` GCSE innovation; `83%` transmitted), `0.70 * 0.84^2 / 0.63 = 0.7840` (`78%` KS3 transmitted), `0.73 * 0.86^2 / 0.70 = 0.7713` (`77%` KS2 transmitted), `0.41^2 / 0.70 = 0.2401` (`24%` KS2 innovation), and `0.31^2 / 0.63 = 0.1525` (`15%` KS3 innovation). Common-pathway latent factor variance components sum to `1.00` unadjusted (`0.70 + 0.24 + 0.06`) and `0.99` after controlling for `g` (`0.59 + 0.21 + 0.19`). All `14` correlation matrices in Supplementary Tables S3, S5, and S6 pass positive semi-definiteness (`min_eig >= 0.0727`).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Under the counterfactual bounds for `editorial_and_cartel_forensics`, flagging a review anomaly would require an inverted milestone date or a `0` to `2`-day empirical turnaround; the observed `225`-day span sits well inside normal peer review. For `funding_coi`, an omission finding would require an industry-affiliated FundRef sponsor or corporate disclosure contradicting the no-COI statement. For `llm_and_reference_forensics`, one or more unquoted assistant boilerplate strings would be required.

On sensitivity, the main-text simplex path products (`0.70 * 0.84^2 + 0.31^2 + 0.13^2 = 0.6069` versus `h^2 = 0.63` at KS3) differ slightly from `h^2` due to two-decimal rounding of path coefficients (`0.84` vs. unrounded `~0.855`) rather than model inconsistency. Similarly, controlling for `g` shifts common-pathway heritability from `70%` to `59%` while preserving the dominant genetic contribution to stability.

## Falsification Checks & Alternative Explanations

Before finalizing the `REPRODUCED_CLEAN` verdict, we checked alternative hypotheses across both the JATS XML and the two unpinned supplementary PDFs:

- **Citation and retraction screening**: Of `63` references (`59` with DOIs), Crossref metadata verification for reachable DOIs (`39` checked without rate-limit errors) showed `0` retracted works and `2` routine publisher errata/corrections (`CR29`, `CR62`). One DOI-less citation (`CR56`) cites Van der Waerden's 1975 *Historia Mathematica* article on *Moderne Algebra* rather than his rank-score normal-transformation paper, an apparent bibliography lookup slip that does not affect the van der Waerden transformation method.
- **Uncounted supplemental PDF table-transcription anomalies (`41539_2018_30_MOESM1_ESM.pdf`)**: Inspection of the supplemental PDF identified isolated copy-paste/formatting errors that do not alter the paper's main claims:
  1. In Supplementary Table 1, `Science NPD KS3` reports the whole-sample mean (SD) as `6.33 (1.20)`—copied from `Mathematics NPD KS3` above it—while all five sex-by-zygosity subgroups report `5.87` to `5.99` (SD `0.94–0.99`); `Mathematics Test scores GCSE` prints `MZm` SD as `21.82` (copied from `KS3 MZm` directly above) against a whole-sample SD of `1.43`; and `Mathematics NPD KS1` prints `DZf = 2.80` against a whole-sample mean of `2.32`.
  2. In Supplementary Table 2, `Core academic achievement KS1` prints `MZ = .87 (.96-.88)` (`0.96` instead of `0.86`).
  3. In Supplementary Table 4, four regression rows appear to paste rounded `R^2` values into the `p`-value column (`English Test scores GCSE`, causal fraction `0.1`: `R^2 = 0.08874, p = 8.87E-02`; `Mathematics Test scores KS2`, `0.1`: `R^2 = 0.05288, p = 5.29E-02`; `Science Composite KS2`, `0.1`: `R^2 = 0.04454, p = 4.45E-02`; `Core achievement (test only) KS3`, `0.01`: `R^2 = 0.01191, p = 1.19E-02`), and `Science Test scores KS3` (`0.01`) duplicates the `KS2` row (`0.007058, p = 2.94E-08`). All corresponding causal-fraction `1.0` rows reported in the main text remain `p = 2.20E-16`.

Because `MOESM1` omits per-subgroup sample sizes in Table S1 and per-regression sample sizes in Table S4, and is outside the `pmc_pmc6220264` JATS XML pinned in `source_snapshot.json`, these formatting typos are documented as uncounted supplemental observations.

## Limitations & Scope of Verdict

This audit is bounded by the canonical `pmc_pmc6220264` JATS XML source pinned in `source_snapshot.json`, supplemented by manual inspection of `MOESM1`, `MOESM2`, and `Fig1`–`Fig5`. Individual-level TEDS phenotypic and genotype records are access-controlled (`teds-data-access-policy`), so raw twin OpenMx SEM, GCTA REML, and LDpred polygenic-score pipelines were not re-executed. Within these bounds, all verifiable main-text claims, review-timeline records, funding/COI disclosures, and correlation-matrix PSD properties reproduce cleanly.

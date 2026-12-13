# Audit Report: Educational attainment does not influence brain aging

- Work ID: `educ-pmc8106299`
- Track: `education-policy`
- DOI: `10.1073/pnas.2101644118`
- PMCID: `PMC8106299`
- Journal: Proceedings of the National Academy of Sciences of the United States of America

## Target Work & Canonical Source Anchors

We audited the Brief Report "Educational attainment does not influence brain aging" by Lars Nyberg, Anders M. Fjell, and coauthors, published electronically in the *Proceedings of the National Academy of Sciences of the United States of America* on April 26, 2021 (`ppub` May 4, 2021; `e2101644118`). The study tests whether higher educational attainment slows age-related cortical and hippocampal volume loss using longitudinal structural MRI processed with FreeSurfer v7.1 across two cohorts: the European Lifebrain consortium (`LB`, `n = 735`, age range `29–91` years, `1,844` scans, follow-up up to `11.2` years across up to three waves) and the UK Biobank (`UKB`, `n = 1,289`, age range `47–79` years, `630` college/university and `659` nonuniversity participants, `2,578` scans).

Canonical source anchors verified by SHA-256 in `source_snapshot.json`:

- `pmc_pmc8106299` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8106299&retmode=xml` (SHA-256: `ed65bf9f7b8349d1c1d1b4adbd6f79c0e5312aa76130327531b6f5b4bfb414cf`)
- `ctgov_nct01634841` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT01634841` (SHA-256: `17ea30d729fbff211e89c920dc28efbdff5e6e26fe1449055771ae39ccbd22a2`)

All ten deterministic checks in `proof.json` evaluate verbatim quotes anchored via `desk.py quote` against these two canonical records.

## Audited Claims & Verbatim Quotes

Abstract observation count:

> "Here, using longitudinal structural MRI data (4,422 observations), we tested the influential hypothesis that higher education translates into slower rates of brain aging."

Cohort sample sizes and UK Biobank education subgroup breakdown (Results, paragraph 1):

> "in LB ( n = 735; age range = 29-91 y; Fig. 1 A ) and UKB ( n = 1,289; age range = 47-79 y; 630 with college/university and 659 with nonuniversity education)."

Lifebrain scan count, age-related hippocampal atrophy, and education-by-time interaction (Results, paragraph 2):

> "Longitudinal analyses in LB (1,844 scans), revealed no significant relationship between education and vertex-wise volume change across the cortex."

> "hippocampus volume with increasing age regardless of whether ICV was included as covariate ( F = 141.4, P < 2e -16 , edf [effective degrees of freedom] = 8.51) or not ( F = 137.2, P < 2e -16 , edf = 8.52). Crucially, rates of hippocampus volume change were not influenced by level of education ( F = 1.51, P = 0.22; Fig. 1 D )."

UK Biobank scan count and education-by-time interaction (Results, paragraph 3):

> "Longitudinal analyses in UKB (2,578 scans) showed that regions in posterior association cortices and lateral and medial frontal and temporal cortex displayed more change with increasing age ( Fig. 2 A ) ... level of education did not influence rate of hippocampal change ( Fig. 2 C ; t = -0.45, P = 0.65)"

Editorial chronology, competing-interest declaration, Methods anchor, and WAHA subcohort acknowledgment:

> "Edited by Peter L. Strick, University of Pittsburgh, Pittsburgh, PA, and approved March 10, 2021 (received for review January 28, 2021)"

> "The authors declare no competing interest."

> "Materials and Methods MRIs were processed using FreeSurfer, version 7.1."

> "by the Walnuts and Healthy Aging study ( http://www.clinicaltrials.gov ; Grant NCT01634841 ) funded by the California Walnut Commission, Sacramento, CA"

## Deterministic Forensic Verification

Ten kernel checks ran deterministically against the cached canonical XML and ClinicalTrials.gov JSON records, and all ten returned clean verification status (`REPRODUCED_CLEAN`):

1. **UKB hippocampal education-by-time NHST (`chk_ukb_hipp_edu_t`)**: Two-tailed `t = -0.45` with conservative participant-level `df1 = 1,283` gives exact analytical `p = 0.652786`, matching reported `P = 0.65` within the `0.005` half-ULP tolerance for two-decimal p-values (`abs_p_delta = 0.002786`).
2. **LB hippocampal education-by-time NHST (`chk_lb_hipp_edu_f`)**: Linear interaction `F(1, 1830) = 1.51` gives exact `p = 0.219297`, matching reported `P = 0.22` (`abs_p_delta = 0.000703`).
3. **LB age-related hippocampal atrophy with ICV (`chk_lb_hipp_age_icv`)**: `F(8.51, 1820) = 141.4` yields `p = 4.03e-194`, satisfying `P < 2e-16`.
4. **LB age-related hippocampal atrophy without ICV (`chk_lb_hipp_age_no_icv`)**: `F(8.52, 1820) = 137.2` yields `p = 1.31e-189`, satisfying `P < 2e-16`.
5. **UKB subgroup conservation (`chk_ukb_subgroup_conservation`)**: Education subgroups sum to `630 + 659 = 1,289`, matching the stated UKB sample size with zero unaccounted participants.
6. **Total MRI observation conservation (`chk_total_scans_conservation`)**: Cohort scan counts sum to `1,844 + 2,578 = 4,422` (`2,578 = 2 × 1,289` two-scan UKB participants), matching the `4,422` observations reported in the abstract, and participant counts sum to `735 + 1,289 = 2,024` ("over 2,000 individuals").
7. **Editorial review timeline (`chk_review_timeline`)**: Receipt (`2021-01-28`), editorial approval (`2021-03-10`), and electronic publication (`2021-04-26`) progress monotonically with a 41-day turnaround.
8. **Funding and competing interests (`chk_funding_coi`)**: JATS XML `<funding-group>` records public European Research Council, Knut and Alice Wallenberg Foundation, and Norwegian Research Council grants with zero undisclosed corporate parent FundRef omissions contradicting the no-competing-interest statement.
9. **Manuscript text residue (`chk_llm_prompt_residue`)**: Automated scanning across the full XML body finds zero unquoted conversational AI prompt or refusal artifacts.
10. **Subcohort registry alignment (`chk_registry_subcohort_waha`)**: `NCT01634841` (Walnuts and Healthy Aging, WAHA, `n = 708`) was submitted 80 days after trial start (below the 90-day retrospective threshold) and is disclosed as one contributing Lifebrain subcohort rather than the primary analysis of the paper.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Because mixed-effects models do not print residual degrees of freedom directly in the main text for `t = -0.45` and `F = 1.51`, we evaluated sensitivity across the full range from participant-level to scan-level degrees of freedom. For `t = -0.45`, the two-tailed p-value is `0.6537` at `df = 100`, `0.6528` at `df = 1,283` (participant-level), and `0.6527` at `df = 2,572` (scan-level); all values round to `0.65` at two decimals. A decision reversal at `alpha = 0.05` would require `|t| >= 1.9618`. Similarly, for `F = 1.51` with `df1 = 1`, `p` varies only from `0.2195` (`df2 = 730`) to `0.2193` (`df2 = 1,830`), rounding uniformly to `0.22`; crossing `alpha = 0.05` would require `F >= 3.8466`. For the smooth age terms (`edf = 8.51` and `8.52`), violating `P < 2e-16` at `df2 = 1,820` would require `F < 11.17`, far below the observed `141.4` and `137.2`. In UKB hippocampal age models without printed `edf` (`F = 102.2` and `F = 98.74`, `P < 2e-16`), `P < 2e-16` holds for any smooth `edf` from `1` to `15` at `df2 >= 1,200`.

## Falsification Checks & Alternative Explanations

We tested three automated precheck and contextual leads before finalizing the clean verdict:

1. **Automated `NCT01634841` timeline flag**: `precheck_leads.json` flagged `NCT01634841` for `post_completion_update_days = 1,880` (`last_update_post_date = 2021-06-24` vs `primary_completion_date = 2016-05`). Inspection of the ClinicalTrials.gov v2 JSON shows `retrospective_days = 80` (`<= 90` days) and shows that post-completion updates correspond to ClinicalTrials.gov automated `DERIVED` publication indexing (`referencesModule` entries, including PMID `33903255`, this PNAS paper). Moreover, the paper's Supplementary Information confirms that WAHA (`NCT01634841`) is one of five cohorts pooled into Lifebrain (`BASE-II`, `BETULA`, `Cam-CAN`, `LCBC`, `UB/WAHA`), so WAHA's trial primary endpoints (`global cognitive composite score` and `macular degeneration`) are outside the scope of this pooled observational MRI analysis.
2. **Non-academic affiliations and industry subcohort funding**: Author `Christian A. Drevon` lists `Vitas AS` explicitly in `<aff id="aff11">`, and `California Walnut Commission` funding for WAHA (`NCT01634841`) is explicitly disclosed in `<ack>`. Neither organization sponsors or conflicts with an observational MRI study of educational attainment.
3. **Age range discrepancy between main text and supplement**: Main text reports UKB `age range = 47–79 y`, whereas Supplementary Information page 3 states `47–82 years of age` alongside a follow-up interval of `2.0–2.7` years. Because `79 + 2.7 = 81.7`, this reflects baseline age range (`47–79`) versus total observation age span (`47–82`) rather than a sample inconsistency.
4. **Reference retraction screen**: Although `precheck_leads.json` hit an HTTP 400 batch query error on `citation_integrity_leads`, direct OpenAlex API verification of all `15` cited DOIs confirmed `is_retracted = false` for all `15` references.

## Limitations & Scope of Verdict

This audit verified the JATS XML full text, ClinicalTrials.gov v2 record for `NCT01634841`, Supplementary Information PDF text, and OpenAlex retraction metadata for all 15 cited DOIs. Several layers could not be re-executed: individual-level MRI and FreeSurfer derivatives from Lifebrain and UK Biobank require controlled-access data requests, the `brms` Bayesian models (`BF01 = 1,170` and `1.29`) and vertex-wise spatiotemporal mixed models (`5,298 mm2` and `30,800 mm2` clusters) cannot be recomputed from summary statistics alone, and the code URL listed in the Supplementary Information (`https://github.com/Lifebrain/p025_education_brain`) returned HTTP 404 when queried on December 13, 2026. Consequently, this clean verdict establishes exact internal consistency of the published statistics, sample denominators, editorial timeline, conflict disclosures, and cited references within the canonical public record, without independent re-execution of the raw neuroimaging pipeline.

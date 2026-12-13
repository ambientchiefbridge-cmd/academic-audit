# Audit Report: Does higher education hone cognitive functioning and learning efficacy? Findings from a large and diverse sample

- Work ID: `educ-pmc5568102`
- Track: `education-policy`
- DOI: `10.1371/journal.pone.0182276`
- PMCID: `PMC5568102`
- Journal: PloS one (2017)

## Target Work & Canonical Source Anchors

Guerra-Carrillo, Katovich, and Bunge (2017) analyzed cognitive assessment data from 196,388 Lumosity subscribers aged 15 to 60 across the United States, Canada, and Australia to examine how educational attainment relates to baseline cognitive performance at Time 1 (T1) and practice-related gains at Time 2 (T2, n = 69,202, mean interval 100.77 days). Cognitive performance across eight NeuroCognitive Performance Test subtests was normalized to a Grand Index (GI) score (mean 100, SD 15) and adjusted for demographic covariates (gender, ethnicity, native English status) and gameplay engagement before regression and pairwise effect-size comparisons.

The sole canonical source snapshot in this bundle is `pmc_pmc5568102` (`jats_xml`), retrieved from NCBI E-utilities (`https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=5568102&retmode=xml`, SHA-256 `f5e8262d554998ee2583e04e39b3d770bb597e589e506a412e99eb1fb87d9980`). Supporting information (`S1 Table` in `pone.0182276.s005.pdf`), figure JPEGs (`pone.0182276.g001.jpg`), and the authors' public OSF R script (`PlosOne_Guerra_Katovich_Bunge.R` under `https://osf.io/x7x6w/`) were inspected as read-only context outside the snapshot.

## Audited Claims & Verbatim Quotes

Five deterministic checks in `proof.json` anchor directly to verbatim JATS XML spans extracted via `desk.py quote`:

1. Country sample partition (`sec003`): "included in this study, participants had to be between the ages of 15-60 and reside in the United States ( n = 152,694), Canada ( n = 21,767), or Australia ( n = 21,927)."
2. Retrospective T1 sample total (`sec003`): "Thus, the retrospective single timepoint analyses included 196,388 participants (53.72% females; M age = 39.95 ±12.8 SD )."
3. Prospective T2 sample total (`sec003`): "The prospective learning analyses included a subset of these participants ( n = 69,202; 58.84% females; M age = 43.11 ±12.23 SD )."
4. Retrospective plotted subset (`sec009`, Figure 2 caption): "Displaying age/education categories with 50+ participants who specified their educational attainment level ( n = 179,141; N = 196,388)."
5. Prospective plotted subset (`sec009`, Figure 5 caption): "Fig 5 Effect of educational attainment on adjusted GI change score across ages 15-65 ( n = 63,535)."
6. JATS front-matter editorial dates (`front`): "8 3 2017 14 7 2017 23 08 2017" (received 2017-03-08, accepted 2017-07-14, published 2017-08-23; handling editor Andrew R. Dalby).
7. Abstract opening (`abstract`): "changing task goals, keep relevant information in mind, and constantly tackle novel problems. To quantify the cumulative effect of this experience, we examined retrospectively and prospectively, the relationships between educational attainment".

## Deterministic Forensic Verification

All five kernel checks executed cleanly and returned `REPRODUCED_CLEAN`:

- `chk-1` (`supplement_conservation`, `denominator_conservation`): Summing the three country counts (`152,694 + 21,767 + 21,927`) equals `196,388`, matching the stated retrospective sample `N = 196,388` with `0` unexplained gap.
- `chk-2` (`economics_forensics`, `cross_table_sample_conservation`): Comparing total `N = 196,388` against plotted `n = 179,141` in Figures 2 and 4 yields an 8.78% difference (`17,247` records). Because the captions explicitly state that only participants specifying educational attainment in age-by-education cells of 50+ participants were plotted, `discloses_sample_restriction` is `true` and the check passes.
- `chk-3` (`economics_forensics`, `cross_table_sample_conservation`): Comparing prospective `N = 69,202` against Figure 5 plotted `n = 63,535` yields an 8.19% difference (`5,667` records), similarly explained by the disclosed 50+ cell threshold and unspecified education filter.
- `chk-4` (`editorial_and_cartel_forensics`, `review_timeline_impossibility`): Receipt on `2017-03-08`, acceptance on `2017-07-14`, and publication on `2017-08-23` reflect a 128-day empirical review turnaround with zero chronology inversions.
- `chk-5` (`llm_and_reference_forensics`, `llm_prompt_residue`): Full-text screening of `pmc_pmc5568102` detected zero unquoted AI assistant boilerplate or refusal patterns.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

To verify internal arithmetic beyond the five kernel checks, we cross-checked the age-adjusted regression coefficients in Table 1 against the 15 pairwise Cohen's `d` estimates in Table 2 (T1 GI) and Table 3 (change score). Because GI scores were standardized to SD = 15 and the demographic, engagement, and age covariates explained `R^2 = 0.18` of T1 variance, the expected residual pooled SD is approximately `15 * sqrt(1 - 0.18) = 13.58`. Across all 15 pairwise contrasts in Table 2, dividing the Table 1 coefficient difference by the reported Cohen's `d` yields implied pooled SDs tightly clustered between `12.44` and `14.30` (median `13.13`; e.g., Bachelor's vs. High School `6.63 / 0.51 = 13.00`), confirming internal algebraic coherence. For Table 3 change scores, implied pooled SDs span `6.75` to `7.75`. Under counterfactual perturbations, a missing-data discrepancy in Figures 2, 4, or 5 would only trigger an anomaly if the reduction exceeded 15% without disclosure, whereas observed reductions are under 9% and explicitly explained.

## Falsification Checks & Alternative Explanations

We audited four potential anomalies against benign explanations before accepting `REPRODUCED_CLEAN`:

1. In Results (`sec009`), the text states `(e.g., b 25-30 HS = -0.63, p < 0.0001)`, whereas Table 1 (`Controlling for T1 scores`) prints `-0.63**`, which under the table footnote denotes `0.0001 <= p < 0.001`. Neither standard errors nor t-statistics are printed in Table 1 or S1 Table, preventing analytical `nhst` recomputation, and both `p < 0.0001` and `p < 0.001` reject the null at `alpha = 0.05` with no decision reversal.
2. Figure 5's caption reads `across ages 15-65` while the study inclusion window throughout Methods, Table 1, and Figures 2–4 is `15-60`; this is a minor caption label typo.
3. Reference 24 (`Morrison et al., 2015`) prints `doi: 10.3389/fpsyg.2015.00001` in its bibliography string (which resolves in Crossref to an unrelated 2015 *Frontiers in Psychology* paper), likely a placeholder matching pages `1-15`; however, the PMC XML `<pub-id pub-id-type="doi" assigning-authority="pmc">` element already records the true DOI (`10.3389/fpsyg.2015.01652`).
4. Handling editor Andrew R. Dalby appears in `0` of `28` bibliography entries, and Lumos Labs / General Assembly Space affiliations and stock options are explicitly disclosed in the Funding and Competing Interests sections.

## Limitations & Scope of Verdict

This audit is bounded by the canonical JATS XML in `source_snapshot.json` (`pmc_pmc5568102`). Table 1 and S1 Table omit regression standard errors, t-statistics, and exact subgroup sample counts, precluding closed-form `nhst`, `regression_consistency`, or weighted-mean subgroup conservation checks without re-executing the 297 MB `edu_cog_paper_dataset.RData` archive on OSF (`DOI 10.17605/OSF.IO/V6K3J`). Within the verifiable XML record, sample counts, disclosed figure exclusions, effect-size scaling, editorial dates, and text integrity are consistent and clean.

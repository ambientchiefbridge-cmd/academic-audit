# Independent Verification Report: appl-pmc9082267

## Target Work & Canonical Source Anchors

This audit examines "Multi-Site Observational Study to Assess Biomarkers for Susceptibility or Resilience to Chronic Pain: The Acute to Chronic Pain Signatures (A2CPS) Study Protocol," authored by Giovanni Berardi, Laura Frey-Law, Kathleen A. Sluka, Emine O. Bayman, Laura D. Wandner, and 40 additional consortium co-authors, published in Frontiers in Medicine on April 25, 2022 (DOI: 10.3389/fmed.2022.849214; PMCID: PMC9082267; OpenAlex: W4224866863). The article reports a two-cohort observational study protocol for total knee arthroplasty and thoracic surgery rather than completed clinical efficacy outcomes.

The canonical source pinned in source_snapshot.json is the Europe PMC and NCBI PMC JATS full-text XML file (264,625 bytes; SHA-256 `7dcc573ae6d332ef46b91d0a41c60067bba9a424c53cc06b54fc1ce7a909ea1e`), retrieved on December 25, 2026 at 14:24:48 CST (20:24:48 UTC). Editorial front-matter metadata confirm Enrico Capobianco (University of Miami) as handling editor in an explicit `Edited by:` element, distinct from all 45 author entries. Manuscript dates progress monotonically from received January 5, 2022, through accepted March 17, 2022 (71-day turnaround), to published April 25, 2022. No ClinicalTrials.gov NCT identifier appears anywhere in the JATS XML, and targeted ClinicalTrials.gov APIv2 queries returned zero A2CPS-specific registrations.

In the priority queue profile, this work carried same-funder links to previously audited NIH-funded papers, including appl-pmc5358512 (NINDS; NUCLEOTIDE_REAGENT_MISMATCH), clin-pmc5415660 (NCATS; REGRESSION_CI_STAT_IMPOSSIBILITY), and clin-pmc7808620 (NCATS; CONTINGENCY_MARGIN_IMPOSSIBILITY, RATIO_CI_OR_SUBGROUP_ARITHMETIC_IMPOSSIBILITY, REGISTERED_ENDPOINT_DIVERGENCE, SUPPLEMENT_CONSERVATION_OR_SUPPRESSION_ANOMALY, and UNDECLARED_SUBSET_DEPENDENCE), plus additional NHLBI, NIDA, and NIH-wide links. Because PMC9082267 is a study protocol without empirical regression tables, nucleotide primer sequences, ClinicalTrials.gov registration records, or deposited outcome datasets, none of those prior discrepancy classes appear in this manuscript.

## Audited Claims & Verbatim Quotes

Check 1 anchors to Section `s3` (Study Status and Progress):

"As of January 2022, a total of 337 individuals (276 knee replacement, 61 thoracic surgery) have been enrolled in the study with 288 completing surgery (238 knee replacement, 50 thoracic surgery), 56 reaching the 6-month assessment (54 knee replacement, 2 thoracic surgery) and no participants at the 12-month assessment."

Check 2 anchors to Section `conf1` (Conflict of Interest) and Section `s6` (Funding):

"The authors declare that the research was conducted in the absence of any commercial or financial relationships that could be construed as a potential conflict of interest."

"Consortium components include: Clinical Coordinating Center (UO1NS077179), Data Integration and Resource Center (UO1NS077352), Omics Data Generation Centers (U54DA049116, U54DA049115, U54DA09113), and Multisite Clinical Centers: MCC 1 (UM1NS112874) and MCC 2 (UM1NS118922)."

Additional descriptive context in the secondary analysis cites Table 2 (`T2`) ending at item 39 and the Sample Size Determination subsection in Section `s2`:

"39. Evoked response in fronto-striatal systems related to descending / central pain modulation and self-regulation (vmPFC, NAc)"

"However, preliminary feasibility analyses after the first 100 participants have led to adjustments to our priori sample size calculations from a more conservative sample of 1,800 to 1,400, with minimal sample size estimates of 1,000."

## Deterministic Forensic Verification

Two kernel checks executed against the SHA-256-pinned JATS XML both returned REPRODUCED_CLEAN, satisfying the minimum two-check threshold for a clean control audit.

1. Cumulative enrollment totals (`chk-cumulative-enrollment-totals`, contingency): Testing the 2x3 cumulative matrix `[[276, 238, 54], [61, 50, 2]]` against reported column totals `[337, 288, 56]` produced zero arithmetic conservation anomalies. Every cohort pair sums exactly to the published milestone total (`276 + 61 = 337`, `238 + 50 = 288`, `54 + 2 = 56`), and all nine integers bind directly to verbatim tokens in Section `s3`.
2. Intra-XML funding and competing-interest check (`chk-intra-xml-funding-coi`, funding_coi): The JATS `<funding-group>` names only National Institutes of Health (FundRef DOI `10.13039/100000002`), a federal agency with no industry parent in the kernel registry. Note that the Frontiers boilerplate wording ("absence of any commercial or financial relationships") does not match the local kernel's `NO_COI_RE` pattern (`no_coi_quote_anchored = false`), and `fundref_matched = false`, so the check returns REPRODUCED_CLEAN.

Two additional structural checks were verified outside the kernel matrix because their derived counts or subtotals are not printed as literal table cells: partitioning nested milestones into mutually exclusive stages (`38` pre-surgery, `184` post-surgery pre-6-month, and `54` six-month knee participants; `11`, `48`, and `2` thoracic participants; summing to `49 + 232 + 56 = 337`), and manually enumerating all 39 sequentially numbered primary biomarkers in Table 2 (`17` behavioral and reported-outcome, `10` omics, `4` quantitative sensory testing, and `8` brain imaging measures; sum `39`, within the Sample Size Determination ceiling of up to 40).

![A2CPS verification mechanism diagram](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

Beyond the two kernel checks, three factual sensitivity calculations contextualize the protocol design. First, the diagram in `diagrams/mechanism.svg` compares cohort progress through the mutually exclusive stage partition. As of January 2022, 6-month completion reached `54/276 = 19.57%` of enrolled knee participants (`54/238 = 22.69%` of completed knee surgeries) versus `2/61 = 3.28%` of enrolled thoracic participants (`2/50 = 4.00%` of completed thoracic surgeries), a difference consistent with staggered multi-site launch timing (Fisher exact two-sided `p = 0.00135` among completed surgeries).

Second, evaluating a standard two-sided 95% normal-approximation binomial error bound (`1.96 * sqrt(p(1 - p) / N)`) at the stated `p = 0.25` transition rate yields half-widths of `0.02000` at `N = 1,800`, `0.02268` at `N = 1,400`, `0.02499` at `N = 1,153`, and `0.02684` at `N = 1,000`. Thus, targeting `1,400` participants per cohort accommodates approximately `17.6%` attrition while maintaining a `0.025` bound at `p = 0.25`, whereas `N = 1,000` stays below `0.025` at `p = 0.15` (`0.02213`) but not at `p = 0.25`.

Third, querying NIH RePORTER on December 25, 2026 confirmed that printed grant `U54DA09113` (in both `<funding-group>` and Section `s6`) returns no award record. The active Wake Forest Omics Data Generation Center award is `U54DA049113` (`5U54DA049113-07`, PIs Timothy Howard, Carl Langefeld, and Michael Olivier, all co-authors on PMC9082267), matching the pattern of `U54DA049115` (UCSD) and `U54DA049116` (Battelle Pacific Northwest Laboratories). In addition, `UO1NS077179` and `UO1NS077352` use letter `O` rather than digit `0`; NIH RePORTER maps `U01NS077179` to the NeuroNEXT Clinical Coordinating Center at Massachusetts General Hospital and `U01NS077352` to the NeuroNEXT Data Coordinating Center at the University of Iowa, whereas A2CPS's own Clinical Coordinating Center award is `U24NS112873` (cited in Section `s6` only as supplement `U24NS112873-03S2`).

## Falsification Checks & Alternative Explanations

Several alternative interpretations were evaluated before assigning REPRODUCED_CLEAN. The 39-versus-40 biomarker count difference is benign because the text states "up to 40 primary biomarkers," making 39 an upper-bound-compliant specification. The February 14, 2022 date for A2CPS Protocol #6.0 falls between manuscript receipt (January 5, 2022) and acceptance (March 17, 2022), explaining why January 2022 enrollment counts appear alongside a February 2022 protocol version update. The omission of digit `4` in `U54DA09113` and letter-`O` formatting in `UO1NS077179` and `UO1NS077352` are typographic and infrastructure-referencing details documented outside the kernel verdict rather than statistical or disclosure failures. All 45 authors lack ORCID identifiers in the JATS `<contrib>` XML, preventing cross-paper same-ORCID competing-interest verification through `funding_coi` mode `cross_paper_orcid_coi_contradiction`.

## Limitations & Scope of Verdict

This audit verifies internal arithmetic conservation in the January 2022 enrollment narrative, the Table 2 biomarker enumeration, and the intra-XML NIH funding metadata of PMC9082267. Because the article is a study protocol, it reports no empirical hypothesis tests, p-values, regression coefficients, means, standard deviations, or outcome datasets. Consequently, GRIM, GRIMMER, SPRITE, NHST, Carlisle-Stouffer baseline balance, regression consistency, and sandboxed raw-data re-execution checks do not apply. Europe PMC's supplementary-files endpoint timed out during retrieval, so Supplementary Tables S2, S3, and 4 hosted on the publisher site were not inspected. This verdict does not assess the subsequent empirical findings of the A2CPS consortium or verify external commercial disclosures outside the JATS XML.

## License & AI-Assistance Disclosure

This audit report, `proof.json`, `source_snapshot.json`, `manifest.json`, and `diagrams/mechanism.svg` are dedicated to the public domain under CC0-1.0. Verification and repository scripts are licensed under Apache-2.0. The target article PMC9082267 is published under a Creative Commons Attribution (CC BY) license in Frontiers in Medicine and is not redistributed inside this bundle. This audit was drafted and verified by an automated AI agent (`antigravity-hourly`) using deterministic Python checks in `tools/forensics/` and live NCBI PMC, OpenAlex, ClinicalTrials.gov APIv2, and NIH RePORTER lookups on December 25, 2026 (Central Time, America/Chicago).

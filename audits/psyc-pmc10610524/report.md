# Audit Report: psyc-pmc10610524

Overall verdict: FINDING_CONFIRMED (UNDISCLOSED_FUNDING_OR_COI)

## Target Work & Canonical Source Anchors

The target article is "The Healthy Brain Initiative (HBI): A prospective cohort study protocol," published in PLOS ONE on October 27, 2023 (DOI 10.1371/journal.pone.0293634, PMCID PMC10610524, PMID 37889891, publisher ID PONE-D-23-30972). All seven authors list the Department of Neurology, Comprehensive Center for Brain Health, University of Miami Miller School of Medicine: Lilah M. Besser (first and corresponding author, ORCID 0000-0001-9945-0877), Stephanie Chrisphonte, Michael J. Kleiman, Deirdre O'Shea, Amie Rosenfeld, Magdalena Tolea, and James E. Galvin (senior author and principal investigator for all six listed NIH grants). In the JATS XML, Avanti Dey appears with contrib-type="editor" and affiliation Public Library of Science, confirming handling-editor status rather than co-authorship. Editorial dates show receipt on October 6, 2023, acceptance on October 16, 2023 (10-day turnaround, with an editor-report letter stating the submission qualified for expedited acceptance), and publication on October 27, 2023.

All four canonical XML files were retrieved from NCBI E-utilities and pinned by SHA-256 in source_snapshot.json:
1. Target PMC10610524 (240,649 bytes, SHA-256 0189a8773dd00f7516cdf0871076dc7701944af5ba5ddd992a473a5aeb155e3f).
2. Comparator PMC9986707, "Mindfulness and Care Experience in Family Caregivers of Persons Living with Dementia" (Journal of Alzheimer's Disease Reports, DOI 10.3233/ADR-220069, PMID 36891256, published February 14, 2023; Crossref online date February 1, 2023; 154,829 bytes, SHA-256 bf1d1096690b962fa526d3f39182a08b68f1cc966f56b76b46777906528916b0). Crossref and XML author lists confirm two shared authors with PMC10610524: James E. Galvin and Magdalena I. Tolea (initial SC denotes Simone Camacho, not Stephanie Chrisphonte). Funding cites R01AG071514 and R01NS101483.
3. Comparator PMC10701954, "The age-specific comorbidity burden of mild cognitive impairment: a US claims database study" (Alzheimer's Research & Therapy, DOI 10.1186/s13195-023-01358-8, PMID 38057937, received July 19, 2023, accepted November 22, 2023, published December 6, 2023; 111,211 bytes, SHA-256 5ab69ba80676160c3306fd7ba0ff907925fdccc8a9ca573fe330a2535b674914). Funding and grant listings share R01AG071514, R56AG074889, R01NS101483, R01NS101483S1, and R01AG701514S1 (transposed digit matching R01AG071514S1).
4. Comparator PMC11032544, "Patient- and proxy-reported quality of life in advanced dementia with Lewy bodies" (Alzheimer's & Dementia, DOI 10.1002/alz.13745, received October 13, 2023, accepted January 24, 2024, epub February 23, 2024; 135,591 bytes, SHA-256 ec793f0e5d1fddc8534290a61401fb52512a7d38a4e001a7be8632677c8354a7). It cites all six HBI grant identifiers (R01AG071514, R01AG071514S1, R01NS101483, R01NS101483S1, RF1AG075901, R56AG074889).

Cross-audit context from priority_profile.json links James E. Galvin and the University of Miami Miller School of Medicine to a prior confirmed finding in clin-pmc12715698 (a Phase 2 trial of CT1812 published in 2025). That audit confirmed contingency-margin and regression-CI discrepancies (CONTINGENCY_MARGIN_IMPOSSIBILITY and REGRESSION_CI_STAT_IMPOSSIBILITY), which represent a different discrepancy class from the competing-interest omission documented here.

## Audited Claims & Verbatim Quotes

In PMC10610524 (fn[@id='coi001']), the published declaration reads: "Competing Interests: The authors have declared that no competing interests exist." The canonical PLOS ONE printable PDF (page 2) reproduces the identical sentence.

Two protocol tables schedule instruments tied directly to disclosures in the comparator records. Table 2 (pone.0293634.t002) lists "Positive and Negative Appraisals of Caregiving" as a study-partner questionnaire; PMC9986707 explicitly expands the acronym PANAC to that exact instrument title. Table 3 (pone.0293634.t003) schedules "Cognivue® [47]" ("Baseline visit, every follow-up visit") for enrolled participants, and the Introduction mentions monoclonal antibody therapies ("aducanumab, lecanumab, donanemab").

The three comparator declarations state:
- PMC9986707: "JEG is the creator of PANAC and the copyright is held by the University of Miami Miller School of Medicine. JEG has served as a consultant to Alpha Cognition, Biogen, Eisai, Genentech, and Roche. Payments were made to JEG. In conjunction with the University of Miami, JEG is patenting a Brain health platform. The patent is pending."
- PMC10701954: "J.E.G. has provided consultation to Alpha Cognition, Biogen, Cognition Therapeutics, CND Life Sciences, EIP Pharma, Eisai, Eli Lilly, GE Healthcare, Genentech, Otsuka, and Roche. J.G. is the Chief Scientific Officer for Cognivue. J.E.G. is the creator of the Quick Dementia Rating System and holds copyright with the New York University Grossman School of Medicine."
- PMC11032544: "He serves as a consultant for Alpha Cognition, Biogen, Eisai, Eli Lilly, GE Healthcare, Genentech, and Roche. He is an investigator on clinical trials with CND Life Sciences, Cognition Therapeutics, and EIP Pharma. He serves as Chief Scientific Officer for Cognivue."

As a clean arithmetic control, the Sample size/power section states "we calculated that we would need a sample of 500 participants" and "we will need at least 100 (20% with 95% C.I. 82–118) for a minimum prevalence rate of 28%."

## Deterministic Forensic Verification

All four checks were executed with the repository forensic kernel (`tools/forensics/funding_and_coi.py` and `tools/forensics/stat_consistency.py`) using `check_mode="pdf_undisclosed_affiliation_or_funder"` for the three competing-interest comparisons and `contingency` for the sample-size percentage control.

- chk-coi-pmc9986707 (UNDISCLOSED_FUNDING_OR_COI): bio_disclosure_quote_anchored=true, entity_omitted_in_target=true, comparator_disclosure_verified=true across 7 terms (PANAC, Alpha Cognition, Biogen, Eisai, Genentech, Roche, patent). Zero of 7 terms appear in PMC10610524.
- chk-coi-pmc10701954 (UNDISCLOSED_FUNDING_OR_COI): bio_disclosure_quote_anchored=true, entity_omitted_in_target=true, comparator_disclosure_verified=true across 10 terms (Chief Scientific Officer, Alpha Cognition, Biogen, Cognition Therapeutics, Eisai, Eli Lilly, GE Healthcare, Genentech, Otsuka, Roche). Zero of 10 terms appear in PMC10610524.
- chk-coi-pmc11032544 (UNDISCLOSED_FUNDING_OR_COI): bio_disclosure_quote_anchored=true, entity_omitted_in_target=true, comparator_disclosure_verified=true across 9 terms (Chief Scientific Officer, Alpha Cognition, Biogen, Cognition Therapeutics, Eisai, Eli Lilly, GE Healthcare, Genentech, Roche). Zero of 9 terms appear in PMC10610524.
- chk-sample-black-pct-clean (REPRODUCED_CLEAN): 100 / 500 = 20.0% exactly with zero anomalies.

![Competing-interest disclosure timeline comparing PMC10610524 with three comparator records](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

The discrepancy does not depend on any single comparator paper or publication lag. PMC9986707 appeared eight months before PMC10610524, PMC10701954 was submitted on July 19, 2023 (79 days before PMC10610524 was received), and PMC11032544 was received on October 13, 2023 (inside the 10-day window between PMC10610524 submission and acceptance). Even restricting the entity list strictly to roles tied to assessments administered in the HBI protocol itself leaves two direct contradictions: Table 3 schedules Cognivue while omitting the Chief Scientific Officer role, and Table 2 administers Positive and Negative Appraisals of Caregiving while omitting the PANAC copyright statement.

For the clean sample-size check, a Wald 95% confidence interval for p = 0.20 and N = 500 yields 82.47 to 117.53 participants, rounding to the reported 82 to 118 interval. Two incidental non-kernel observations are recorded for completeness: reference 124 (Galvin, 2015, Quick Dementia Rating System) is cited immediately after "Clopper-Pearson interval [124]," and the JATS XML tags NINDS-prefixed awards R01NS101483 and R01NS101483S1 under National Institute on Aging (10.13039/100000049) while the body prose attributes all awards generally to NIH.

## Falsification Checks & Alternative Explanations

Several alternative explanations were tested before confirming the verdict:
1. JATS XML omission: Checking the canonical PLOS ONE printable PDF (28 pages) confirmed that page 2 prints the identical "no competing interests exist" sentence and contains no separate disclosure appendix.
2. Post-hoc relationship onset: PMC9986707 was published in February 2023, PMC10701954 was received July 19, 2023, and PMC11032544 was received October 13, 2023. These dates establish that the disclosed relationships existed before PMC10610524 was accepted on October 16, 2023.
3. Identity disambiguation: Both PMC9986707 and PMC11032544 share institutional context (University of Miami) and exact grant numbers (R01AG071514, R01NS101483) with PMC10610524, ruling out homonym confusion across researchers named Galvin. Note that the term Cognivue itself appears in Table 3 and Methods prose as an assessment device, so it was excluded from the omitted-entity list; only the undisclosed Chief Scientific Officer role and commercial firms were tested.
4. Protocol exemption or editorial wording: PLOS ONE policy asks authors to declare financial and non-financial competing interests, including advisory roles and copyrights relevant to instruments used in a study protocol. Whether any disclosure was omitted from the submission form or narrowed under an editorial judgment cannot be determined from public records alone, so this audit reports the observable textual mismatch without asserting intent.
5. Interim cohort percentages: Reported baseline shares for N = 156 (68% women, 10% Black, 87% White, 3% Asian/mixed, 10% Hispanic) are consistent with integer numerators (106, 16, 136, 5, and 16 respectively) and show no arithmetic conflict.

## Limitations & Scope of Verdict

This audit evaluates only documentary consistency across public open-access XML records and does not inspect private Editorial Manager submission forms, correspondence, or unpublished consulting contracts. James E. Galvin does not carry an ORCID in the JATS XML of PMC10610524 or the three comparator articles, which is why the kernel matched on shared surname alongside independent manual verification of institutional affiliation and overlapping NIH grant numbers. Because PMC10610524 is a study protocol without empirical outcome tables or participant datasets, statistical verification is limited to the sample-size percentage control. The verdict records an observable omission of previously and contemporaneously disclosed competing interests and does not establish fault, motive, or scientific invalidity of the planned cohort study.

## License & AI-Assistance Disclosure

Audit records, prose reports, metadata manifests, and local SVG diagrams in this bundle are released under CC0-1.0. Any verification or reproduction code referenced from the repository operates under Apache-2.0. The target work PMC10610524 is published by PLOS ONE under CC BY 4.0. This audit was generated with AI assistance under the `antigravity-hourly` pipeline using deterministic verification checks executed by the base-branch kernel and manually reviewed against canonical NCBI E-utilities JATS XML and Crossref metadata.

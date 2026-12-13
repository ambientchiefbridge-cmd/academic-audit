# Audit Report: It's personal: biology instructors prioritize personal evidence over empirical evidence in teaching decisions

- Work ID: `educ-pmc4353082`
- Track: `education-policy`
- DOI: `10.1187/cbe.14-05-0084`
- PMCID: `PMC4353082`
- Journal: CBE life sciences education

## Target Work & Canonical Source Anchors

- `pmc_pmc4353082` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=4353082&retmode=xml` (SHA-256: `aca52a00365d5b8057ce0820a8e9141b9f6f755231b4eede45cdba385e877a0e`)

Andrews and Lemons (2015) report a qualitative interview study of 17 undergraduate biology instructors recruited around a National Center for Case Study Teaching in Science professional development conference (University of Georgia IRB exempt project `2013-10146-0`). Each instructor completed a semistructured interview lasting roughly one hour. The authors analyzed verbatim transcripts using three-phase inductive content analysis in ATLAS.ti 7, progressing from an a priori innovation-decision codebook to axial conceptual themes. The JATS XML front matter records receipt on 2014-05-09, revision receipt on 2014-10-28, acceptance on 2014-10-31 (175 days after initial receipt), and publication on 2015-03-02, under monitoring editor Debra Tomanek.

## Audited Claims & Verbatim Quotes

Because the study uses qualitative interview coding rather than inferential hypothesis tests, the empirical claims consist of cohort partitions, participant frequency counts, and editorial provenance metadata. Six canonical source passages anchor the audited checks:

> "under exempt status at the University of Georgia (IRB project 2013-10146-0). Participants The participants included 17 biology instructors from a range of institution types and at various stages of their careers ( Table 1 )." (`.//body`)

> "For this analysis, we compared experienced and new instructors ( Table 1 ) but did not include the intermediate instructors, as the intermediate group included only four instructors, and we thought we would find the most differences between experienced and new instructors." (`.//body`)

> "b All 17 participants reported having supportive colleagues. Additionally, 12 of the 17 participants also reported having unsupportive (six participants) or ambivalent (six participants) colleagues." (`.//table-wrap[@id='T2']`)

> "In summary, of 17 instructors, 16 deferred to personal experiences to explain their rationale for choosing case studies." (`.//body`)

> "Department of Biochemistry and Molecular Biology, University of Georgia, Athens, GA 30602 Tomanek Debra Monitoring Editor" (`front/article-meta`)

> "We interviewed 17 biology instructors who were attempting to implement case study teaching and conducted qualitative text analysis" (`.//abstract`)

In addition, Table 1 enumerates six Experienced instructors (Donna, Lisa, Pamela, David, John, Linda), four Intermediate instructors (Lori, Karen, Susan, Mary), and seven New instructors (Debra, Cynthia, Brenda, Cheryl, Patricia, James, Robert). Table 2 lists ten thematic categories with participant counts ranging from 6 to 17. Supplemental Material Appendices B and C list 41 initial a priori categories and 114 final categories.

## Deterministic Forensic Verification

Six deterministic forensic checks ran against the cached JATS XML record `pmc_pmc4353082`, and every check returned `REPRODUCED_CLEAN`.

1. Sample tier conservation (`chk-sample-tier-conservation`, `supplement_conservation`, mode `denominator_conservation`): Testing `main_text_n = 17` against Table 1 subgroup counts `[6, 4, 7]` with `declared_missing_or_excluded = 0` yields `supplement_sum = 17` and `min_unexplained_gap = 0`. The intermediate subgroup count (`4`) matches the Methods Phase Three narrative.
2. Colleague attitude margin conservation (`chk-colleague-attitude-margins`, `contingency`): Table 2 footnote b partitions the 17 instructors who reported supportive colleagues into 6 who also reported unsupportive colleagues, 6 who also reported ambivalent colleagues, and 5 who reported supportive colleagues only. The vector `[[6, 6, 5]]` sums to `17`, matching `reported_row_totals = [17]` and `stated_subject_n = 17` with zero margin anomalies.
3. Rationale count conservation (`chk-personal-experience-rationale`, `contingency`): The headline count of 16 instructors deferring to personal experience out of 17 forms the `[[16, 1]]` partition with `grand_total = 17` and zero anomalies.
4. Peer-review timeline consistency (`chk-review-timeline`, `editorial_and_cartel_forensics`, mode `review_timeline_impossibility`): Evaluating `received_date = 2014-05-09`, `revised_date = 2014-10-28`, `accepted_date = 2014-10-31`, and `published_date = 2015-03-02` confirms strict chronological order and a 175-day review interval.
5. Monitoring-editor citation concentration (`chk-editorial-citation-concentration`, `editorial_and_cartel_forensics`, mode `editor_or_reviewer_citation_stuffing`): Scanning all 39 bibliography entries (`B1` through `B40`, omitting unused XML identifier `B22`) against monitoring editor Debra Tomanek finds `0` matched references (`0.0%`), below the concentration thresholds (`>= 6` references and `>= 25.0%`).
6. Full-text language-model residue (`chk-llm-prompt-residue`, `llm_and_reference_forensics`, mode `llm_prompt_residue`): Scanning the full JATS XML text produces `0` unquoted conversational boilerplate hits.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For deterministic count conservation in a small qualitative cohort (`N = 17`), any misclassified participant row in Table 1 or duplicate assignment in Table 2 footnote b would perturb the subgroup sum away from 17 by at least 1 instructor (`>= 5.88%` of the cohort). Here, `6 + 4 + 7 = 17` leaves zero slack. Similarly, if the 6 unsupportive-colleague and 6 ambivalent-colleague reports had overlapped rather than being disjoint subsets of the 12 instructors, the footnote total would have been strictly less than 12; the explicit wording `12 of the 17` with `(six participants)` and `(six participants)` requires disjoint groups plus a 5-instructor complement (`6 + 6 + 5 = 17`). All remaining Table 2 category counts (9, 9, 6, 13, 11, 10, 6, 6, 8) lie strictly within `[0, 17]`.

Outside the six formal kernel checks, manual verification of the Methods claim that the final codebook contained "more than twice as many categories as our initial a priori list" compared Supplemental Material Appendices B and C (`supp_14.1.ar7_CombinedSupMats.pdf`): Appendix B contains 41 categories and Appendix C contains 114 categories (ratio `2.78x > 2.0x`). Cross-checking all four DOI-bearing references in the XML against Crossref confirmed matching titles and authors (`B18` truncates its XML author list at 10 authors under journal house style for an 11-author *Science* commentary).

## Falsification Checks & Alternative Explanations

Before classifying every check as clean, potential benign ambiguities and alternative explanations were tested directly against the text and footnotes:

- Subgroup exclusion disclosure: Methods Phase Three omits the 4 intermediate instructors from the Experienced-vs-New thematic comparison, which could have created an apparent `17` vs `13` discrepancy if undisclosed. Both Table 1 and Phase Three explicitly account for all 4 intermediate instructors.
- Overlapping multi-label themes in Table 2: Because participants could contribute quotes to multiple categories, individual category counts in Table 2 are non-exclusive and are not expected to sum to 17 across rows. Only Table 2 footnote b states an explicit partition (`12` of `17` split into `6` and `6`), which conserves `17`.
- Self-citation and editorial timeline checks: The authors cite one prior study by Andrews (`B2`) and one by Lemons (`B40`), representing `5.1%` of the bibliography, while the handling editor (`Debra Tomanek`) appears in `0` of `39` references. The 175-day interval between receipt and acceptance includes a documented revision stamp (`2014-10-28`).

## Limitations & Scope of Verdict

This audit is bounded to the published JATS XML record (`PMC4353082`), its embedded tables and figures, and the linked Supplemental Material PDF containing interview questions and coding lists (`Appendices A-C`). Because the study reports qualitative thematic counts from audiotaped interviews without parametric test statistics (`t`, `F`, `chi2`, `r`), means, standard deviations, or regression estimates, NHST, GRIM, GRIMMER, and SPRITE checks do not apply. Raw interview transcripts and ATLAS.ti coding project files are not publicly deposited for participant confidentiality, so inter-coder quote assignment cannot be independently re-executed beyond verifying published sample conservation, codebook expansion ratios, reference integrity, and editorial metadata.

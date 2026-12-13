# Audit Report: Undergraduate research experiences in biology: alternatives to the apprenticeship model

- Work ID: `educ-pmc3105915`
- Track: `education-policy`
- DOI: `10.1187/cbe.11-03-0028`
- PMCID: `PMC3105915`
- Journal: CBE life sciences education

## Target Work & Canonical Source Anchors

- `pmc_pmc3105915` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=3105915&retmode=xml` (SHA-256: `ac11b4c70bcda82e358d736cd1030d213d8fed6a9cd1a5bcefa94e1592471d95`)

Wei and Woodin (2011), *Undergraduate Research Experiences in Biology: Alternatives to the Apprenticeship Model*, appeared in *CBE—Life Sciences Education* (Vol. 10, Issue 2, pp. 123–131, Summer 2011; PubMed ID `21633057`) under the article category `Features / From the National Science Foundation`. Both authors listed National Science Foundation affiliation (`Arlington, VA 22230`), with an explicit disclaimer stating that opinions, findings, conclusions, or recommendations are those of the authors and do not necessarily reflect NSF views. The canonical JATS XML record (`PMC3105915_fullText.xml`) contains one multi-program summary table (`Table 1`, profiling 14 undergraduate biology research initiatives across four pedagogical categories), zero figures, zero regression or variance-summary tables, zero primary null-hypothesis significance test (`p`-value) statistics, and 20 bibliographic references (`B1`–`B20`, of which 10 carry explicit DOIs and 1 carry an explicit PMID without a DOI). JATS publication history logs `pmc-release` on `2011-06-01` and `pmc-live` on `2011-06-02`, with no received or accepted timestamps in the XML front matter.

## Audited Claims & Verbatim Quotes

We anchored four verbatim passages directly from `pmc_pmc3105915` via `tools/desk.py quote`:

1. **Brandeis Project Laboratory underrepresented-minority (URM) participation (`chk-grim-urm-participation`)**:
   > "minorities to scientific research in the classroom. For example, in Project Laboratory courses, participation by underrepresented minorities was unexpectedly high, 40% (27 of 67 students) across multiple courses (James Morris, personal communication) compared with approximately" (`.//body`)

2. **Article scope and full-text baseline (`chk-llm-prompt-residue`)**:
   > "scientific process to students early, and integrate it into all undergraduate biology courses.” We review a representative sampling of recent innovations integrating scientific research experiences within the biology curriculum. Most (but not all) of the examples given are drawn from the recent literature and from projects" (`.//body`)

3. **Editorial acknowledgment and bibliography concentration (`chk-editorial-citation-concentration`)**:
   > "We thank Sarah Elgin for her insightful and quick editing. Any opinion, findings, and conclusions or recommendations expressed in this material are those" (`.//ack`)

4. **Column classification and publication metadata (`chk-review-timeline`)**:
   > "PMC3105915 PMC3105915.1 3105915 3105915 21633057 10.1187/cbe.11-03-0028 CBE-11-03-0028 1 Features From the National Science Foundation Undergraduate Research Experiences in Biology: Alternatives to the Apprenticeship Model Wei"

Two additional quantitative claims in `Table 1` were cross-checked against external records and arithmetic rules: the HHMI Science Education Alliance entry states that student research produced `"a peer-reviewed paper with 192 authors, most of them undergraduates ( Pope et al ., 2011 )"`, and the Duquesne University Application-Based Service Learning (ABSL) entry reports `"a 40% increase in retention of knowledge 5 mo postcourse when compared with a lecture-only class (55% retention without ABSL vs. 95% with ABSL)"`.

## Deterministic Forensic Verification

All four deterministic kernel checks in `proof.json` executed without error and returned `REPRODUCED_CLEAN`:

1. **GRIM granularity (`chk-grim-urm-participation`, `grim`)**: Modeling the Brandeis Project Laboratory URM participation rate as an unweighted binary `{0, 1}` indicator across `n = 67` students (`items_per_score = 1`, `reported_mean = "0.40"`, `decimals = 2`, `scale_min = 0`, `scale_max = 1`) yields `effective_denominator = 67` and a unique feasible integer sum of `27`. The exact fraction `27 / 67 = 0.402985` rounds to `0.40` (40%) with `min_abs_delta = 0.002985`.
2. **Full-text language-model boilerplate screen (`chk-llm-prompt-residue`, `llm_and_reference_forensics`, mode `llm_prompt_residue`)**: Scanning all body, table, acknowledgment, and reference text nodes extracted from `PMC3105915_fullText.xml` with `paper_studies_llms_or_prompts = false` returned `llm_study_guard_triggered = false`, `total_pattern_hits = 0`, `unquoted_residue_hits = []`, and `matched_excerpt_verified = true`.
3. **Editorial acknowledgment and citation concentration (`chk-editorial-citation-concentration`, `editorial_and_cartel_forensics`, mode `editor_or_reviewer_citation_stuffing`)**: Because `<ack>` credits Sarah Elgin for editing, we tested all `total_references = 20` bibliography entries (`B1`–`B20`) against `handling_editor_surnames = ["Elgin"]` and `target_author_surnames = ["Wei", "Woodin"]`. Elgin appears as an author on `4` references (`B10` Leung et al. 2010; `B12` Lopatto et al. 2008; `B16` Pope et al. 2011; `B18` Shaffer et al. 2010), representing `matched_fraction = 0.2` (20.0%), below both default kernel thresholds (`min_stuffed_refs = 6`, `min_stuffed_fraction = 0.25`).
4. **Publication chronology (`chk-review-timeline`, `editorial_and_cartel_forensics`, mode `review_timeline_impossibility`)**: Evaluating `published_date = "2011-01-01"` under `article_kind = "review"` and `is_invited_or_editorial = true` returned `anomalies = []` and `feasible = true`.

Independent external queries against OpenAlex (for all 10 DOI-bearing citations) and Crossref (for DOI-less citations) confirmed `is_retracted = false` across all 10 DOIs, exact author/title/year alignment, and an exact author count of `192` for Pope et al. (2011, `10.1371/journal.pone.0016329`).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Under the GRIM granularity constraint for `N = 67` unweighted students on a binary indicator, adjacent integer numerators `26` and `28` yield `0.3881` (39%) and `0.4179` (42%), respectively; any reported integer percentage outside `{39%, 40%, 42%}` near `40%` would require a different denominator or non-integer weighting, and `27 / 67` matches the paper's explicitly stated counts without rounding ambiguity. For the editorial-concentration test, reaching the `>= 6` reference and `>= 0.25` fraction thresholds across a 20-entry bibliography would have required at least 6 citations co-authored by the acknowledged editor (30.0%), rather than the 4 observed genomics citations (20.0%).

For the Duquesne ABSL retention statement in Table 1 (`"a 40% increase in retention... (55% retention without ABSL vs. 95% with ABSL)"`), `95% - 55% = 40` percentage points (an absolute difference), whereas the relative percent gain is `(95 - 55) / 55 = 72.7%`. Because both endpoint percentages (`55%` and `95%`) appear immediately in parentheses, the underlying quantitative comparison is unambiguous and reflects percentage-point phrasing rather than an arithmetic error.

## Falsification Checks & Alternative Explanations

All required `REPRODUCED_CLEAN` falsification checks (`methods_quote` and domain checks) were verified directly against `pmc_pmc3105915` and external bibliographic registries:

- **Citation and retraction cross-checks**: None of the 10 DOI-bearing references (`B3`, `B5`, `B7`, `B10`, `B12`, `B16`, `B17`, `B18`, `B19`, `B20`) is flagged as retracted in OpenAlex (`retracted = false` for all 10), and all 10 DOI-less entries (`B1`, `B2`, `B4`, `B6`, `B8`, `B9`, `B11`, `B13`, `B14`, `B15`) correspond to verifiable reports, books, or journal articles (including `B13`, Montero-Rojas et al., 2011, `10.1093/aobpla/plr010`).
- **Editorial relevance**: All four citations co-authored by Sarah Elgin (`B10`, `B12`, `B16`, `B18`) document the Genomics Education Partnership at Washington University and the HHMI Science Education Alliance phage genomics initiative—two flagship programs profiled directly in Table 1—ruling out off-topic citation concentration.
- **JATS XML markup inspection**: In `PMC3105915_fullText.xml`, two `<xref ref-type="bibr">` attributes have swapped `rid` targets: `<xref ref-type="bibr" rid="B9">Leung et al., 2010</xref>` in Table 1 points to `B9` (Laursen et al., 2010), while `<xref ref-type="bibr" rid="B10">Laursen et al., 2010</xref>` in the Outcomes section points to `B10` (Leung et al., 2010). Because the rendered visible text and bibliography entries match their intended authors, this reflects a JATS XML cross-reference tagging swap during typesetting rather than a factual or numerical defect.

## Limitations & Scope of Verdict

This audit is bounded by the structure of `educ-pmc3105915` as a descriptive NSF Features review rather than a primary quantitative study. Because the article reports no primary `t`, `F`, `chi2`, `r`, or `z` test statistics, no `mean +/- SD` tables, no regression coefficients, no raw datasets, and no figures, parametric consistency kernels (`nhst`, `grimmer`, `sprite_milp`, `regression_consistency`, `plot_geometry`, and `reexecution_sandbox`) do not apply. Additionally, JATS XML metadata omits manuscript received and accepted dates, and secondary claims cited from conference proceedings (`AAAS, 2011b`) or personal communications (e.g., James Morris, Brandeis URM counts) cannot be independently re-executed from deposited microdata. Within these documented bounds, all four executed deterministic checks and external bibliographic verifications support `REPRODUCED_CLEAN`.

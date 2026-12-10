# Audit Report: Digital competence in higher education research: A systematic literature review

- Work ID: `educ-pmc9759745`
- Track: `education-policy`
- DOI: `10.1016/j.compedu.2021.104212`
- PMCID: `PMC9759745`
- Journal: Computers & education

## Target Work & Canonical Source Anchors

- `pmc_pmc9759745` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=9759745&retmode=xml` (SHA-256: `3a47734f456e4443a385349c0f1e212bf9c677ece8ac5cb1f1f2d238955a487b`)

This audit examines Zhao, Pinto Llorente, and Sánchez Gómez (2021), "Digital competence in higher education research: A systematic literature review," published in *Computers & education* (Volume 168, 2021, DOI `10.1016/j.compedu.2021.104212`, PMCID `PMC9759745`). Editorial metadata extracted from the canonical JATS XML records submission receipt on 2020-08-11, acceptance on 2021-04-05, and online publication on 2021-04-08 (turnaround 237 days), with no external trial registrations, public code repositories, or supplementary datasets. The study is a PRISMA-guided systematic literature review searching Web of Science and Scopus for English-language, peer-reviewed publications on higher-education digital competence from 2015 to 2021, narrowing 1,410 initial records to 80 full-text quality evaluations and 33 final included studies. All forensic checks in this bundle rely directly on the SHA-256 verified PMC JATS XML full text (`pmc_pmc9759745`).

## Audited Claims & Verbatim Quotes

Five deterministic count and percentage pathways spanning PRISMA attrition, methodology distributions, research-purpose categories, and limitation tallies were anchored to exact JATS XML passages via `tools/desk.py quote`:

1. Initial search and screening attrition (`.//sec[@id='sec2']`): "The initial search resulted in 1410 articles." Followed in Section 2.2.1 by: "against the inclusion and exclusion criteria, resulting that 225 articles were duplicates and 1185 articles needed to be removed which did not meet the inclusion criteria. Then the 80 articles were further read and reviewed with quality criteria".
2. Quality evaluation stage (`.//sec[@id='sec2']`): "The remaining 80 articles were evaluated by a set of quality questions as criteria. From this step, 47 articles were eliminated. In the end, 33 articles were selected to do the analysis and answer the research questions."
3. Limitation summary versus Table 4 (`.//sec[@id='sec3']` and `.//table-wrap[@id='tbl4']`): "that the implementation of the data collection method was the most frequent limitation in the 33 selected researches (n = 14)." And: "reliable data also couldn't be ignored in the researches (n = 7). There were 17 articles that had more than one research limitations while eight selected articles did not indicate their research limitation."
4. Table 3 research methodology and Conclusions share (`.//table-wrap[@id='tbl3']` and `.//sec[@id='sec5']`): "Quantitative methodology PLS-SEM 24 4 Qualitative methodology 2 Mixed methods 2 Delphi study 1", paired with "quantitative research methodology using questionnaires as research instrument was applied by 73% of the selected publications."
5. Research purpose breakdown (`.//sec[@id='sec3']`, `.//sec[@id='sec5']`, `.//sec[@id='sec6']`): "61% (n = 20) of selected publications", "15% (n = 5) of selected publications", "12% evaluating the effect", and "6% each of a total of 33 studies."

## Deterministic Forensic Verification

Running the deterministic `contingency` verification kernel against the canonical XML establishes two `CONTINGENCY_MARGIN_IMPOSSIBILITY` discrepancies alongside three `REPRODUCED_CLEAN` control checks:

- `chk_prisma_screening_conservation` (`CONTINGENCY_MARGIN_IMPOSSIBILITY`): Partitioning the 1,410 initial articles into 225 duplicates, 1,185 inclusion-exclusion removals, and 80 articles advancing to quality review gives `225 + 1,185 + 80 = 1,490` articles, exceeding the reported initial total of `1,410` by `80` (`1,410 - 225 - 1,185 = 0`, leaving zero articles rather than 80).
- `chk_table4_limitations_conservation` (`CONTINGENCY_MARGIN_IMPOSSIBILITY`): Table 4 enumerates all 33 included studies, containing `8` rows marked `"Not mentioned"`, `9` single-limitation rows (Bond et al., 2018; Esteve-Mon et al., 2019; Kim et al., 2019; López-Belmonte et al., 2019; Guillén-Gámez & Mayorga-Fernández, 2020a; Guillen-Gamez et al., 2020; Romero-Tena et al., 2020; Ortega-Sánchez et al., 2020; Sales et al., 2020), and `16` multi-limitation rows (`8 + 9 + 16 = 33`). Combining Section 3.4's prose claims (`17` multi-limitation articles and `8` with no limitation) with Table 4's `9` single-limitation rows produces `17 + 9 + 8 = 34`, violating conservation of `N = 33`. In addition, `8` Table 4 rows list `"lack of data"` or `"Lack of data"` (Blayone et al., 2018; Guillén-Gáme et al., 2018; He et al., 2018; Kim et al., 2018; He & Li, 2019; Kim et al., 2019; López-Belmonte et al., 2019; Ryhtä et al., 2020), whereas prose reports `n = 7`.
- `chk_quality_stage_conservation` (`REPRODUCED_CLEAN`): Quality filtering of 80 papers eliminates 47 and retains 33 (`47 + 33 = 80`).
- `chk_table3_methods_and_pct` (`REPRODUCED_CLEAN`): Table 3 counts (`24 + 4 + 2 + 2 + 1 = 33`) match `N = 33`, and `24 / 33 = 72.73%` rounds cleanly to `73%`.
- `chk_purposes_distribution` (`REPRODUCED_CLEAN`): Research purpose counts (`20 + 5 + 4 + 2 + 2 = 33`) and reported percentages (`61%`, `15%`, `12%`, `6%`, `6%`) match exact rounding (`60.61%`, `15.15%`, `12.12%`, `6.06%`).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Both confirmed discrepancies follow transparent arithmetic mechanisms without requiring any assumption beyond the published text. In Section 2.2, subtracting the 225 duplicates from 1,410 initial records gives exactly `1,410 - 225 = 1,185`, which is the deduplicated screening pool rather than the count excluded for failing inclusion criteria. For 80 articles to advance from those 1,185 deduplicated articles to quality review, exactly `1,185 - 80 = 1,105` articles (not `1,185`) could have been removed at the inclusion-exclusion step; conversely, removing 1,185 non-qualifying articles after removing 225 duplicates requires `1,490` initial records to leave 80. In Section 3.4, Table 4's row-level tags match the prose counts for data-collection limitations (`n = 14`), sample-size limitations (`n = 12`), and `"Not mentioned"` (`n = 8`), showing that the prose statements `17` multi-limitation studies (actual: `16`) and `n = 7` lack-of-data studies (actual: `8`) reflect manual tallying errors of `+1` and `-1` against the 33-row table rather than missing studies.

## Falsification Checks & Alternative Explanations

All surrounding sections, table structures, and appendix records were inspected for footnotes, overlapping categories, or alternative denominators that might reconcile the counts. Neither Section 2.2 nor Table 4 carries any footnote redefining subsets or overlapping exclusions. In Section 2.2.1, the text sequentially states that 225 articles were duplicates, 1,185 were removed for failing inclusion criteria, and "Then the 80 articles" entered quality review, ruling out an interpretation in which the 80 articles were a subset of the 1,185 removed papers. In Table 4, each of the 33 rows corresponds to a distinct included study, and none of the 9 single-limitation rows contains compound clauses or secondary delimiters (each names a single phrase: `"Sample size."`, `"Lack of data."`, `"Self-reported data."`, or `"Implementation of the data collection method."`), excluding ambiguity in splitting multi-limitation rows. Likewise, all 8 lack-of-data rows use the explicit phrase `"lack of data"` or `"Lack of data"`, independent of the 2 rows mentioning `"lack of previous research studies on the subject"`.

## Limitations & Scope of Verdict

This audit evaluates internal arithmetic, percentage rounding, and table-to-text conservation across the canonical PMC JATS XML full text (`pmc_pmc9759745`). The paper contains no inferential NHST statistics, continuous means with standard deviations, regression confidence intervals, clinical trial registrations, or linked code repositories, so those verification layers were not applicable. The three embedded figure images (`gr1_lrg.jpg`, `gr2_lrg.jpg`, `gr3_lrg.jpg`) were not digitized or inspected at pixel level, and bibliographic cross-checks of the 84 cited works against external metadata were not executed beyond precheck DOI scanning (0 retracted DOIs flagged). The two confirmed discrepancies are reporting-level count and screening-attrition errors; they do not invalidate the clean arithmetic of the 33-study methodological, participant, and research-purpose distributions, nor do they imply any conclusion regarding authorial intent.

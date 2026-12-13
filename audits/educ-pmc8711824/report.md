# Audit Report: Fourteen Recommendations to Create a More Inclusive Environment for LGBTQ+ Individuals in Academic Biology

- Work ID: `educ-pmc8711824`
- Track: `education-policy`
- DOI: `10.1187/cbe.20-04-0062`
- PMCID: `PMC8711824`
- Journal: CBE life sciences education

## Target Work & Canonical Source Anchors

Cooper et al. (2020), "Fourteen Recommendations to Create a More Inclusive Environment for LGBTQ+ Individuals in Academic Biology," is a peer-reviewed essay in *CBE—Life Sciences Education* (Vol. 19, Issue 3, article es6, `10.1187/cbe.20-04-0062`). The essay organizes fourteen pedagogical, mentoring, and research-survey recommendations for academic biology across five thematic sections, accompanied by two summary tables (Table 1 summarizing the recommendations and Table 2 providing a 44-term glossary), one figure (Figure 1 showing a student name tent), and a five-page supplementary PDF (`cbe-19-es6-s001.pdf`). As a literature-synthesis and policy essay (`article-type="other"` in JATS XML), the paper reports no new empirical dataset, hypothesis tests, or primary summary statistics.

The audit anchors directly to the canonical PubMed Central JATS XML snapshot (`pmc_pmc8711824`):

- `pmc_pmc8711824` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8711824&retmode=xml` (SHA-256: `9c4cd1c6e4ab95ce5f53770cf03d2bd985636c8d26475295f1504d9238d333d6`).
- JATS editorial metadata records submission on `2020-04-06`, revision receipt on `2020-05-11`, acceptance on `2020-05-20` (44-day review turnaround), PMC release on `2020-09-01`, and Cynthia Brame as Monitoring Editor.
- Crossref REST API and EuropePMC REST API queries anchored canonical bibliographic metadata for Blackless et al. (2000) (`10.1002/(sici)1520-6300(200003/04)12:2<151::aid-ajhb1>3.0.co;2-f`, PMID `11534012`) and the interACT Committee Against Torture search records.

## Audited Claims & Verbatim Quotes

In Recommendation 11 ("Discuss the Full Range of Gender and Sexuality in Biology Class"), the essay cites `Blackless, 2000` for an intersex prevalence range:

> "or discussing that it is common to have a range. For example, instructors might note that 1 in 1500 to 2000 people is intersex ( Blackless, 2000 ). To facilitate these lessons, we suggest using case" (`.//body`)

In the bibliography (`ref id="B146"`), the corresponding reference entry lacks a DOI or PMID and reads verbatim:

> "Blackless , M. ( 2000 ). Recommendations from interACT: Advocates for Intersex Youth regarding the List of Issues for the United States for the 59th Session of the Committee Against Torture . Human Biology , 12 , 151 - 166 ." (`.//ref-list`)

The essay also states its methodological basis in the abstract (`xpath: .//abstract`):

> "Rooted in prior literature and the collective expertise of the authors who identify as members and allies of the LGBTQ+ community, we present a set of actionable recommendations to help biologists, biology educators, and biology education researchers be more inclusive of individuals with LGBTQ+ identities."

Editorial metadata in the JATS XML front matter records the handling monitoring editor (`Brame Cynthia Monitoring Editor`) and review dates (`Fall 2020 19 3 396626 es6 06 4 2020 11 5 2020 20 5 2020`).

## Deterministic Forensic Verification

Four deterministic checks in `proof.json` were executed against the SHA-256-verified JATS XML and canonical bibliographic snapshots:

1. **DOI-less Reference Check (`b146_doiless_chimera`, `llm_and_reference_forensics`, mode `doiless_phantom_reference`)**: Evaluating `B146` (`claimed_author_surnames: ["Blackless"]`, `claimed_year: 2000`, `claimed_journal: "Human Biology"`, `claimed_title: "Recommendations from interACT: Advocates for Intersex Youth regarding the List of Issues for the United States for the 59th Session of the Committee Against Torture"`) against 10 candidates returned by Crossref and EuropePMC produced zero verified matches (`verified_match: null`, `best_title_jaccard: 0.2941` against `10.1017/s000293000075682x`, `best_surname_overlap: 0`). The kernel returned `PHANTOM_OR_MISMATCHED_CITATION`.
2. **LLM Prompt Residue Check (`llm_prompt_residue_scan`, `llm_and_reference_forensics`, mode `llm_prompt_residue`)**: Scanning the full JATS XML text detected 0 conversational AI boilerplate or refusal hits (`total_pattern_hits: 0`, `unquoted_residue_hits: []`), returning `REPRODUCED_CLEAN`.
3. **Peer-Review Timeline Check (`editorial_review_timeline`, `editorial_and_cartel_forensics`, mode `review_timeline_impossibility`)**: Checking `received_date: 2020-04-06`, `revised_date: 2020-05-11`, `accepted_date: 2020-05-20`, and `published_date: 2020-09-01` (`article_kind: "essay"`) confirmed strictly monotonic review chronology with a 44-day turnaround and zero anomalies (`REPRODUCED_CLEAN`).
4. **Editor Citation Concentration Check (`editorial_citation_stuffing`, `editorial_and_cartel_forensics`, mode `editor_or_reviewer_citation_stuffing`)**: Screening all 160 extracted `<ref>` entries in `PMC8711824` for the disjoint handling editor surname `Brame` found 0 matched references (`0.0%`, `REPRODUCED_CLEAN`).

Outside the four kernel checks, batch screening of all 54 bibliography entries carrying explicit DOIs against OpenAlex resolved 54 of 54 entries cleanly with zero retracted works. Spot inspection of the remaining references noted one secondary URL paste error in `B76` (`Morris, B. J. (2018)`), which attaches the NPR survey PDF URL from `B81` (`legacy.npr.org/documents/2017/nov/npr-discrimination-lgbtq-final.pdf`) to an American Psychological Association web essay.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

`B146` exhibits a bibliographic chimera combining elements from two distinct sources. First, the author (`Blackless, M.`), publication year (`2000`), volume (`12`), and page range (`151-166`) correspond to Melanie Blackless, Anthony Charuvastra, Amanda Derryck, Anne Fausto-Sterling, Karl Lauzanne, and Ellen Lee (2000), "How sexually dimorphic are we? Review and synthesis," published in the *American Journal of Human Biology*, 12(2), 151–166 (`10.1002/(sici)1520-6300(200003/04)12:2<151::aid-ajhb1>3.0.co;2-f`, PMID `11534012`), with the journal title truncated to `Human Biology`. Second, the article title in `B146` ("Recommendations from interACT: Advocates for Intersex Youth regarding the List of Issues for the United States for the 59th Session of the Committee Against Torture") comes from an unrelated NGO submission by interACT: Advocates for Intersex Youth to the United Nations Committee Against Torture.

To reproduce a clean citation match (`title_jaccard >= 0.55` and `surname_overlap >= 1`), `B146` would need either to list the actual article title ("How sexually dimorphic are we? Review and synthesis") alongside all six authors and the full journal title *American Journal of Human Biology*, or to cite the interACT UN Committee Against Torture submission under its organizational author and submission year rather than under `Blackless, M. (2000)` and `Human Biology, 12, 151-166`. Notice also that PubMed (`PMID 11534012`) records that Blackless et al. (2000) estimated deviations from ideal male or female sex development at "as high as 2% of live births" and corrective genital surgery at "1 and 2 per 1,000 live births (0.1-0.2%)", whereas the `1 in 1500 to 2000` figure cited in Recommendation 11 is smaller by roughly an order of magnitude than `0.1-0.2%` and is commonly associated with intersex advocacy summaries such as interACT or ISNA rather than Blackless et al. (2000)'s headline figure.

## Falsification Checks & Alternative Explanations

Before classifying `B146` as a mismatched citation, several benign explanations were tested and ruled out:

- **Journal abbreviation or indexing gap**: Crossref and EuropePMC both index the 2000 Blackless et al. article under `10.1002/(sici)1520-6300(200003/04)12:2<151::aid-ajhb1>3.0.co;2-f` and `PMID 11534012` with identical volume (`12`) and pages (`151-166`). Thus, `B146` is not an unindexed grey-literature record; its volume and pagination map uniquely to "How sexually dimorphic are we? Review and synthesis" in *American Journal of Human Biology*.
- **Alternate Blackless publication in 2000**: EuropePMC query `AUTH:Blackless AND PUB_YEAR:2000` returned exactly one publication (`PMID 11534012`), confirming no separate 2000 article by Blackless exists on pages 151–166 of *Human Biology*.
- **Citation-manager import or copy-paste artifact**: While reference-manager autofill or manual bibliography editing can accidentally merge metadata fields from two sources stored in the same folder (an interACT NGO PDF and Blackless et al., 2000), the resulting published record still points readers to a nonexistent journal article combining incompatible title, author, and venue metadata.
- **Timeline and editorial anomalies**: The 44-day peer-review span, two-stage submission-to-revision-to-acceptance dates, and 0% citation rate to the monitoring editor show no timeline inversion or citation-concentration anomaly.

## Limitations & Scope of Verdict

This audit applies strictly to the published JATS XML text (`PMC8711824`), its 160-item reference list, editorial timeline metadata, and five-page supplementary PDF (`cbe-19-es6-s001.pdf`). Because `educ-pmc8711824` is a conceptual and policy essay without original empirical datasets, raw survey files, or inferential statistical tables, numeric distribution checks such as GRIM, GRIMMER, SPRITE, and NHST test-statistic recomputations are inapplicable and were not run. Screening of DOI-less non-journal web links (organizational homepages, news articles, and university resource pages) outside Crossref and EuropePMC was limited to automated lookup of journal-formatted citations and manual inspection of `B76` and `B146`; unindexed web URLs that may have moved or expired since February 2020 were not treated as bibliographic chimeras. The finding is purely descriptive of the observable bibliographic mismatch in `B146` and carries no inference regarding author intent.

# Audit Report: Broadening Participation in Biology Education Research: Engaging Community College Students and Faculty

- Work ID: `educ-pmc5459264`
- Track: `education-policy`
- DOI: `10.1187/cbe.16-10-0289`
- PMCID: `PMC5459264`
- Journal: CBE life sciences education

## Target Work & Canonical Source Anchors

This audit examines Schinske et al. (2017), "Broadening Participation in Biology Education Research: Engaging Community College Students and Faculty," published in *CBE—Life Sciences Education* (`16:mr1`, Summer 2017; DOI `10.1187/cbe.16-10-0289`; PMCID `PMC5459264`). The target report summarizes the Building Capacity for Biology Education Research at Community Colleges meeting held October 16–17, 2015, in Denver, Colorado (supported by NSF grant no. 1534195), and presents a literature review of seven journals publishing biology education research (BER) between January 2012 and September 2015. Across those seven journals, the authors cataloged 57 community college (CC) BER articles by publication type, main topic, and author institutional affiliation, alongside 136 authorship instances.

The primary canonical source anchor is the SHA-256-pinned PubMed Central JATS XML file:

- `pmc_pmc5459264` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=5459264&retmode=xml` (SHA-256: `be91e67cac8ae34b65c165b38d052edf279a3b7c5d5448c9514584b69c6309d4`)

This audit also inspected the two embedded figure images (`mr1fig1.jpg` and `mr1fig2.jpg`) and the publisher-hosted combined supplemental file (`supp_16.2.mr1_CombinedSupMats.pdf`, Parts A–E) referenced directly in `pmc_pmc5459264`.

## Audited Claims & Verbatim Quotes

Table 1 (`xpath: .//table-wrap[@id='T1']`) reports journal-level and aggregate counts across the seven sampled journals:

> "3-year period a Journal Total papers CC BER papers % CC BER Advances in Physiology Education 243 1 0.4 The American Biology Teacher 557 14 2.5 Anatomical Sciences Education 239 1 0.4 BioScience 36 b 1 2.8 CBE—Life Sciences Education 249 7 2.8 Journal of College Science Teaching 257 17 6.6"

> "Science Teaching 257 17 6.6 Journal of Microbiology and Biology Education 196 16 8.2 Total 1741 57 3.2 a See Supplemental Material, Part A, for complete citations for all CC BER articles"

Table 1 footnote `b` explains the denominator for *BioScience*:

> "See Supplemental Material, Part A, for complete citations for all CC BER articles found. b The total for BioScience includes only the number of education-related publications during the specified time period. BioScience"

In the Results prose (`xpath: .//body`), the authors summarize CC coauthorship by article type and total authorship instances:

> "Ten of the 57 CC BER papers in our sample (18%), including six of the 28 “research articles” (21%), had no CC-affiliated coauthor (Supplemental Material, Part A). The 57 papers included a total of 136 instances of authorship, with 66 of those (49%) being individuals from CCs. In other words, a little more than half (51%) of CC BER authorship came from individuals not affiliated with CCs."

Figure 1 (`mr1fig1.jpg`) plots the exact distribution of publication types for the 57 sampled papers as `Research Article = 27`, `Teaching Tip = 17`, `Essay = 6`, `Case Study = 5`, `Review Article = 1`, and `Editorial = 1`. Supplemental Material Part A lists all 57 articles individually by journal, article type, topic, total authors, and CC authors.

## Deterministic Forensic Verification

Four deterministic checks were executed against `pmc_pmc5459264` and cross-verified against Figure 1 and Supplemental Material Part A:

1. **Table 1 margin and percentage conservation (`chk_table1_total_and_pct`, `contingency`)**: Each individual journal row percentage reproduces cleanly to one decimal place (`1/243 = 0.41%`, `14/557 = 2.51%`, `1/239 = 0.42%`, `1/36 = 2.78%`, `7/249 = 2.81%`, `17/257 = 6.61%`, `16/196 = 8.16%`). However, the seven journal totals sum to `243 + 557 + 239 + 36 + 249 + 257 + 196 = 1,777` papers, not the printed Total of `1,741` (a 36-paper deficit). Meanwhile, the seven CC BER counts sum to `1 + 14 + 1 + 1 + 7 + 17 + 16 = 57`, which matches the printed `57`. Computing the percentage directly from the printed Total row (`57 / 1,741`) gives `3.2740%` (which rounds to `3.3%`), contradicting the printed `3.2%`. This yields `CONTINGENCY_MARGIN_IMPOSSIBILITY`.
2. **Research article denominator conservation (`chk_research_articles_conservation`, `supplement_conservation`)**: The Results text reports `28` research articles (`6 / 28 = 21.43%`, reported as `21%`) while explicitly citing Supplemental Material Part A. Both Figure 1 and Supplemental Material Part A classify `27` articles as Research (`21` with one or more CC coauthors and `6` with zero CC coauthors), alongside `17` Teaching Tips, `6` Essays, `5` Case Studies, `1` Review Article, and `1` Editorial (`27 + 17 + 6 + 5 + 1 + 1 = 57`). Comparing the main-text `28` against the `21 + 6 = 27` partition in Supplemental Material Part A produces an unexplained gap of `-1` article (`SUPPLEMENT_CONSERVATION_OR_SUPPRESSION_ANOMALY`), and `6 / 27` equals `22.22%` (`22%`) rather than `21%`.
3. **Authorship count conservation (`chk_authorship_counts_clean`, `contingency`)**: Summing the `Total Number of Authors` and `Number of CC Authors` columns across all 57 rows in Supplemental Material Part A yields `136` total authorship instances and `66` CC authorship instances (`70` non-CC). Exact shares are `66 / 136 = 48.53%` (`49%`) and `70 / 136 = 51.47%` (`51%`), reproducing cleanly (`REPRODUCED_CLEAN`). Similarly, `10` of `57` articles in Part A list zero CC authors (`10 / 57 = 17.54%`, or `18%`), matching the text.
4. **LLM prompt-residue screening (`chk_llm_prompt_residue_clean`, `llm_and_reference_forensics`)**: Automated screening of the full JATS XML text detected zero unquoted LLM prompt or refusal patterns (`REPRODUCED_CLEAN`).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Both confirmed discrepancies have exact arithmetic counterfactuals that explain how the printed figures arose:

- **Table 1 omission of *BioScience* from the total denominator**: Summing the six strictly education-focused journals without *BioScience* gives `243 + 557 + 239 + 249 + 257 + 196 = 1,741`. Adding *BioScience* (`36` education-related articles) yields `1,777`. Because `57 / 1,777 = 3.2077%` rounds to `3.2%`, whereas `57 / 1,741 = 3.2740%` rounds to `3.3%`, the printed `3.2%` was computed using the full `1,777` denominator before `1,741` was entered into the printed Total cell. Even if *BioScience* had been omitted from both numerator and denominator (`56 / 1,741 = 3.2165%`, or `3.2%`), that alternative contradicts the printed `57` CC BER papers in Table 1, the main text, and Supplemental Material Part A (which includes Musante 2012 from *BioScience*).
- **Research article count (`28` vs `27`)**: Under the consensus categorization in Figure 1 and Supplemental Material Part A (`27` Research Articles, `30` non-Research articles across five other types), `28` Research Articles would require `58` total articles (`28 + 30`), contradicting the sample size of `57`. Conversely, holding the `6` zero-CC-author research articles fixed against `27` total research articles shifts the share from `21.43%` (`21%`) to `22.22%` (`22%`).

## Falsification Checks & Alternative Explanations

Before confirming either discrepancy, alternative explanations were tested against the paper's footnotes, methods, and supplemental files:

- **Rounding tolerance**: For Table 1, one-decimal rounding around `3.2%` spans `[3.15%, 3.25%)`. The exact ratio `57 / 1,741 = 3.2740%` exceeds `3.25%` under both round-half-up and round-half-even rules. For the research-article percentage, integer-percent rounding around `21%` spans `[20.5%, 21.5%)`, whereas `6 / 27 = 22.2222%` exceeds `21.5%`.
- **Footnote `b` exclusion hypothesis**: Footnote `b` in Table 1 states only that *BioScience*'s count (`36`) restricts the denominator to education-related articles rather than basic science articles. It does not state that *BioScience* was excluded from the seven-journal total, and *BioScience*'s single CC BER essay (Musante 2012) is retained in the `57` count in Table 1, the main text, Figure 1, Figure 2, and Supplemental Material Part A.
- **Topic-grouping check in Figure 2**: Figure 2 (`mr1fig2.jpg`) displays `Curricula/Teaching Methods = 47`, `Equity/Diversity = 4`, `Transfer/Degrees = 2`, and `Other = 4` (sum = `57`), whereas Supplemental Material Part A uses `Curricula/Pedagogy = 45`, `Equity/Diversity = 4`, `Transfer = 2`, and six specific `Other` labels (`Anecdote`, `Professional Development`, `Grades`, `Service Learning`, `Value of Ethical Training`, `Call for Research`). Mapping two classroom-focused labels (such as `Grades` and `Service Learning`) into `Curricula/Teaching Methods` accounts for `45 + 2 = 47` and `6 - 2 = 4`; because Part C allows custom `Other` labels and editorial consolidation is plausible, Figure 2 was not flagged as an arithmetic defect.

## Limitations & Scope of Verdict

This audit is restricted to internal consistency, arithmetic conservation, and text-residue checks across the canonical JATS XML (`pmc_pmc5459264`), the two embedded figures (`mr1fig1.jpg`, `mr1fig2.jpg`), and Supplemental Material Parts A–E (`supp_16.2.mr1_CombinedSupMats.pdf`). Independent re-crawling of the 2012–2015 publication archives of the seven journals to verify the raw article denominators (`243`, `557`, `239`, `36`, `249`, `257`, `196`) was outside the scope of this audit, as was independent author-institution verification for the `54` unique CC individuals and `9` repeat CC authors beyond the author counts tabulated in Supplemental Material Part A. Neither discrepancy alters the qualitative conclusion of Schinske et al. (2017) that CC contexts represented approximately 3.2% of sampled BER articles (`57 / 1,777`) and that roughly one-fifth of research articles (`22%` rather than `21%`) lacked CC-affiliated coauthors. All findings describe observable arithmetic differences in published records without attributing cause or intent.

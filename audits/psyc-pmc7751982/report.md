# Forensic Verification Report: Eating pleasure scoping review (PMC7751982)

## Target Work & Canonical Source Anchors

We audited Alexandra Bedard, Pierre-Olivier Lamarche, Lucie-Maude Gregoire, Catherine Trudel-Guy, Veronique Provencher, Sophie Desroches, and Simone Lemieux (2020), "Can eating pleasure be a lever for healthy eating? A systematic scoping review of eating pleasure and its links with dietary behaviors and health," PLoS ONE (DOI: 10.1371/journal.pone.0244292; PMCID: PMC7751982; PMID: 33347469; published 2020-12-21). Across 83 DOI-bearing citations, 83 PubMed-indexed citations, PRISMA flow totals, Table 3 and Table 4 counts, supplemental S2 Table partitions, OSF protocol documentation, figure panels, and reviewer-timeline metadata, almost all elements reproduce cleanly. One bibliography entry, Reference 62, carries a mismatched DOI resolving to an unrelated article.

Canonical records are anchored across repeat fetches by SHA-256:

- Target article JATS XML (PMC7751982): https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7751982&retmode=xml (sha256: 40fa77ec19876b528081a332e3bc8a69021f5b9df906fd5dee624f0998ef8119).
- Target article publisher PDF (PMC7751982.1.pdf): https://pmc-oa-opendata.s3.amazonaws.com/PMC7751982.1/PMC7751982.1.pdf (sha256: 724c329d2458ba0d2facbb4213aee0b3288d90f41e06d736186dc6646cf6002a).
- OpenAlex canonical record for DOI 10.1080/10408398.2017.1355775 (Ahmed and Rashid, 2017/2019): openalex-immutable.v1 (sha256: 6e458625dacbab59eb00d6c4a6109a3ad2833f94ab0d797628016cf4af10ad53).
- OpenAlex canonical record for DOI 10.1006/appe.1999.0244 (Rozin et al., 1999): openalex-immutable.v1 (sha256: 721ec1c3579223149de3a2a0dee4d256f1b9fc4d8e3e1218faed450ff026a76b).
- Figure 1 S3 image (pone.0244292.g001.jpg): https://pmc-oa-opendata.s3.amazonaws.com/PMC7751982.1/pone.0244292.g001.jpg (sha256: 3ad9c4e58ec0603a0e005d5449f27da9a3efa754aa63824b2cd09ad202eba475).
- Figure 2 S3 image (pone.0244292.g002.jpg): https://pmc-oa-opendata.s3.amazonaws.com/PMC7751982.1/pone.0244292.g002.jpg (sha256: 818cfd8509e40e814012212ff7f71726e50772b345f4a7e12013450a176cb65b).
- Pre-submission OSF scoping review protocol (osf.io/5p7b8, 2020-04-20): https://osf.io/download/h9vwe/ (sha256: 2cf915c1b7dd6ea6334dafa204df542397fd03a692597ba824a2060ebbabd40a).

![PMC7751982 Reference 62 Citation Identifier Cross-Binding](diagrams/mechanism.svg)

## Audited Claims & Verbatim Quotes

Methods section sec007 invokes Reference 62 to justify exempting fruits and vegetables from the single-food exclusion criterion ("except for vegetables and fruits, as they are considered as the cornerstone of a healthy diet [62]"). In the JATS bibliography (`/pmc-articleset/article/back/ref-list/ref[62]`), Reference 62 states: "62 Wallace TC , Bailey RL , Blumberg JB , Burton-Freeman B , Chen CYO , Crowe-White KM , et al Fruits, vegetables, and health: A comprehensive narrative, umbrella review of the science and recommendations for enhanced public policy to improve intake . Crit Rev Food Sci Nutr . 2019 : 1 10.1080/10408398.2017.1355775 31267783". On page 41 of PMC7751982.1.pdf, the same entry prints `Crit Rev Food Sci Nutr. 2019: 1.` followed by `https://doi.org/10.1080/10408398.2017.1355775` and `PMID: 28799777`.

Clean comparator anchors audited in proof.json include Reference 69 (`10.1006/appe.1999.0244`, Rozin et al., 1999), Table 3 publication types (`66 (60.0)`, `5 (4.5)`, `39 (35.5)` for Q1 n = 110; `44 (97.8)`, `1 (2.2)` for Q2 n = 45), Table 4 sensory and social dimension counts (`56 (50.9)` and `47 (42.7)` out of 110), PRISMA screening totals (`1,396` full-text records yielding `119` inclusions and `1,277` exclusions), and Q3 participant sex sums (`7,835` women, `1,569` men, and `839` unspecified summing to `10,243`).

## Deterministic Forensic Verification

Running `verify_citation_forensics` across all 83 DOI-bearing bibliography entries confirms a single identifier mismatch alongside clean reproduction across every other quantitative, structural, and bibliographic check.

| Audited element | Reported value | Canonical or recomputed check | Verdict |
| --- | --- | --- | --- |
| Reference 62 DOI | 10.1080/10408398.2017.1355775 | Ahmed and Rashid (2017), Jaccard 0.0588, 0 shared authors | Mismatched citation |
| Remaining 82 DOI references | Including Ref 69 (10.1006/appe.1999.0244) | Ref 69 Jaccard 1.0, 5/5 authors; all 82 resolve cleanly | Clean |
| PubMed retraction check (83 PMIDs) | PMID 31267783 et al. | 0 retractions, 0 missing records | Clean |
| PRISMA Fig 1 & S2 Table (s002.docx) | 119 included (75 + 5 + 39) | Exclusions sum 1,277; Q1=110, Q2=45, Q3=12 papers | Clean |
| Table 3 & Table 4 margins | 9 blocks x 3 columns; 22 rows | Every count sum and 1-decimal % matches denominator | Clean |
| Q3 sex counts (sec024) | 7,835 + 1,569 + 839 = 10,243 | Exact sum; 76.5%, 15.3%, 8.2% | Clean |
| Fig 1 vs. Fig 2, PDF, LLM, timeline | 165-day review; 46-p PDF | SSIM 0.2125, 0 LLM hits, 0 editor coauthored works | Clean |

For Reference 62, the canonical OpenAlex and Crossref records for DOI `10.1080/10408398.2017.1355775` (and PubMed PMID `28799777`, printed in the PDF) resolve to Waqas Ahmed and Summer Rashid (2017 epub / 2019; 59(1):1-13), "Functional and therapeutic potential of inulin: A comprehensive review." Only the non-stopword token "comprehensive" overlaps with Wallace et al. ("review" is a standard stopword), giving a title Jaccard similarity of `0.0588` (`< 0.10`) and `0` shared surnames across all six named Wallace et al. authors.

Priority-profile context links `psyc-pmc7751982` by journal (`PLoS ONE`) to previously confirmed findings including `appl-pmc4348538` (`PHANTOM_OR_MISMATCHED_CITATION`), `appl-pmc10256178` and `appl-pmc9140236` (`RATIO_CI_OR_SUBGROUP_ARITHMETIC_IMPOSSIBILITY`), `appl-pmc11616879`, `clin-pmc5884496`, `clin-pmc7808620`, `clin-pmc9714926`, `educ-pmc3729464`, `educ-pmc4053379`, and `educ-pmc4229187`, plus catalog-related Université Laval records `nutr-pmc13717860`, `psyc-pmc8770773`, and `prec-pmc6322352` (not yet audited). Notably, `appl-pmc4348538` documented this same `PLoS ONE` JATS `<pub-id pub-id-type="doi">` mismatch pattern, attributed in both cases to automated XML production reference linking. All determinations here derive solely from `PMC7751982`.

## Counterfactual Mechanism & Sensitivity Analysis

PubMed record `31267783` confirms that Taylor C. Wallace et al., "Fruits, vegetables, and health: A comprehensive narrative, umbrella review of the science and recommendations for enhanced public policy to improve intake," appeared online ahead of print on July 3, 2019 (`2019: 1`, later paginated as `Crit Rev Food Sci Nutr. 2020;60(13):2174-2211`) under DOI `10.1080/10408398.2019.1632258`. Meanwhile, in the authors' April 2020 OSF protocol (`osf_protocol_5p7b8_pdf`, reference [39]), Wallace et al. is cited cleanly as `Crit Rev Food Sci [Online]` with no erroneous DOI.

Both Ahmed and Rashid (epub 2017; paginated `2019;59(1):1-13`) and Wallace et al. (`epub 2019: 1`) share the same journal (`Critical Reviews in Food Science and Nutrition`) and initial page `1` in 2019. During journal typesetting and reference linking, automated lookup of `Crit Rev Food Sci Nutr. 2019: 1` bound Reference 62 to Ahmed and Rashid's DOI (`10.1080/10408398.2017.1355775`) and PMID (`28799777`) in the PDF, whereas PubMed/PMC JATS processing later attached Wallace et al.'s real PMID (`31267783`) without removing the mismatched DOI. Correcting `<pub-id pub-id-type="doi">` to `10.1080/10408398.2019.1632258` resolves the discrepancy with zero effect on screening criteria, extracted counts, or conclusions.

Non-kernel editorial observations checked across the full text do not alter conclusions: Table 3 footnotes g and h (and S2 Table footnotes b and c) still read `Q. 3, n = 13` (matching the 13 intervention rows in Table 5) while Q3 discipline rows sum cleanly to `11` independent interventions; Results section sec015 describes `26/66 (39.4%)` psychology journals as "one third"; sec021 swaps `[31]` for `[160]` inside the 6-study bracket for favorable diet quality (`sec020` correctly lists `[160]`); and sec018 aggregates `126,368 participant units` across Table 5 (computing `67.7%` women over sex-specified respondents, `84,866 / 125,384`, and summing pre/post counts `325+338+79+73 = 815` from [136] into both `126,368` and Q3's `839` unspecified participants).

## Falsification Checks & Alternative Explanations

We tested and excluded three benign explanations for Reference 62:

- Single-digit typo or preprint/erratum redirect: Comparing `10.1080/10408398.2017.1355775` against Wallace et al.'s actual DOI `10.1080/10408398.2019.1632258` shows differences in both submission year (`2017` vs. `2019`) and all seven manuscript digits (`1355775` vs. `1632258`). Crossref and OpenAlex confirm neither redirects to Wallace et al.
- Injected downstream XML artifact absent from publisher release: Both PLOS S3 JATS XML (`PMC7751982.1.xml`) and NCBI efetch XML contain `<pub-id pub-id-type="doi">10.1080/10408398.2017.1355775</pub-id>`, and publisher PDF page 41 also prints both that DOI and Ahmed and Rashid's PMID `28799777`.
- Missing non-DOI references or editorial conflict: Crossref screening of the 47 non-DOI, non-PMID, non-URL references verified the peer-reviewed articles, books, and five theses; PubMed queries found 0 co-authored articles between handling editor Hans De Steur and all 7 study authors and 0 citations to De Steur; ORCID portfolio screening for Alexandra Bedard (`0000-0002-0526-6022`) and Lucie-Maude Gregoire (`0000-0002-9485-0481`) plus a 35-paper OpenAlex/PMC lab sweep on Simone Lemieux found no COI contradictions or cross-paper figure reuse.

## Limitations & Scope of Verdict

We verified JATS XML, publisher PDF, S3 images, DOCX supplements (S1-S4, S1 File PRISMA-ScR, Response to Reviewers), OSF protocol `5p7b8`, and Crossref/PubMed/OpenAlex records without re-screening the 18,002 EndNote deduplicated titles or 1,396 full-text exclusions from raw bibliographic exports. The verdict applies specifically to Reference 62's mismatched DOI `10.1080/10408398.2017.1355775`; all 82 other checked DOIs, all 83 PMIDs, all PRISMA totals, and all Table 3 and Table 4 summary counts reproduce cleanly, leaving the scoping review's conceptual and intervention conclusions intact.

## License & AI-Assistance Disclosure

This verification report, structured proof (`proof.json`), and SVG diagram are dedicated to the public domain under CC0-1.0, and the repository verification software is licensed under Apache-2.0. Excerpts and metadata from Bedard et al. (2020, PMC7751982) are cited under the article's Creative Commons Attribution (CC BY 4.0) license. An AI coding assistant (antigravity-hourly) assisted in executing deterministic forensic verification scripts and drafting this report from verified tool outputs.

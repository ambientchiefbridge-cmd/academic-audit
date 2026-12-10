# Computational Audit: The PRISMA 2020 Statement (BMJ, PMC8005924)

## Target Work & Canonical Source Anchors

This audit evaluates Page et al. (2021), "The PRISMA 2020 statement: an updated guideline for reporting systematic reviews," published in the BMJ (DOI `10.1136/bmj.n71`, PMCID `PMC8005924`, accepted 2021-01-04, published 2021-03-29; received date and handling editor are not listed in the JATS XML header). The work belongs to the `ml-compbio` track under the `stratified_random` stratum and is indexed with 26 authors led by Matthew James Page (Monash University) with joint senior authors Joanne E. McKenzie and David Moher.

The primary canonical anchor is the NCBI PMC JATS XML full text (`pmc_pmc8005924`, SHA-256 `9fd3cb22916d875f8fab848265d6abece60a8a744361c7caaa404763fc825365`), fetched from `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8005924&retmode=xml`. Four cited OpenAlex canonical snapshots are pinned alongside the XML record to anchor deterministic bibliography checks: Ref 1 (`10.1038/nature25753`, `oa_ref1_nature25753`), Ref 35 (`10.1016/j.jclinepi.2021.02.003`, `oa_ref35_jclinepi2021`), Ref 41 (`10.1136/bmj.n160`, `oa_ref41_bmjn160`), and Ref 69 (`10.1136/bmjopen-2018-026589`, `oa_ref69_bmjopen2018`).

Cross-audit catalog metadata in the priority profile records factual links connecting authors, institutions, and the journal to previously audited works in the archive. Author-level links connect Elizabeth Loder to `appl-pmc8546498` (confirmed regression consistency finding) and `ml-pmc11019967` (reproduced clean), Cynthia D. Mulrow to `nutr-pmc2020496` (confirmed contingency margin finding), David Moher to `nutr-pmc2844943` (confirmed arithmetic impossibility finding), and Matthew James Page to `ml-pmc8005925` (reproduced clean, the companion PRISMA 2020 Explanation and Elaboration article). Institutional links also connect the University of Bristol (`appl-pmc8159796`, `appl-pmc4995441`), Harvard University (`appl-pmc8546498`, `clin-pmc5884496`, `huma-pmc3279742`), The University of Texas at San Antonio Health Science Center (`nutr-pmc2020496`), McMaster University (`nutr-pmc2844943`), Oregon Health and Science University (`psyc-pmc7790395`), University College London (`huma-pmc4727787`), and Brigham and Women's Hospital (`ml-pmc11019967`), plus a same-journal link to BMJ (`appl-pmc8546498`). Those catalog links are statistical context for prioritization only; every claim in `PMC8005924` is evaluated independently on its own canonical XML record.

## Audited Claims & Verbatim Quotes

Because PRISMA 2020 is a reporting guideline rather than an empirical trial or observational dataset, its verifiable quantitative claims consist of its guideline development survey counts, meeting attendance counts, checklist item partitions across Tables 1 and 2, adherence-review counts in the Discussion, conflict-of-interest disclosures, and its 72-entry bibliography.

Development survey and meeting counts (`/pmc-articleset/article/body/sec[1]/p`):

> Systematic review methodologists and journal editors were invited to complete the online survey (110 of 220 invited responded). We discussed proposed content and wording of the PRISMA 2020 statement, as informed by the review and survey results, at a 21-member, two-day, in-person meeting in September 2018 in Edinburgh, Scotland. Throughout 2019 and 2020, we circulated an initial draft and five revisions of the checklist and explanation and elaboration paper to co-authors for feedback. In April 2020, we invited 22 systematic reviewers who had expressed interest in providing feedback on the PRISMA 2020 checklist to share their views (via an online survey) on the layout and terminology used in a preliminary version of the checklist. Feedback was received from 15 individuals

Checklist partition (`/pmc-articleset/article/body/sec[2]/sec[2]/p[1]`):

> The PRISMA 2020 checklist includes seven sections with 27 items, some of which include sub-items ( table 1 ).

Adherence intervention evaluation count (`/pmc-articleset/article/body/sec[3]/p[3]`):

> However, of 31 interventions proposed to increase adherence to reporting guidelines, the effects of only 11 have been evaluated, mostly in observational studies at high risk of bias due to confounding.

Pinned bibliography entries (`/pmc-articleset/article/back/ref-list/ref[1]`, `ref[35]`, `ref[41]`, `ref[69]`):

> 1 Gurevitch J Koricheva J Nakagawa S Stewart G . Meta-analysis and the science of research synthesis . Nature 2018 ; 555 : 175 - 82 . . 10.1038/nature25753 29517004

> 35 Page MJ McKenzie JE Bossuyt PM . Updating guidance for reporting systematic reviews: development of the PRISMA 2020 statement . J Clin Epidemiol 2021 ; S0895-4356(21)00040-8 . 10.1016/j.jclinepi.2021.02.003 . 33577987

> 41 Page MJ Moher D Bossuyt PM . PRISMA 2020 explanation and elaboration: updated guidance and exemplars for reporting systematic reviews. BMJ 2021 ; 372 : n160 . 10.1136/bmj.n160 . PMC8005925 33781993

> 69 Blanco D Altman D Moher D Boutron I Kirkham JJ Cobo E . Scoping review on interventions to improve adherence to reporting guidelines in health research . BMJ Open 2019 ; 9 : e026589 . . 10.1136/bmjopen-2018-026589 31076472 PMC6527996

## Deterministic Forensic Verification

![Mechanism diagram](diagrams/mechanism.svg)

Seven deterministic kernel checks were executed against the canonical XML and pinned OpenAlex records, supported by a full-document sweep of all tables, boxed text elements, footnotes, and all 68 references containing DOIs.

First, `chk_survey_response_margins` applies `verify_contingency` to the two guideline development surveys reported in the Development section. The online methodologist and editor survey (110 respondents, 110 non-respondents, row total 220, 50.0%) and the April 2020 checklist feedback survey (15 respondents, 7 non-respondents, row total 22, 68.2%) satisfy integer conservation with zero anomalies. Cross-checking the Acknowledgments section confirms 15 named individuals thanked for preliminary checklist feedback, matching the reported count of 15 respondents exactly. Cross-checking the Contributors footnote confirms that 26 co-authors are listed and exactly five (TCH, JMT, EAA, SEB, and LAM) did not attend the September 2018 Edinburgh development meeting, leaving 21 attending co-authors in exact agreement with the "21-member" description in the body text.

Second, `chk_prisma_table1_partition` applies `verify_contingency` to the section-by-section structure of Table 1 (`id="tbl1"`). Counting every row in the JATS XML `<tbody>` confirms seven top-level sections containing 27 main numbered items: Title (1), Abstract (1), Introduction (2), Methods (11), Results (7), Discussion (1), and Other information (4), summing to 27. Counting sub-items (10a-10b, 13a-13f, 16a-16b, 20a-20d, 23a-23d, and 24a-24c) yields 1 + 1 + 2 + 17 + 11 + 4 + 6 = 42 discrete item rows plus 7 section headers (49 `<tbody>` rows total). Inspection of Table 2 (`id="tbl2"`, PRISMA 2020 for Abstracts) likewise confirms 6 sections totaling 12 items (1 + 1 + 4 + 2 + 2 + 2 = 12) and 18 `<tbody>` rows including section headers.

Third, `chk_adherence_and_feedback_counts` verifies integer margin conservation for the adherence-intervention count cited in the Discussion (11 evaluated and 20 unevaluated out of 31 proposed interventions, 35.5%) alongside the 15 of 22 reviewer-feedback partition.

Fourth, four pinned `citation_forensics` checks (`chk_cite_ref1_gurevitch`, `chk_cite_ref35_methods`, `chk_cite_ref41_ee`, and `chk_cite_ref69_blanco`) verify exact DOI resolution, author surname overlap, and title Jaccard similarity (1.0000 for all four) against OpenAlex canonical snapshots. Beyond those four pinned checks, an exhaustive probe checked all 68 DOIs across all 72 references in `<ref-list>`. Sixty-seven DOIs passed `verify_citation_forensics` directly as clean matches. The sole remaining DOI, Ref 58 (`10.5281/zenodo.3994319`, McGuinness 2020, PRISMA-Checklist v1.0.0), resolves in OpenAlex under its Zenodo concept DOI (`10.5281/zenodo.3994318`) with identical author (`McGuinness`) and identical software title ("mcguinlu/PRISMA-Checklist: Initial release for manuscript submission").

## Counterfactual Mechanism & Sensitivity Analysis

Under the deterministic checks applied here, a finding would trigger if any reported survey count exceeded its denominator, if the itemized Table 1 rows failed to sum to 27 main items across seven sections, if a declared absence of competing interests contradicted FundRef or JATS metadata, or if any cited DOI resolved to completely disjoint authors and an unrelated title (title Jaccard below 0.10 and zero shared surnames). None of those failure modes occurs.

One minor editorial artifact was observed during full-XML bibliography inspection and evaluated for counterfactual impact: Ref 15 and Ref 16 in `<ref-list>` both list Liberati et al. (2009), PLOS Medicine `10.1371/journal.pmed.1000100` (identical citation duplicated in the numbered reference list). Because both entries resolve to the exact cited work with identical authors and title, that duplicate listing is a benign copyediting artifact rather than a mismatched or phantom citation and does not alter any quantitative claim or reporting recommendation.

## Falsification Checks & Alternative Explanations

Before finalizing the `REPRODUCED_CLEAN` verdict, five potential false-positive and false-negative pathways were tested. First, PRISMA 2020 was intentionally co-published simultaneously across multiple journals including BMJ (`ml-pmc8005924`) and PLOS Medicine (`ml-pmc8007028`) to maximize dissemination of the reporting standard; matching text across official co-publications is expected editorial practice and is excluded from unattributed overlap checks. Second, Table 1, Table 2, Box 1 (Glossary), Box 2 (Noteworthy changes), and Summary Points contain no summary-statistic tables (zero `mean +/- SD` cells, zero NHST test statistics, and zero regression CI tuples), confirming that automated statistical table extractors reported zero candidates because the document is a reporting guideline rather than because of XML parsing loss.

Third, the Competing interests and Funding footnotes in `/pmc-articleset/article/back/notes[2]/fn-group` were inspected in full. The authors make no blanket claim of zero competing interests; instead, they disclose editorial roles at BMJ (EL), PLOS Medicine (MJP), Journal of Clinical Epidemiology (ACT, MJP, TL, EMW, DM), Systematic Reviews (DM, LAS, LS, JMT, ACT, JG), Campbell Collaboration (VW), EQUATOR centres (DM, IB, TCH), personal fees from Elsevier (TCH) and AJPH (EMW), and salary support from Evidence Partners Inc. (JMT). Fourth, checking Ref 58 (`10.5281/zenodo.3994319`) confirmed Zenodo concept-versus-version DOI indexing rather than a misdirected DOI. Fifth, all 4 non-DOI references (Refs 9, 43, 45, 46: Open Medicine 2009 PRISMA reprint, Cochrane Handbook v6.0, Cooper et al. 2019 handbook, and Institute of Medicine 2011) were verified in XML as valid books, web handbooks, or PubMed-indexed articles (`PMC3090117`, `PMID 24983062`).

## Limitations & Scope of Verdict

This `REPRODUCED_CLEAN` verdict covers the deterministic numerical counts, checklist structural partitions, funding and competing-interest disclosures, and bibliography DOI accuracy present inside the published BMJ JATS XML (`PMC8005924`). It does not audit raw survey response microdata from the 110 development-survey respondents (which are summarized separately in Ref 35, `10.1016/j.jclinepi.2021.02.003`), nor does it evaluate the external PDF supplements (`pagm061899.w1.pdf`, `pagm061899.w2.pdf`) or the empirical effectiveness of PRISMA 2020 adherence in downstream systematic reviews.

## License & AI-Assistance Disclosure

This audit bundle (narrative report, proof metadata, and local SVG diagram) is dedicated to the public domain under CC0-1.0, and the verification tooling in the repository is licensed under Apache-2.0. This audit was drafted and verified with AI assistance using model identifier `antigravity-top10`, with every verbatim quote, SHA-256 hash, and deterministic kernel check verified mechanically by the repository verification suite.

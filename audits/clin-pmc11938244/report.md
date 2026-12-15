# Audit Report: Assessing the prevalence, quality and compliance of data-sharing statements in gastroenterology publications: a cross-sectional analysis.

- Work ID: `clin-pmc11938244`
- Track: `clinical-trials`
- DOI: `10.1136/bmjopen-2024-092490`
- PMCID: `PMC11938244`
- Journal: BMJ open

## Target Work & Canonical Source Anchors

The audited article is a cross-sectional meta-research report published in BMJ open in 2025. It asks whether original research articles in five gastroenterology journals include a data-sharing statement (DSS), and it reports counts of those statements by journal, study design, publication year, article access, study topic and funding source. The canonical source is the PMC JATS XML record for PMC11938244, retrieved from NCBI E-utilities and pinned by the SHA-256 hash in the source snapshot (source id `pmc_pmc11938244`). The abstract states that 953 articles met the inclusion criteria and that 400 of them (400/953; 42.0%) contained a DSS.

The record contains one main-text table with the study characteristics (Table 1), one regression table (Table 2), and figure captions for Figures 1 to 3. Figure 1 lists exclusions, and Figures 2 and 3 show DSS trends over time. No value in this report was read off a figure image. Journal-level counts appear only in the Results text, because the record has no journal-level table. The record lists no trial registration identifiers, and the precheck found no linked code repository.

## Audited Claims & Verbatim Quotes

The audit covers the arithmetic of the printed counts and percentages, which can be recomputed from the article text and tables alone. Eight checks were run. Five check the study-characteristic blocks of Table 1 (study design, year, article access, study topic and funding source). Each block has a total column with denominator 953 and a presence column with denominator 400. Three check counts printed in the Results text: the journal denominators, the journal DSS numerators, and the outcome of the authors who were contacted.

The Table 1 locator is the study-design row, verbatim: "Clinical trial 734 (77.0%) 337 (84.3%)". The abstract locator reads: "Of the 953 articles that met inclusion criteria, 400 (400/953; 42.0%) contained a DSS." The journal counts are located in the Results sentence "Gut (90/150; 60.0%) and the Journal of Hepatology (71/139; 51.1%)", and the contacted-author outcome in "the majority did not reply (153/284; 53.9%)".

The methods locators are three sentences. For Table 1 the descriptive analysis is described as computing "the frequencies and percentages" across categories. For the journal counts, the authors state that "we assessed all articles from each journal for screening and analysis". For the author contact, the text states that "we emailed the corresponding author of each article and proposed these two questions".

## Deterministic Forensic Verification

Printed values are the counts, denominators and percentages that appear in Table 1 or in the Results text. Derived values are the "absent" row of each Table 1 block, computed as the total column minus the presence column. For example, 734 - 337 = 397 clinical trials had no DSS, and the absent row sums to 553 = 953 - 400. No value was read off a figure.

All eight checks returned REPRODUCED_CLEAN from the kernel:

- chk-1 (contingency, study design): the presence and absent rows reproduce the printed totals 734, 182, 15, 19 and 3, and the row margins 400 and 553. All ten printed percentages reproduce at one decimal place.
- chk-2 (contingency, year): six year categories, with twelve printed percentages reproducing.
- chk-3 (contingency, article access): two categories, four printed percentages reproducing.
- chk-4 (contingency, study topic): two categories, four printed percentages reproducing.
- chk-5 (contingency, funding source): eight categories, sixteen printed percentages reproducing.
- chk-6 (supplement conservation, journal denominators): 194 + 150 + 139 + 214 + 256 = 953, matching the main-text N.
- chk-7 (supplement conservation, journal DSS numerators): 159 + 90 + 71 + 47 + 33 = 400, matching the abstract count.
- chk-8 (supplement conservation, contacted authors): 153 + 30 + 20 + 31 + 50 = 284. The three responder categories 30, 20 and 31 sum to 81, which is the denominator printed for each of those three shares.

Rounding. Each printed percentage lies within half a unit of its last printed decimal place of the exact count-based value. Several presence-column cells sit exactly on the boundary, for example 53/400 = 13.25%, printed as 13.3%, and 83/400 = 20.75%, printed as 20.8%. These reproduce under round-half-up and are not treated as discrepancies. The largest ratio of deviation to half a unit is 1.000 for those boundary cells, and 0.741 for 30/81 = 37.04%, printed as 37.0%. The headline figure 400/953 = 41.97% against the printed 42.0% deviates by 0.027 points against a half-unit of 0.05.

Table 2 was recomputed outside the kernel and is not counted. For each of its ten rows, the printed z value agrees with the printed estimate divided by its standard error, within the rounding interval implied by three decimal places. The two-sided normal p value from each printed z reproduces the printed p value to three decimals. For the impact-factor row, the ratio from printed values is 2.556, with a rounding interval of 2.523 to 2.589, against a printed z of 2.585. The model degrees of freedom and random-effect variance are not reported, so these values are not used as checks.

Discrepancies seen but not counted. These are text-level mismatches and are recorded here only:

- The methods state that e-publication dates included studies from 2016 and 2017. Table 1 and the Results report years 2018 to 2023 only, and those year rows sum to 953 with no 2016 or 2017 row.
- The Results report 30 refusals among the 81 responding authors (30/81). The Discussion reports 28 authors who refused. The two figures differ by two.
- The Results describe hospitals, universities and private entities as the least common funding sources. Table 1 lists private funding at 63, which is above not funded at 33.
- Table 2 contains the funding labels "Government, industry" and "Government, private". These are not Table 1 categories. Table 1 reports the category "Multiple" with 260 articles.
- The Results describe 50 authors as unable to be contacted, and give itemised reasons of 19 and 21 (40 in total). The text says "such as", so the remaining ten are not itemised.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism tested here is the partition of each sample into mutually exclusive categories. If any category count were off, the categories would fail to sum to the printed total. Every check in this set sums exactly to its printed total, so no alternative count is needed to reproduce the printed figures.

For the printed percentages, the relevant sensitivity bound is half a unit of the last printed decimal place. Each value falls inside that bound when recomputed from its printed count and printed denominator. For the contacted-author block, 81 equals the sum of the three printed responder counts (30 + 20 + 31), so no alternative denominator is required. For the journal counts, each journal carries its own printed denominator, and the five denominators sum to the 953 articles stated in the abstract without any exclusion term.

No finding was confirmed, so no counterfactual summary is reported.

## Falsification Checks & Alternative Explanations

Each check carries a methods locator as its falsification field. The locators state that frequencies and percentages were computed across the categories shown in Table 1, that each journal's articles were assessed for screening and analysis, and that corresponding authors were contacted by email. These statements match the denominators used in the checks.

Alternative explanations were considered as follows. First, the absent rows in the Table 1 checks are derived rather than printed. Their consistency tests the printed totals against the printed presence counts, not the underlying data extraction. Second, boundary cells reproduce only under round-half-up. A round-half-even convention would move some of them by one tenth of a point. This is a rounding convention question and is not a count mismatch. Third, no whole row of Table 1 duplicates another row across all its values, and no cloned value tuple was flagged by the precheck. Fourth, the journal counts are read from the Results text rather than from a table, so the reconstruction depends on that text being accurate.

## Limitations & Scope of Verdict

The verdict of REPRODUCED_CLEAN covers eight recomputed count checks, all of which passed. These checks confirm that the printed counts add up to their stated totals and that the printed percentages reproduce at their stated precision. The verdict does not evaluate the accuracy of data extraction, the coding of DSS themes, the specification of the regression in Table 2, or the methods used to contact authors.

Figures 1 to 3 were not used for any value. The supplemental materials and the OSF repositories cited in the article were not retrieved into the cached record, so the raw screening and thematic data were not checked. The journal-level counts come from the Results text, and the Table 2 recomputation is reported above but is not counted. The discrepancies listed under the verification section were recorded without being counted and remain open questions for the authors.

# Audit Report: Long-Term Safety Evaluation of Ubrogepant for the Acute Treatment of Migraine: Phase 3, Randomized, 52-Week Extension Trial.

- Work ID: `clin-pmc7004213`
- Track: `clinical-trials`
- DOI: `10.1111/head.13682`
- PMCID: `PMC7004213`
- Journal: Headache

## Target Work & Canonical Source Anchors

- `pmc_pmc7004213` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7004213&retmode=xml` (SHA-256: `bab44754ba45b7342c61568045030ce90f97d0f48b7b27d39bd2aba4348bf0b9`)
- `ctgov_nct02828020` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT02828020` (SHA-256: `0ffe3dc0bbea37171f3dd578b5f9bb78aa670583153ee4f20020a5df3b6ccf60`)
- `ctgov_nct02867709` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT02867709` (SHA-256: `062105a69f1cae82843fdc0fae7935a31d298b7e1f470cf346813038d26694b0`)
- `ctgov_nct02873221` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT02873221` (SHA-256: `ce9a112c871fe466ffecf85deae5e0d99d645551228a663088eebe639bc8fa46`)

The paper reports a 52-week safety extension of ubrogepant at 50 mg and 100 mg, published in Headache in 2020. Its safety population is printed as n = 404 (50 mg) and n = 409 (100 mg). The JATS full text contains four tables: Table 1 (overall adverse events), Table 2 (adverse events in at least 2% of participants, by preferred term), Table 3 (cardiovascular adverse events of special interest) and Table 4 (hepatic laboratory parameters, with a usual-care arm). The paper prints one figure, which this audit did not use. Precheck recorded a Crossref update from an erratum (DOI 10.1111/head.14080, dated 2021-03-18). The erratum was read at its DOI during review. It says the authors reported several errors in the paper, and it reprints Tables 2 and 3 and Figure 1. It corrects both table cells flagged below. This audit tests the original article text held by PMC, which still carries the original values. The three ClinicalTrials.gov records were cached, but no registry comparison was run.

## Audited Claims & Verbatim Quotes

The audit tested the printed count and percentage pairs in the four tables against their printed denominators. Table 1 uses the header denominators n = 404 and n = 409. Tables 2 and 3 use the same header denominators. Table 4 prints a denominator in each cell (397, 399 or 406), and each cell was checked against its own printed denominator. Every sealed check carries a verbatim locator produced by `desk.py quote`, and its `verbatim_quote` contains the numbers under test. Representative locators:

- Table 2 cells for depression: "Depression 1 (3.2) 5 (1.2)", inside the Table 2 locator.
- Table 3 cells for ventricular extrasystoles: "Ventricular extrasystoles 0 1 (0.5)", inside the Table 3 locator.
- Table 2 footnote used as the table-level falsification anchor: "Participants are counted only once within each preferred term."

The paper's claims in these tables are counts of participants with each event. The audit makes no claim about the drug's efficacy and does not evaluate the paper's narrative conclusions.

## Deterministic Forensic Verification

Rows run: 77 contingency checks (Table 1: 4 rows; Table 2: 22 rows; Table 3: 20 rows; Table 4: 30 rows; Results text: 1). Rows sealed: 77. Each check passes the printed count, its denominator and its printed percentage (one decimal) to the contingency kernel. The check table is built from each printed count and the complement (denominator minus count), which the kernel uses only for its table arithmetic. Each arm's percentage is tested by exact division and rounding to one decimal, with both half-up and half-even variants accepted.

Result: 74 rows REPRODUCED_CLEAN. 3 rows CONTINGENCY_MARGIN_IMPOSSIBILITY, all sealed as findings:

- F1, Table 2, depression, 50 mg: printed 1 (3.2%). The exact value is 1/404 = 0.2475%, which rounds to 0.2%. The 100 mg cell (5 of 409 = 1.22%, printed 1.2%) reproduces. The printed 3.2% corresponds to a count of 13 (13/404 = 3.218%). The erratum reprints this cell as 1 (0.2).
- F2, Table 3, ventricular extrasystoles, 100 mg: printed 1 (0.5%). The exact value is 1/409 = 0.2445%, which rounds to 0.2%. The printed 0.5% corresponds to a count of 2 (2/409 = 0.489%). The surrounding total favours the printed count of 1: the 100 mg "Cardiac arrhythmias" row (printed 5) equals the sum of its five preferred terms (1 + 1 + 1 + 1 + 1) only when this row is 1. A count of 2 would make the preferred-term sum 6 against a category count of 5, which requires one participant to appear in two preferred terms under the printed once-per-preferred-term rule. The erratum reprints this cell as 1 (0.2).
- F3, Results text, preventive treatment: "n = 102 [25%] in each group". The groups are 417 (usual care), 404 and 409. 102/404 = 25.25% and 102/409 = 24.94% round to 25%, but 102/417 = 24.46% rounds to 24%. The miss is 0.54 points against a 0.5-point tolerance (tier 3). The erratum does not change this sentence.

Printed, derived and figure values: every count, denominator and percentage above is printed in the tables. Derived values are the complements (denominator minus count), the implied counts 13 and 2, and the alternative denominators in the reruns below. No value was read from the figure.

Rows not sealed, with reasons:

- Table 2, Epididymitis (1 (3.2%)) and Testicular pain (1 (3.2%)) are marked with the footnote that percentages are relative to participants of the appropriate sex. The male denominator is not printed. The only integer that reproduces 3.2% from a count of 1 is 31, which is back-solved from the same percentage, so testing it would be circular. Not sealed.
- Table 1, Deaths (0) and Table 3 and Table 4 cells printed only as counts of 0, such as 0/397: no printed percentage, so there is nothing to reproduce. Not sealed.
- Count-only sums (no printed percentage to reproduce, so not substantive, not sealed): the 50 mg "Cardiac arrhythmias" preferred terms sum to 4, matching the category count; the 100 mg category sums to 5, matching; the 100 mg "CNS vascular disorder" terms sum to 2, matching. The 50 mg "Hypertension" category is printed as 13, while its preferred terms sum to 14 (8 + 1 + 3 + 1 + 1). The footnote says participants are counted once per preferred term, so one participant appearing in two hypertension terms would produce this sum. The paper does not state this, so the sum is reported and not tested.

Table 2 footnote inclusion rule: the original footnote says only events reported in at least 2% of participants in any treatment group are shown, while the rows "Migraine" (1.5%, 1.0%) and "Abdominal pain" (1.0%, 0.5%) show no arm at or above 2%. The erratum explains this: its footnote adds that the rule includes the usual care group, whose data are not shown.

Usual care denominator: the Results text prints 4/398 for ALT or AST elevations, while Table 4 and the Discussion print 4/397. The erratum corrects the text to 4/397.

Table 4 denominators: the headers print n = 417, 404 and 409 for usual care, 50 mg and 100 mg, while every hepatic cell prints 397, 399 or 406. The cell denominators reproduce every printed percentage. The text read for this audit does not explain the difference, and no kernel test decides it. Reported as an observation.

Rows that miss or sit near a rounding threshold (exact value within 0.005 percentage points of a rounding boundary). All of these reproduce, but the printed value depends on the exact boundary:

- Table 2, Urinary tract infection: 22/404 = 5.4455% (printed 5.4)
- Table 2, Nausea: 19/409 = 4.6455% (printed 4.6)
- Table 2, Depression: 1/404 = 0.2475% (printed 3.2)
- Table 3, Sinus tachycardia: 1/404 = 0.2475% (printed 0.2)
- Table 3, Atrioventricular block first degree: 1/404 = 0.2475% (printed 0.2)
- Table 3, Cardiac flutter: 1/404 = 0.2475% (printed 0.2)
- Table 3, Sinus bradycardia: 1/404 = 0.2475% (printed 0.2)
- Table 3, Blood pressure diastolic increased: 1/404 = 0.2475% (printed 0.2)
- Table 3, Hypertensive crisis: 1/404 = 0.2475% (printed 0.2)
- Table 3, Prehypertension: 1/404 = 0.2475% (printed 0.2)
- Table 4, ALT >=1x ULN: 122/406 = 30.0493% (printed 30.0)
- Table 4, ALT >=1.5x ULN: 55/406 = 13.5468% (printed 13.5)
- Table 4, ALT >=5x ULN: 1/397 = 0.2519% (printed 0.3)
- Table 4, ALT >=10x ULN: 1/406 = 0.2463% (printed 0.2)
- Table 4, AST >=5x ULN: 1/397 = 0.2519% (printed 0.3)
- Table 4, AST >=5x ULN: 1/399 = 0.2506% (printed 0.3)
- Table 4, AST >=20x ULN: 1/406 = 0.2463% (printed 0.2)
- Table 4, ALT or AST >=3x ULN: 5/399 = 1.2531% (printed 1.3)
- Table 4, ALT or AST >=5x ULN: 1/397 = 0.2519% (printed 0.3)
- Table 4, ALT or AST >=20x ULN: 1/406 = 0.2463% (printed 0.2)
- Table 4, Bilirubin total >=1.5x ULN: 5/399 = 1.2531% (printed 1.3)
- Table 4, Bilirubin total >=2x ULN: 1/397 = 0.2519% (printed 0.3)
- Table 4, Bilirubin total >=2x ULN: 3/399 = 0.7519% (printed 0.8)
- Table 4, Bilirubin total >=3x ULN: 1/399 = 0.2506% (printed 0.3)
- Table 4, Bilirubin total >=3x ULN: 1/406 = 0.2463% (printed 0.2)
- Table 4, Alkaline phosphatase >=1.5x ULN: 1/399 = 0.2506% (printed 0.3)
- Table 4, Alkaline phosphatase >=1.5x ULN: 1/406 = 0.2463% (printed 0.2)
- Table 4, Alkaline phosphatase >=2x ULN: 1/397 = 0.2519% (printed 0.3)
- Table 4, Alkaline phosphatase >=2x ULN: 1/399 = 0.2506% (printed 0.3)
- Table 4, Concurrent ALT or AST >=3x ULN and bilirubin >=1.5x ULN: 1/406 = 0.2463% (printed 0.2)
- Table 4, Concurrent ALT or AST >=3x ULN and bilirubin >=2x ULN: 1/406 = 0.2463% (printed 0.2)
- Table 4, Potential Hy's law: 1/406 = 0.2463% (printed 0.2)

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For F1, the printed 3.2% reproduces at the printed denominator of 404 only with a count of 13 (13/404 = 3.218%). With the printed count of 1, the value is 0.2475%. The mismatch does not depend on the rounding convention: 0.2475 is below the 0.25 boundary, so it rounds to 0.2 under both half-up and half-even rules, and no rounding setting turns a count of 1 into 3.2%.

For F2, the printed 0.5% reproduces at the printed denominator of 409 only with a count of 2 (2/409 = 0.489%). With the printed count of 1, the value is 0.2445%. The kernel found no tie at the rounding boundary in either finding.

For F3, a count of 103 in the usual care group would round to 25% (103/417 = 24.70%), but the text states 102 in each group, and three groups of 102 give the printed total of 306.

Sensitivity to the denominator, rerun for each finding under the benign alternative the paper does not rule out. For F1, the printed count of 1 gives 3.2% only for a denominator of 31 (1/31 = 3.226%). For F2, the printed count of 1 gives 0.5% for any integer denominator from 182 to 222 inclusive. These reruns do not clear either finding, because the paper does not footnote depression or ventricular extrasystoles as sex-specific or as a subgroup with a printed denominator, and no printed n in that range appears for those rows.

The mechanism diagram shows the pattern: printed count, printed denominator, recomputed percentage, and printed percentage.

## Falsification Checks & Alternative Explanations

Each FINDING_CONFIRMED check was run through the falsification fields required by the CONTINGENCY_MARGIN_IMPOSSIBILITY verdict. The table footnotes were read and recorded as `table_footnotes_checked`. Neither table prints a missing-data footnote. The footnote quotes stored in `missing_data_footnote_quote` are the nearest printed table footnotes, which state the inclusion rule and the once-per-preferred-term counting rule (Table 2) and the category rule (Table 3). They do not describe missing data.

The alternative explanations considered for F1 and F2 are:

1. The printed count is correct and the printed percentage is wrong. Under this reading the depression cell would read 0.2% and the ventricular extrasystoles cell would read 0.2%. This explanation is consistent with the arithmetic and with the Table 3 category total for F2.
2. The printed percentage is correct and the printed count is wrong. Under this reading the depression cell count would be 13 and the ventricular extrasystoles cell count would be 2. This is consistent with the printed percentages but not with the F2 category total.
3. A different denominator. Depression would need 31 and ventricular extrasystoles would need 182 to 222. Neither denominator is printed or footnoted for these rows.
4. A rounding convention. Half-up and half-even both give 0.2% for both cells. The rounding convention does not explain either mismatch.
5. The published erratum (DOI 10.1111/head.14080). It reprints both cells as 1 (0.2), which confirms the first explanation: the counts were right and the printed percentages were wrong.

F1 and F2 therefore describe errors in the original article that its authors corrected in March 2021. They remain sealed because the original text still prints them. For F3, the benign reading is that one bracket gives an approximate share for three groups of nearly equal size. The overall figure, 306 (24.9%) of 1230, reproduces.

## Limitations & Scope of Verdict

This audit covers the four tables in the JATS full text, the printed counts, denominators and percentages in those tables, and the category totals within them. It does not cover the figure, the supplementary material (precheck recorded one supplement file, which was not analysed), the ClinicalTrials.gov records (cached, not compared with the paper's stated outcomes or analysed population), or the corrected Figure 1 in the erratum. No inferential statistics such as p-values or confidence intervals appear in these tables, so no nhst or regression check was run.

The verdict is FINDING_CONFIRMED with three arithmetic findings: two table cells already corrected by the 2021 erratum, and one rounded percentage in the text. The verdict does not assess the drug's safety profile, the paper's efficacy results, or its conclusions outside these values. The headline impact is recorded as does not affect: each table cell concerns one participant, and the third finding concerns a baseline characteristic. The severity tier is tier2_table_arithmetic for the two table cells and tier3_minor_rounding for the text percentage.

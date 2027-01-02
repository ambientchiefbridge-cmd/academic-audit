# Audit Report: The Health Belief Model Applied to COVID-19 Vaccine Hesitancy: A Systematic Review

- Work ID: `psyc-pmc9227551`
- Track: `psych-behavior`
- DOI: `10.3390/vaccines10060973`
- PMCID: `PMC9227551`
- Journal: Vaccines

## Target Work & Canonical Source Anchors

- `pmc_pmc9227551` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=9227551&retmode=xml` (SHA-256: `486b5ab2b503b97c935c24eac9e9a1091bd530adbdb7e726b3042253369a5851`).

The target is a systematic review of 16 cross-sectional studies (30,242 respondents) that examined Health Belief Model constructs in relation to COVID-19 vaccine hesitancy. The printed material that this audit could test consists of Table 1 (search terms, no numbers to test), Table 2 (study characteristics: publication year, country, a hesitancy percentage, the sample type and the sample size N for each study) and Table 3 (direction markers for HBM constructs). The PRISMA flow figure is an image that was not retrieved; its printed counts (668, 542, 126, 89, 37, 21, 16) were checked only against the text. The underlying primary studies were not retrieved.

## Audited Claims & Verbatim Quotes

The abstract and Section 3.2 state the sample and prevalence claims checked here. Verbatim quotes from the cached JATS full text:

- Abstract: "Sixteen studies with 30,242 participants met inclusion criteria. The prevalence of COVID-19 vaccine hesitancy was 33.23% (95% CI 24.71-41.39%)."
- Section 3.2: "Overall vaccination hesitancy rate for COVID-19 was 33.23% (95% CI 24.71-41.39%, SD = 17.35) ranging from 8.44% to 60.6% (see Table 2)."
- Section 3.2: "Vaccine hesitancy was highest among diabetes patients (56.4%), followed by general adult populations (36.9%), and students (27.53%). Vaccine hesitancy was lowest among healthcare workers (15%)."
- Section 3.2: "The vaccination hesitancy rate was higher in Europe (42.68%) and Asia (33.49%) than in North America (25.97%)."
- Section 2.3 (Methods): "The average vaccination hesitancy rate was reported by country, continent, sample, and year of data collection."

The checks on these claims are listed below. Sealed checks are the six `table_ratio_and_subgroup` checks in `proof.json`. Two of them fail and are recorded as findings.

## Deterministic Forensic Verification

Counts, taken from the sealed checks after the final seal: six `table_ratio_and_subgroup` checks were run and sealed. Four reproduce the printed value (overall, Europe, Asia, North America). Two do not (adult population, students). Both failing checks are sealed as FINDING_CONFIRMED.

Method for the six checks. Each printed average was compared with the mean of the study rates in Table 2 that it describes. The kernel's `subgroup_weighted_mean_conservation` mode was run with one subgroup entry per study and n = 1, so that it computes the unweighted mean the Methods sentence describes. The same averages were also recomputed with each study weighted by its printed N. The unweighted reading reproduces the overall, Europe, Asia and North America values. The N-weighted reading reproduces none of them (overall 30.684, Europe 43.215, Asia 30.651, North America 24.250), so the paper's averages are unweighted.

- Adult population (printed 36.9): unweighted mean of eight study rates 40.456, gap 3.556 (FAILS). N-weighted over 11,597 participants: 39.815, gap 2.915 (also fails).
- Students (printed 27.53): unweighted mean of four study rates 25.500, gap 2.03 (FAILS). N-weighted over 12,162 participants: 29.382, gap 1.852 (also fails).
- Overall (printed 33.23): unweighted mean of 16 study rates 33.2306 (passes, gap 0.0006).
- Europe (printed 42.68): unweighted mean of 2 study rates 42.675 (passes, gap 0.005).
- Asia (printed 33.49): unweighted mean of 11 study rates 33.4945 (passes, gap 0.0045).
- North America (printed 25.97): unweighted mean of 3 study rates 25.9667 (passes, gap 0.0033).

Sibling splits. The same check was run on every sibling split printed in Section 3.2: the three continent averages (all pass) and the sample-type averages (adult population and students fail; healthcare workers 15, patients 56.4 and parents/women single-study values reproduce trivially). The country ranking in Section 3.2 names one study value per country (France 60.6, China 56.4, South Korea 53.3, Bangladesh 46.2, USA 43.5). Those values match single studies in Table 2, so they are not averages and were not treated as a conservation test.

Other printed values recomputed by hand, all reproduced: the sum of the 16 Ns is 30,242; the mean N is 1,890.125, printed 1,890.13; the range of N is 483 to 9,153; the range of study rates is 8.44 to 60.6; the sample SD of the 16 study rates is 17.353, printed 17.35; the Europe, Asia and North America study counts (2, 11, 3) and the eight-and-eight split by publication year (2021 and 2022) match Table 2; the healthcare-worker figure 15 matches its single study; the flow counts 668 - 542 = 126, 126 - 89 = 37 and 37 - 21 = 16 are consistent.

Percentages printed with their N (no counts printed). Each Table 2 percentage was tested at its printed N: a whole count k with 100k/N within half a printed unit of the percentage. Fifteen of the sixteen rows fit at their printed N (for example 694/1146 = 60.56 rounds to 60.6; 161/1623 = 9.92 rounds to 9.9). One row does not fit: Wang et al. 2022, 56.4% with N = 483. The nearest counts are 272/483 = 56.31 and 273/483 = 56.52; neither rounds to 56.4. The row is not sealed because the review does not print the count or say that every one of the 483 participants answered the hesitancy item in the source study, so the base of the percentage is not stated. See the Unsealed list below.

Checks that do not count as substantive: the grim-type test above on n of 10 or more at one decimal is not counted toward a clean verdict. Because the paper has findings, the verdict does not rely on it.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Neither average reproduces from the studies that Table 2 places in the group. For adults the unweighted mean is 40.456 and the N-weighted mean is 39.815, against the printed 36.9. For students they are 25.500 and 29.382, against the printed 27.53.

Each printed value does reproduce if one study is moved. Adding Du et al. 2021 (8.44%, reproductive women) to the eight adult studies gives 332.09 / 9 = 36.899, which prints as 36.9. Leaving Hosek et al. 2022 (19.4%) out of the students gives 82.6 / 3 = 27.533, which prints as 27.53. This is the likely source of both values: the averages were computed on groups that differ from the printed ones by one study. The paper does not state either change. Section 3.1 says that eight studies were general adult populations and lists pregnant women among the other samples, and Table 2 labels Hosek et al. as students. The findings are therefore a conflict between the printed averages and the printed groups.

Sensitivity for the headline. The overall prevalence 33.23% is unaffected by either finding, because it reproduces under the unweighted scheme. Under the sample-size weighting it would be 30.68, which is a methods choice the paper does not make; it is noted here and is not a finding.

Derived sensitivity for a duplicate sample. Hossain et al. 2021a and 2021b are both Bangladesh, adult general population, N = 1,497, with rates 46.2 and 41.1. If they describe the same respondents, the 30,242 total would be 28,745. The paper does not say whether they overlap, so this is reported and not sealed.

## Falsification Checks & Alternative Explanations

Alternative 1: the averages are sample-size weighted. Tested and rejected for the four reproducing values (they fail under weighting) and for the two failing values (they still fail under weighting; gaps 2.915 and 1.852).

Alternative 2: a different set of studies defines the adult or student groups. Tested by moving studies in and out of each group. One added study (Du et al.) reproduces 36.9 and one removed study (Hosek et al.) reproduces 27.53, as described above. Neither regrouping is stated in the text, the table or a footnote, and the first conflicts with the printed count of eight adult studies, so the mismatch with the printed groups remains.

Alternative 3: rounding. The largest rounding gap for 36.9 (one decimal) is 0.1; the observed gap is 3.556. For 27.53 (two decimals) the tolerance is 0.01; the observed gap is 2.03. Rounding does not explain either difference.

Alternative 4: the printed value refers to a different measure (for example, the data-collection year or a subgroup that is not printed). The text names the adult and student categories exactly as Table 2 uses them ("adult general population", "students"), so the categories match. No other measure was found in the paper.

Unsealed list. Each item below is a difference or claim that was checked and not sealed, with the reason.

1. Overall 95% CI, printed 24.71 to 41.39. The method is not stated. A t-interval from the 16 study rates gives 23.99 to 42.48; a normal interval gives 24.73 to 41.73. Neither reproduces the printed limits, and the method cannot be recovered from the paper, so the CI is not deterministic and is not sealed.
2. Sample-size SD, printed 2039.1. The sample SD of the 16 Ns is 2039.04, 0.06 from the printed value at one decimal. No kernel tests a descriptive SD of study sizes, so it is listed rather than sealed.
3. Wang et al. 2022, 56.4% with N = 483. Described above. Not sealed: the review prints neither the count nor the number who answered, and the source study was not retrieved, so the base cannot be confirmed.
4. Study counts in the text. Section 3.3 says perceived benefits was inversely associated "in twelve studies" but cites eleven studies, and Table 3 shows eleven benefit markers. Section 3.3 says perceived susceptibility was negative in "eight studies" and lists those eight, but Table 3 also shows a negative susceptibility marker for Rehati et al. 2022 [21], which is not in the text list, giving nine. Table 3 is a flattened table, and the markers were read from the cached XML, so these are recorded as text-table count differences, not sealed. No kernel tests study counts.
5. Label. Section 3.2 says "diabetes patients" for the 56.4% value; Table 2 prints "patients" for that study. The diabetes label is not in the table.
6. Year split. Section 3.2 states 38.78% for 2020 and 33.59% for 2021 data collection. Table 2 prints publication year, not data-collection year, so the split cannot be tested. Grouping Table 2 by publication year gives 33.08 (2021, eight studies) and 33.37 (2022, eight studies), which are not the printed values, but publication year is a different variable. Both printed year averages are above the overall 33.23, so the two years cannot cover all 16 studies equally weighted; the paper does not say which studies were left out.
7. Country values in Section 3.2 (Bangladesh 46.2, USA 43.5, China 56.4) are single-study figures. Their study-level averages (Bangladesh 43.65 over two studies, USA 25.97 over three, China 35.19 over four) differ. The text says the rate was "reported in" these countries, which is read as study-level wording; not a finding.
8. Possible duplicate sample, Hossain et al. 2021a and 2021b (see Counterfactual section).

## Limitations & Scope of Verdict

The verdict covers only the arithmetic of printed values in this cached JATS full text and the PRISMA counts read from the text. The primary studies were not retrieved, so the study-level rates and Ns were tested only as printed in Table 2. The PRISMA figure image and the supplementary material, if any, were not retrieved. The CI method and the data-collection years are not printed and are not tested. The sealed findings concern two subgroup averages in Section 3.2 that do not reproduce from the printed study groups under the paper's own unweighted method, although each reproduces if one study is moved; they do not change the headline overall prevalence, which reproduces. The Table 3 counts depend on reading a flattened table and are recorded as unsealed.

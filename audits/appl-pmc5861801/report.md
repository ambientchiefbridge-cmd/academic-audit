# Audit Report: Feasibility of a cluster-randomized influenza vaccination trial in U.S. nursing homes: Lessons learned.

- Work ID: `appl-pmc5861801`
- Track: `applied-econ`
- DOI: `10.1080/21645515.2017.1398872`
- PMCID: `PMC5861801`
- Journal: Human vaccines & immunotherapeutics

## Target Work & Canonical Source Anchors

The target is a 2018 feasibility report for a cluster-randomized comparison of high-dose and standard-dose influenza vaccine in U.S. Medicare-certified nursing homes, linked to ClinicalTrials.gov record NCT01720277. The text reports 39 facilities (20 high-dose, 19 standard-dose) and 2,957 long-stay residents aged 65 or older (1,461 high-dose, 1,496 standard-dose). The audit uses the cached JATS full text and the ClinicalTrials.gov record, both pinned in `source_snapshot.json`:

- `pmc_pmc5861801` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=5861801&retmode=xml` (SHA-256: `9286e4d1fac51e6527f7d1f193f92503ec386ddada02bceff7c24ac75874cede`)
- `ctgov_nct01720277` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT01720277` (SHA-256: `cc79db3f0a0336d7ed851dbaa29a1322b88639b136b5e6b194e794e384a2b2dd`)

The scope is Table 2 (baseline resident characteristics), Table 4 (robust Poisson results) and the adjusted risk ratios in the abstract. Table 1 and Table 3 were read and are listed as unsealed where they could not be tested.

## Audited Claims & Verbatim Quotes

Quotes below were extracted with `routine.py desk quote` and verified against the cached source.

- Table 2: "Female 1094 (74.9) 1113 (74.4)"; "Married 266 (18.3) 262 (17.5)"; "Pneumonia 13 (0.9) 25 (1.8)"; "ESRD 112 (7.7) 86 (5.8)"; the N row "Long-stay residents over 65 years (N) 1,461 1,496".
- Table 4: "Ever Hospitalized 197 (13.5%) 301 (20.1%)"; "Death in NH 249 (17.1%) 274 (18.3%)"; "ADL: 4 point decline in score 196 (13.4%) 206 (13.8%)".
- Abstract: "adjusted relative risk 0.680; 95% CI: 0.537, 0.862; p = 0.001"; "adjusted relative risk 0.834; 95% CI: 0.678, 1.027; p = 0.087"; "adjusted relative risk 0.994; 95% CI: 0.774,1.278; p = 0.965".

The Table 4 interval cells use a hyphen between limits (for example "0.669 (0.512-0.873)"), so those cells cannot be bound under the bundle rules and are listed as unsealed in the next section.

## Deterministic Forensic Verification

Counts and denominators are printed values. Percentages were recomputed from the printed counts and the printed group sizes (high-dose 1,461; standard-dose 1,496, from the Table 2 N row and the abstract). Ratio midpoints and p-values were computed from printed limits.

Rows run: 18 count rows (15 in Table 2, 3 in Table 4), each with a high-dose and a standard-dose cell, the hospitalization percentages repeated in the Results text, and 3 adjusted ratio intervals from the abstract. Sealed: 10 checks. Five are FINDING_CONFIRMED contingency checks; five pass (two contingency checks covering 14 rows and three ratio checks). The remaining 3 Table 4 unadjusted ratio intervals were not sealed (see unsealed list).

Findings, all tier 2 table arithmetic, none affecting the headline:

- Table 2, Married, high-dose: 266 of 1,461 = 18.207%, printed 18.3 (gap 0.093 points).
- Table 2, Pneumonia, standard-dose: 25 of 1,496 = 1.671%, printed 1.8 (gap 0.129 points).
- Table 2, ESRD, standard-dose: 86 of 1,496 = 5.749%, printed 5.8 (gap 0.051 points, just above the 0.05 half-unit).
- Table 4 and abstract, death in nursing home, high-dose: 249 of 1,461 = 17.043%, printed 17.1 (gap 0.057 points). The abstract repeats 249 (17.1%).
- Results text, ever hospitalized, standard-dose: the text cites Table 4 and prints 20.2%; the Table 4 count, 301 of 1,496, is 20.120%, printed as 20.1 in Table 4 and the abstract (gap 0.080 points).

Near the threshold: the ESRD gap is 0.0013 points beyond the half-unit, so it is sealed as a finding but is at the rounding boundary.

Passing: all 12 Table 2 rows with no discrepancy (24 cells), the Table 4 hospitalization and functional-decline rows (4 cells), and the three adjusted ratio intervals. The adjusted midpoints are 0.680, 0.834 and 0.994, each equal to the geometric mean of its printed limits within rounding, and the printed p-values are consistent with those intervals.

Not sealed, with the reason for each:

- Table 4 unadjusted ratios: hospitalization 0.669 (0.512-0.873), death 0.945 (0.756-1.171), functional decline 0.945 (0.731-1.221). These are hyphen ranges, cannot be bound. Derived midpoints are 0.6686, 0.9409 and 0.9448. The death midpoint (0.9409, range 0.9404 to 0.9414 at printed precision) and its p computed from the interval (0.612, against printed 0.586) differ from the printed ratio. The kernel's asymmetry tolerance is 3% of the ratio, so it does not flag a 0.4% midpoint gap; no kernel verdict is claimed for these rows.
- Table 3 (all six rows): the facility n behind each row is not printed, and the Methods state that missing facility reports were excluded from the averages. The Welch test named in the Methods gives p between 0.499 and 0.533 for the residents row at n = 20 and 19 (printed 0.54), and between 0.582 and 0.619 for the long-term-care row (printed 0.62). These depend on the n actually used, so they are inconclusive. The staff row, using the n implied by the footnotes (17 and 16), gives p of about 0.195 (printed 0.20), also not sealed.
- Results text, functional decline "p = 0.74": no table prints 0.74, and the test is not named. The printed counts give a two-proportion p near 0.78 (derived). Not sealed.
- Results text, "p = 0.964" against Table 4 and the abstract, "p = 0.965": a 0.001 gap, equal to the sum of two half-units, so it passes. Not sealed.
- Table 2, race and ethnicity rows, standard-dose: 174 + 1,184 + 87 + 42 = 1,487, against N = 1,496. The paper prints no missing category, and the rows mix race with Hispanic ethnicity, so they are not a partition and cannot be a conservation check. Not sealed. The high-dose column sums to 1,461.
- Results text, mean census of 116: (20 x 107.9 + 19 x 124.2) / 39 = 115.8, which rounds to 116. Consistent.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For each finding, the printed percentage implies a different count. Married, high-dose: 267 or 268 of 1,461 gives 18.3%. Pneumonia, standard-dose: 27 of 1,496 gives 1.8% (26 gives 1.7%). ESRD, standard-dose: 87 of 1,496 gives 5.8%. Death, high-dose: 250 of 1,461 gives 17.1%. Hospitalization in the Results text, standard-dose: 302 of 1,496 gives 20.2%. None of these counts is printed. A one-digit change to the printed percentage would close each of the five gaps; for Pneumonia, changing the count 25 to 27 would also close it.

The kernel was rerun with alternative denominators, as the bundle rules require. Married reproduces at high-dose denominators 1,450 to 1,457. Pneumonia reproduces at standard-dose denominators of about 1,400 to 1,429. ESRD reproduces at standard-dose denominators 1,480 to 1,495, where 1,495 gives 5.8% exactly. Death reproduces at high-dose denominators 1,452 to 1,460. The paper prints 1,461 and 1,496 for these columns, and the same denominators reproduce the other rows of Tables 2 and 4, so none of these alternatives is used to clear a finding.

## Falsification Checks & Alternative Explanations

Alternative denominators. The reruns above change the outcome only at denominators the paper does not state. The Table 2 N row and the abstract both give 1,461 and 1,496.

Rounding. Each finding exceeds the half-unit, by 0.001 to 0.079 points. The ESRD gap is the closest to the boundary. Printed values were not adjusted to make any row pass.

Missing data. The only missing-data footnote in Table 2 concerns the cancer diagnosis row ("31.6% missing in both groups"). No footnote states missing data for marital status, pneumonia or ESRD, so their denominators are taken as the printed N. For Table 4, the Methods state that person-time was censored at death, last MDS assessment, or March 31, 2013; this affects the Poisson model, not the percentage counts, and no printed death count is described as a person-time figure.

Ratio checks. The adjusted intervals are symmetric on the log scale within rounding and their p-values match, so no adjusted-ratio discrepancy is claimed. The unadjusted death ratio is not sealed because of the hyphen range, as noted above.

Item-level missing values. Each of the four count-based misses in Tables 2 and 4 would close if some residents had no recorded value for that item and the percentage used the smaller base (the denominators listed above). The paper prints no such base and no note about one for these rows, and it describes the assessment data as having a low rate of missing elements, so this remains possible but unstated. The findings record that the printed counts, group sizes and percentages do not agree; they do not establish which printed value is off. Missing values cannot explain the 20.2% in the Results text, because Table 4 and the abstract print 20.1% for the same count.

## Limitations & Scope of Verdict

The verdict covers Table 2, Table 4 and the abstract's adjusted ratios in the cached full text. Figure 1 and the survival curves in Figures 2 and 3 were not extracted and no figure value is used. No supplement was listed. Table 3 could not be tested because facility n values are not printed per row. The findings are arithmetic mismatches between printed counts and printed percentages, and they do not concern the paper's conclusions about feasibility. The audit does not evaluate the study's design, its adjustment set, or its trial results beyond the printed numbers.

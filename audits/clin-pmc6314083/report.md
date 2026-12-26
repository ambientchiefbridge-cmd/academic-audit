# Audit Report: International variation in radiation dose for computed tomography examinations: prospective cohort study.

- Work ID: `clin-pmc6314083`
- Track: `clinical-trials`
- DOI: `10.1136/bmj.k4931`
- PMCID: `PMC6314083`
- Journal: BMJ (Clinical research ed.)

## Target Work & Canonical Source Anchors

- `pmc_pmc6314083` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6314083&retmode=xml` (cached JATS full text, sealed as the canonical source)

The paper is a prospective cohort study of computed tomography (CT) radiation doses from a registry of 2,005,459 examinations performed at 151 institutions with 290 machines in seven countries. It reports effective doses by anatomical area, institutional and machine characteristics, country, and adjusted effect sizes from multivariable regression (Table 3), together with mean doses and high-dose percentages (Table 2) and descriptive counts (Table 1). The registry record NCT03000751 is listed in the metadata; it was not retrieved (not downloaded). The supplementary tables S1 and S2 are listed for the article and were not retrieved (not downloaded).

## Audited Claims & Verbatim Quotes

The audited claim is the Table 3 volume block, which prints the effect of Facility daily volume in the chest column as "1.36 (0.92 to 1.06)". The Table 3 footnote reads "asterisks=P<0.05". The verbatim anchors used were "1.36 (0.92 to 1.06)" (Table 3, Volume, Facility row) and "asterisks=P<0.05" (Table 3 footnote), and the Table 1 header "CT examinations (n=2 005 459)" for the denominator of the descriptive counts. The Table 3 Facility row as a whole reads "Facility | 1.08 (1.03 to 1.13)* | 1.36 (0.92 to 1.06) | 0.98 (0.91 to 1.05) | 1.01 (0.97 to 1.06) | 1.05 (0.99 to 1.12)" as printed.

## Deterministic Forensic Verification

Rows run and sealed: one substantive check was run and sealed. It tests the printed ratio, lower bound and upper bound of the Facility row in the chest column against each other on the log scale. The kernel returns RATIO_CI_OR_SUBGROUP_ARITHMETIC_IMPOSSIBILITY, with two anomalies: the point lies outside its own interval (1.36 against an upper bound of 1.06, a gap of 0.30 derived, well beyond the 0.005 rounding allowance), and the log-scale asymmetry is impossible for a symmetric interval (implied log midpoint 0.988 derived, asymmetry z-score 8.86 derived). The check is sealed as chk-t3-facility-chest-ci.

Scan not sealed: all ratio cells of Tables 3 and 4 written as "x (lo to hi)" were run through the same kernel mode. Exactly one cell, this Facility chest cell, was flagged. The other cells passed the interval-midpoint test within rounding. They were not sealed as separate checks.

Table 1 count reconciliation: by hand, the anatomical-area counts (724,627; 515,007; 83,124; 682,701) sum to 2,005,459 (derived). The age groups, sex, time of scanning, country, machine daily volume (sums to 290 machines, derived), and facility daily volume (sums to 151 institutions, derived) each reconcile to the printed totals. The size block sums to 1,849,703, which is 92.2% of the total (derived). The footnote states that size could not be calculated for 8% of scans, and the remainder is 155,756, or 7.8% (derived), consistent with that footnote. These sums are derived arithmetic and were not sealed because the printed counts carry space thousand-separators that the binding validator cannot match.

Other observations, not sealed: several Table 3 cells carry an asterisk, which the footnote defines as P<0.05, while their interval includes 1.0. Examples are Netherlands abdomen 0.99 (0.71 to 1.39)*, Philips head 1.02 (0.86 to 1.21)*, and Philips pulmonary embolism 0.89 (0.71 to 1.13)*. In the country and manufacturer blocks the asterisk is printed on every row of a column or on none (for example all six country rows for the abdomen), which fits a joint test of the whole factor rather than a test of each cell. They are therefore not treated as errors. The Table 5 tenth-scan row for one cell is typeset as "31.0 (15.4" without its closing parenthesis; this is a typesetting issue, not a numerical one.

Verdict: FINDING_CONFIRMED on one sealed check. The Facility chest cell is arithmetically impossible as printed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The printed value for the cell is 1.36. The interval midpoint on the log scale is exp((ln 0.92 + ln 1.06)/2) = 0.988 (derived). Any value consistent with a symmetric log-scale interval of 0.92 to 1.06 must lie between about 0.92 and 1.06, so the printed point of 1.36 would need to be replaced by a value near 0.99 for the cell to be internally consistent. That is the counterfactual change the kernel implies, and it is derived rather than printed. A transposed or mistyped point is one benign explanation; an interval from a different model or a different row is another. The table gives no way to choose between them.

The effect of this cell on the paper's conclusions is limited. The Results text describes facility and institutional volume as having small, modest effects across machines and countries. A text search of the cached Results and Discussion for "facility" and "1.36" finds no discussion of this cell. The other Facility cells (1.08, 0.98, 1.01, 1.05) and the Machine row are internally consistent with their intervals (derived). If the 1.36 is a transcription error, the cell is an isolated table error and does not change the reported dose ranges, which are taken from Table 2 and the text.

Sensitivity to rounding: the printed values are to two decimals, so the rounding allowance on each bound is 0.005. Even with the full allowance, the point and the upper bound differ by about 0.29 (derived). The finding therefore does not depend on rounding.

## Falsification Checks & Alternative Explanations

Alternative one: the interval belongs to a different quantity, for example a per-standard-deviation effect, while the point is a relative dose. The table uses one heading for the whole volume block and one footnote for all cells, so this cannot be excluded from the table alone. The check was therefore run on the cell as printed, not on an inferred quantity.

Alternative two: an asymmetric interval method, such as a profile or bootstrap interval, would allow an off-centre interval. No such method is named in the footnotes or the Methods text, and the kernel flags the cell with the asymmetric method flag set to not disclosed. With an asymmetric method disclosed, the interval could in principle be off-centre; that setting was not tested because no method is named.

Alternative three: the unadjusted or adjusted model differs between the cells. Table 3 is described as a multivariable regression result, and the same model applies across the row. No separate model is printed for the facility column.

The Table 1 sums and the Table 5 text values were checked as falsification controls. They reconcile or match, which argues against systematic transcription errors in the tables generally, though it does not clear this one cell.

## Limitations & Scope of Verdict

The verdict covers the printed tables and text in the cached full text only. The registry record (NCT03000751) and the supplementary tables S1 and S2 were not retrieved (not downloaded), so the unadjusted values, the 10.3 mSv benchmark, the 95th-percentile figures and the adjusted range from the supplement were not checked. The figures were not read. Only one cell is sealed as a finding. The asterisk pattern and the Table 1 count sums are listed as derived or unsealed, and are not counted as verified. The finding is an internal arithmetic statement about a printed table cell; it does not assess the study's design, its registry, or its conclusions.

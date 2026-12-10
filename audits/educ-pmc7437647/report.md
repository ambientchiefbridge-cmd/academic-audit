# Audit Report: "Looking at Myself in the Future": how mentoring shapes scientific identity for STEM students from underrepresented groups

- Work ID: `educ-pmc7437647`
- Track: `education-policy`
- DOI: `10.1186/s40594-020-00242-3`
- PMCID: `PMC7437647`
- Journal: International journal of STEM education

## Target Work & Canonical Source Anchors

- `pmc_pmc7437647` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7437647&retmode=xml` (SHA-256: `a52a9baa46d6dc67142ddbdc9187d14805fc34c8c44de9e36c33a161d5e999a9`)

Atkins et al. (2020) conducted a qualitative interview study examining how mentoring relationships shape scientific identity among senior undergraduate STEM students in the Chancellor's Science Scholars (CSS) program at the University of North Carolina at Chapel Hill. The article was received on 2020-01-21, accepted on 2020-07-26, and published on 2020-08-18 in the *International Journal of STEM Education* (187-day editorial turnaround). The analytic sample consists of end-of-year interviews with `n = 24` senior-year CSS students, thematically coded in Dedoose (2019) using the codebook summarized in Table 1 and demographic/mentorship counts reported in Table 2. The paper contains two tables, zero figures, zero null-hypothesis significance tests, zero regression or confidence-interval tables, zero clinical trial registrations, and zero linked code repositories or deposited raw microdata files.

## Audited Claims & Verbatim Quotes

Three canonical passages in `pmc_pmc7437647` establish the sample boundary, the demographic and mentorship-type breakdowns in Table 2, and the funding and competing-interest disclosures:

1. Sample definition (`.//sec[@id='Sec6']`): "and scientific identities during the time that they prepared to transition out of college, only interviews conducted with CSS students in their senior years were included in our analytic sample ( n = 24). Ethics approval for this study was obtained"
2. Results summary and intersectional URM female count (`.//sec[@id='Sec11']`): "Results Of the students in our analytic sample, 18 (75%) were female and 13 (54%) were URM (Table 2 ). Nine respondents (38%) were URM female"
3. Table 2 demographic counts and footnotes (`.//table-wrap[@id='Tab2']`): "18 (75.0) Male 6 (25.0) Underrepresented minority (URM) Yes 13 (54.2) No 11 (45.8) Race a White/Caucasian 13 (54.0) Black/African American 6 (25.0) Asian 2 (8.3) Native American 2 (8.3) Ethnicity Hispanic/Latinx" and "Native American 2 (8.3) Ethnicity Hispanic/Latinx 5 (20.8) Middle Eastern 1 (4.2) Major b Biological sciences 16 (66.7) Physical sciences 5 (20.8) Psychological sciences 3 (12.5) Mathematics and statistics" and "Research 19 (79.2) Teaching 7 (29.2) CSS program 5 (20.8) Peer 3 (12.5) Not discussed 1 (4.2) a One student did not report their race b Five students had double majors in STEM fields"
4. Competing-interests and funding notes (`.//notes`): "parties should contact the lead author for access to the data and materials. Competing interests The authors declare that they have no competing interests." and "possible through the support of the Chancellor’s Science Scholars program evaluation by the Howard Hughes Medical Institute to A. T. Panter and Viji Sathy. The opinions expressed in this article are those of the authors and do not"

## Deterministic Forensic Verification

Three deterministic forensic checks were executed against `pmc_pmc7437647` via the verification kernel, and all three returned `REPRODUCED_CLEAN`:

1. `chk_table2_sex_urm_crosstab` (`contingency` -> `REPRODUCED_CLEAN`): Combining Table 2 Sex totals (`18` female, `6` male), Table 2 URM totals (`13` URM, `11` non-URM), and the Results count of `9` URM female students uniquely identifies the 2x2 contingency table `[[9, 9], [4, 2]]`. All row sums (`[18, 6]`), column sums (`[13, 11]`), total sample size (`24`), and percentages (`75.0%`, `25.0%`, `54.2%`, `45.8%`, and `38%` from `9/24 = 37.5%`) match exact arithmetic.
2. `chk_table2_subgroups_percentages` (`contingency` -> `REPRODUCED_CLEAN`): Under footnote `a` (1 student did not report race), the Race partition sums cleanly (`13 + 6 + 2 + 2 + 1 = 24`). Under footnote `b` (5 double majors), the Major counts sum to `29 - 5 = 24`. Across the distinct count-to-percentage entries in Race (`6/24 = 25.0%`, `2/24 = 8.3%`), Ethnicity (`5/24 = 20.8%`, `1/24 = 4.2%`), Major (`16/24 = 66.7%`, `5/24 = 20.8%`, `3/24 = 12.5%`, `2/24 = 8.3%`), and Type of mentorship discussed (`19/24 = 79.2%`, `7/24 = 29.2%`, `5/24 = 20.8%`, `3/24 = 12.5%`, `1/24 = 4.2%`), every reported value matches exact `N = 24` division within 0.1 percentage points.
3. `chk_funding_coi_disclosure` (`funding_coi`, mode `intra_xml_industry_funder_omission` -> `REPRODUCED_CLEAN`): The JATS `<funding-group>` element records only the Howard Hughes Medical Institute (FundRef ID `10.13039/100000011`), matching the explicit Funding note and revealing no undisclosed corporate or industry funder contradicting the no-competing-interests statement.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For `n = 24`, each single participant represents `1 / 24 = 4.1667` percentage points, so any integer count `k` produces a percentage rounded to one decimal place at multiples of approximately `4.17%`. In `chk_table2_sex_urm_crosstab`, the 2x2 cell values (`9` URM female, `9` non-URM female, `4` URM male, `2` non-URM male) are algebraically locked once the marginal counts (`18`, `6`, `13`, `11`) and the joint URM-female count (`9`) are fixed; changing any single cell by 1 participant would shift both margins and percentages by at least `4.17` percentage points (`4%`). In Table 2, the single percentage that deviates slightly from one-decimal rounding is `White/Caucasian: 13 (54.0)`, whereas `13 / 24 = 54.1667%` rounds to `54.2%` (the value printed two rows above for `URM Yes: 13 (54.2)`). That `0.17` percentage-point difference corresponds to rounding `0.5417` to two proportion decimals (`0.54`) and formatting it as `54.0`, matching the rounded integer `13 (54%)` in the Results opening sentence.

## Falsification Checks & Alternative Explanations

All apparent anomalies in the manuscript were tested against benign structural and editorial explanations before assigning the verdict:

1. **Unreported race and double-major sums**: Without footnotes, Race sums to `23` (`13 + 6 + 2 + 2`) and Major sums to `29` (`16 + 5 + 3 + 3 + 2`). Table 2 footnotes `a` ("One student did not report their race") and `b` ("Five students had double majors in STEM fields") directly account for both totals (`23 + 1 = 24` and `29 - 5 = 24`).
2. **Non-exclusive mentorship categories**: Mentorship types in Table 2 sum to `35` (`19 + 7 + 5 + 3 + 1`). Because students regularly reported multiple mentors across research, teaching, CSS program staff, and peers, and `1` student reported no active mentor ("Not discussed"), non-exclusivity is expected and all individual percentages use `n = 24`.
3. **Minor narrative count differences**: Two off-by-one narrative discrepancies appear outside Table 2 margins. First, Results (`.//sec[@id='Sec11']`) states "with 20 of 24 students reporting having at least one research mentor," whereas Table 2 lists `19 (79.2)` under "Type of mentorship discussed: Research"; this can reflect one student who reported having a research mentor without discussing that relationship in the coded interview segment, or a 1-count coding slip. Second, Discussion Limitations (`.//sec[@id='Sec15']`) states "because we only had interviews from 12 senior URM students," whereas Table 2 and Results state `13` URM students in the `n = 24` senior analytic sample. Neither minor text slip affects any statistical test, contingency margin, or qualitative conclusion.

## Limitations & Scope of Verdict

This audit verified canonical JATS XML metadata, Table 2 demographic and mentorship-type contingency conservation, inline sample counts in the Results and Discussion sections, and funding/competing-interest disclosures in `pmc_pmc7437647`. Because the study is a qualitative thematic analysis with zero hypothesis tests, zero continuous summary means or standard deviations, zero regression estimates, and zero figures, numerical verification was limited to discrete count partitions and percentage calculations. Original interview transcripts, Dedoose coding files, and OpenAlex citation-retraction metadata were not bundled in `source_snapshot.json` (data availability directs requests to the lead author, and precheck recorded zero retracted references or linked GitHub repositories). Within those bounds, all primary sample partitions and funding disclosures reproduce cleanly, with only the minor `54.0%` vs. `54.2%` rounding difference and two off-by-one narrative count differences noted above.

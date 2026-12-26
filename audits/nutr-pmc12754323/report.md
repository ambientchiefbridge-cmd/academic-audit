# Audit Report: Colorectal cancer metastasis to the brain: A scoping review of incidence, treatment, and outcomes.

- Work ID: `nutr-pmc12754323`
- Track: `nutrition-epi`
- DOI: `10.4291/wjgp.v16.i4.110961`
- PMCID: `PMC12754323`
- Journal: World journal of gastrointestinal pathophysiology

## Target Work & Canonical Source Anchors

- `pmc_pmc12754323` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12754323&retmode=xml` (SHA-256: `b3d1e5309634fe790b6f9ee2af62d266abc4f74805d08b1d1588d69bae70d138`)
- `ctgov_nct04474925` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT04474925` (SHA-256: `6edc4e089b91a5e1ef5d1377df6ac2e6c744daa4e12c8270ab887a598134d344`)
- `ctgov_nct05124236` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT05124236` (SHA-256: `91d12935886e8b1d968b3f8e35da507f511616b8243f8a388a9395f2c78fe742`)
- `ctgov_nct05438212` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT05438212` (SHA-256: `6eb03e3f19a35183705be84093986fc26ed30059455e37a023eb154541637672`)

The target is a scoping review of brain metastases from colorectal cancer. The Methods describe a search of PubMed, Cochrane, Scopus and EMBASE covering January 1, 2010 to April 1, 2025. The Results state that 1648 articles were screened to 147 included studies. The three trial registry records listed in the metadata were cached, but the review does not report trial-level outcomes from them, so no registry comparison was run. The review contains three tables: Table 1 and Table 2 are directional summaries with citation numbers, and Table 3 lists hazard ratios and odds ratios from other studies with their 95% confidence intervals and p values.

## Audited Claims & Verbatim Quotes

Claim 1, Results (topic breakdown of the 147 included studies): "Of the studies included in the review, 99 (67.3%) were related to incidence and risk factors, 20 (13.6%) were related to radiotherapy, 18 were related to surgery (12.2%), and 10 (6.6%) were related to chemotherapy." The denominator 147 is printed in the Results sentence "eventually screened to 147".

Claim 2, Table 3 (nine rows): hazard ratios and odds ratios with printed 95% confidence limits and p values, comparing surgery with radiotherapy, no resection, whole-brain radiotherapy and other modalities.

Claim 3, Tables 1 and 2: directional labels (Higher, Lower, Worse, Inconclusive) with citation numbers. These contain no counts, percentages or statistics that could be recomputed.

## Deterministic Forensic Verification

Rows run: four percentage rows from the Results topic breakdown, and nine rows of Table 3 checked by hand. Rows sealed: four percentage rows in two contingency checks. No Table 3 row was sealed.

- chk-1 (REPRODUCED_CLEAN, contingency): 99, 20 and 18 of 147 reproduce their printed percentages 67.3, 13.6 and 12.2 at one decimal. Derived values: 99/147 = 67.35%, 20/147 = 13.61%, 18/147 = 12.24%. Passed.
- chk-2 (CONTINGENCY_MARGIN_IMPOSSIBILITY, sealed as a FINDING, severity tier 2, does not affect the headline): 10 of 147 is printed as 6.6%. The derived value is 10/147 = 6.80%, which rounds to 6.8. The kernel reports a percentage mismatch for this row only.

The automated count and percentage screen returned no leads for this paper.

Table 3 was checked by hand. Every printed confidence limit pair uses a real hyphen in the source (for example, "0.39-0.86"), so the ranges cannot be bound and no Table 3 row is sealed. For each row, the geometric midpoint of the printed limits (derived) was compared with the printed ratio: Chang 0.531 (printed 0.53); Gui univariate 0.579 (0.58); Gui multivariate 0.806 (0.81); Suzuki 0.264 (0.26); Kye 7.974 (7.973); Bonadio surgery alone 0.553 (0.56); Bonadio surgery plus radiotherapy 0.262 (0.27); Wong surgery 0.540 (0.540); Wong surgery plus WBRT 0.232 (0.232). The Bonadio rows differ from the printed value by 0.007 and 0.008 at face value. Those differences lie outside half a unit of the printed decimals, but they fall within the rounding bounds of the printed limits, so no defect is claimed for them.

Nominal Wald p values from the printed limits (derived) were also computed: Gui univariate 0.0069 (printed 0.006); Gui multivariate 0.346 (printed 0.3); Suzuki far below 0.0001; Kye 0.0154 (printed 0.015); Bonadio surgery alone 0.0196 (printed 0.018); Bonadio surgery plus radiotherapy far below 0.001; Wong surgery 0.1505 (printed 0.150); Wong surgery plus WBRT 0.00022 (printed below 0.001). The table does not name the test behind each p value (it says only "univariate analysis" or "multivariate analysis"), so these p values were not sealed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The discrepancy is a single printed percentage that does not follow from its printed count over the denominator the paper uses. The printed count 10 over 147 gives 6.80% (derived). The count implied by 6.6% of 147 is 9.70 (derived), which is not a whole number. The nearest counts give 9/147 = 6.12% and 11/147 = 7.48% (derived). Printing 6.8 in place of 6.6 closes the gap, so the discrepancy is a single changed digit in the printed percentage. The printed count of 10 is consistent with the sum of the four topic counts, which is 147.

The denominator is fixed by the sibling rows. The printed 99 (67.3%) reproduces only at a denominator of 147 among values from 146 to 148 (99/146 = 67.8%, 99/148 = 66.9%, both derived). A denominator of 151 or 152 would give 10 (6.6%) (10/151 = 6.62%, 10/152 = 6.58%, derived), but no printed value in the paper uses either number.

## Falsification Checks & Alternative Explanations

Alternative denominators were tested: 146, 148, 151 and 152. Only 151 and 152 give 6.6% from the count 10, and the sibling percentage rules them out as the paper's denominator. Alternative counts were tested: 9 gives 6.1% and 11 gives 7.5%. Neither matches 6.6%. Rounding variants (half-up, half-even and truncation) all give 6.8 from 6.80, so the printed value does not arise from rounding.

The Results do not print a missing-data note for the topic breakdown. The sentence states the four counts as the studies included in the review, and the counts sum to 147 exactly, so no unlisted remainder is implied. Figure 1, the search flow diagram, carries an "NA: Not available" note, but it is an image and its contents were not read for counts.

Text-only difference, not sealed: the Background gives brain metastasis incidence in colorectal cancer as 0.6% to 3.2% with no citation, and the Introduction gives 0.1% to 3% with citations 3 to 5. No table reports either range, so no kernel check applies. The paper does not reconcile the two ranges, and they are reported here without a verdict.

Table 3 p values were not sealed because the test is not named. Table 3 confidence limits were not sealed because of the hyphen range problem described above. Both sets of values are reported as derived numbers in the Deterministic Forensic Verification section.

## Limitations & Scope of Verdict

The audit used the cached JATS full text. Figure 1 (the search flow diagram) and Figure 2 (the topic distribution) are images. Their counts were not read, so the reduction from 1648 screened articles to 147 included studies is not reconciled, and no count in either figure is checked.

Table 3 reports estimates from other studies. The underlying data are not in the review, so the estimates cannot be recomputed beyond their printed limits. Table 1 and Table 2 contain no counts or statistics and are not checked.

The verdict is FINDING_CONFIRMED on one printed percentage. It is marked as not affecting the headline, because the review's conclusions do not cite the chemotherapy share. No supplementary material is printed for this paper, and no external file was used beyond the cached full text and the registry records listed above.

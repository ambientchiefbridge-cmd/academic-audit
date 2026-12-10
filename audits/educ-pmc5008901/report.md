# Audit Report: Improving Underrepresented Minority Student Persistence in STEM

- Work ID: `educ-pmc5008901`
- Track: `education-policy`
- DOI: `10.1187/cbe.16-01-0038`
- PMCID: `PMC5008901`
- Journal: CBE life sciences education

## Target Work & Canonical Source Anchors

- `pmc_pmc5008901` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=5008901&retmode=xml` (SHA-256: `a75ba25345aa118bb62686c41586faf8605b9f025fa1c2d299d23065e694445d`)
- `oa_10_1037_a0020743` (`openalex_canonical_json`): DOI `10.1037/a0020743` (SHA-256: `9b95d5b11b9f946dc0d03f2c9b100eb05a20eff9f4ec3a4aa8d87a8ad3103053`)
- `oa_10_1037_a0034679` (`openalex_canonical_json`): DOI `10.1037/a0034679` (SHA-256: `b716f0078b0d1787c8e62375762eb64491a2fa8d27a55f22709a0fd19b39f545`)
- `oa_10_1187_cbe_02_10_0050` (`openalex_canonical_json`): DOI `10.1187/cbe.02-10-0050` (SHA-256: `dd2661301e248f1037e9e0b4e573fc7d79d760ce47cf515220db28b7826c3fde`)
- `oa_10_1187_cbe_16_03_0117` (`openalex_canonical_json`): DOI `10.1187/cbe.16-03-0117` (SHA-256: `860139cbf811f5a00bea2d5f74a0d0b515289ad7fc1effef60ff9a641b5bc677`)
- `oa_10_3102_0162373710392371` (`openalex_canonical_json`): DOI `10.3102/0162373710392371` (SHA-256: `112eedfb581215bfcfe3be7939cb9f31223af7c263f1fe99712efc9fec9ca5c4`)

Estrada et al. (2016) is a consensus policy report from the Joint Working Group on Improving Underrepresented Minority (URM) Persistence in STEM, convened by NIGMS and HHMI and published in *CBE—Life Sciences Education* (Fall 2016; received January 14, 2016; accepted June 3, 2016; 141-day turnaround). The 15 authors apply Kurt Lewin's planned-change framework (field theory, action research, and unfreezing-moving-refreezing) to propose five institutional recommendations. The article contains no primary empirical study, sample randomization, or original null-hypothesis tests; instead, it synthesizes published intervention studies alongside two qualitative tables (Tables 1 and 2), one conceptual diagram (Figure 2), and one descriptive bar chart compiled from U.S. Census and NSF IPEDS data (Figure 1: URM shares of 29.3% of the 2010 U.S. population, 14.7% of STEM bachelor's degrees, 12.6% of STEM master's degrees, 8.3% of STEM doctorates, and 7.3% of STEM faculty in 2008).

## Audited Claims & Verbatim Quotes

Verification anchored on the working group charge, five core DOI-bearing bibliography entries supporting the report's recommendations, and two empirical efficacy claims in the main text:

- Working group charge (`pmc_pmc5008901`, `.//body`): "System, Completions Survey, 2001-10; and faculty: National Science Foundation statistics. As members of the Joint Working Group on Improving URM Persistence in STEM—convened by the National Institute of General Medical"
- Reference B21 (`pmc_pmc5008901`, `.//ref-list`): "minority student integration into the scientific community J Educ Psychol 2011 103 206 222 10.1037/a0020743 PMC3087606 21552374 Graham MJ Fredrick J Byars-Winston A Hunter A Handelsman J Increasing"
- Reference B23 (`pmc_pmc5008901`, `.//ref-list`): "gap for first-generation students in undergraduate biology J Educ Psychol 2013 106 375 389 10.1037/a0034679 PMC4103196 25049437 Hernandez PR Schultz PW Estrada M Woodcock A Chance RC Sustaining optimal"
- Reference B43 (`pmc_pmc5008901`, `.//ref-list`): "program at UC Berkeley: more questions than answers Cell Biol Educ 2003 2 117 121 12888847 10.1187/cbe.02-10-0050 PMC162187 Mercia J Better intro courses seen as key to reducing attrition of STEM majors Science"
- Reference B55 (`pmc_pmc5008901`, `.//ref-list`): "and completion of science, engineering, and mathematics degrees CBE Life Sci Educ 2016 15 10.1187/cbe.16-03-0117 PMC4909342 27252296 Sarayreh BH Khudair H Barakat EA Comparative study: the Kurt Lewin of"
- Reference B57 (`pmc_pmc5008901`, `.//ref-list`): "disparities in the sciences through minority training programs Educ Eval Policy Anal 2011 33 95 114 10.3102/0162373710392371 PMC3839574 24285910 Seymour E Hewitt N Talking about Leaving: Factors Contributing to High"
- Values-affirmation claim (`pmc_pmc5008901`, `.//body`): "to 2) focus on the relevance and utility value of their biology course material (or not). Results showed improved course grades, semester grades, and persistence for first-generation students (relative to continuing-generation"
- Course-based research claim (`pmc_pmc5008901`, `.//body`): "authentic research experiences for URMs during the academic year particularly has been shown to increase persistence ( Hurtado et al. , 2009 ; Schultz et al. , 2011 ; Rodenbusch et al. , 2016 ). Address Student Resource Disparities There is"

## Deterministic Forensic Verification

All seven deterministic checks in `proof.json` executed cleanly with `REPRODUCED_CLEAN` verdicts:

1. `c1_ref_b21_estrada_2011` (`citation_forensics`): DOI `10.1037/a0020743` matched OpenAlex canonical record for Estrada, Woodcock, Hernandez, and Schultz (2011) with title Jaccard 1.0 and all four surnames matching (`['estrada', 'hernandez', 'schultz', 'woodcock']`).
2. `c2_ref_b23_harackiewicz_2013` (`citation_forensics`): DOI `10.1037/a0034679` matched OpenAlex canonical record for Harackiewicz et al. (2013) with title Jaccard 1.0 and all seven surnames matching (`['blair', 'canning', 'giffen', 'harackiewicz', 'hyde', 'rouse', 'tibbetts']`).
3. `c3_ref_b43_matsui_2003` (`citation_forensics`): DOI `10.1187/cbe.02-10-0050` matched OpenAlex canonical record for Matsui, Liu, and Kane (2003) with title Jaccard 1.0 and all three surnames matching (`['kane', 'liu', 'matsui']`).
4. `c4_ref_b55_rodenbusch_2016` (`citation_forensics`): DOI `10.1187/cbe.16-03-0117` matched OpenAlex canonical record for Rodenbusch, Hernandez, Simmons, and Dolan (2016) with title Jaccard 1.0 and all four surnames matching (`['dolan', 'hernandez', 'rodenbusch', 'simmons']`).
5. `c5_ref_b57_schultz_2011` (`citation_forensics`): DOI `10.3102/0162373710392371` matched OpenAlex canonical record for Schultz et al. (2011) with title Jaccard 1.0 and all seven surnames matching (`['aguilar', 'chance', 'estrada', 'hernandez', 'schultz', 'serpe', 'woodcock']`).
6. `c6_claim_harackiewicz_2013` (`citation_claim_integrity`, mode `claim_contradiction`, kind `significance_reversal`): Checked the paper's summary of Harackiewicz et al. (2013) against the OpenAlex canonical abstract, which confirms that values affirmation significantly improved final course grades, semester GPA, and retention in the second biology course for first-generation students.
7. `c7_claim_rodenbusch_2016` (`citation_claim_integrity`, mode `claim_contradiction`, kind `significance_reversal`): Checked the paper's persistence claim citing Rodenbusch et al. (2016) against the OpenAlex canonical abstract, which confirms that completing all three semesters of the Freshman Research Initiative significantly increased STEM degree completion and six-year graduation rates.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Under the `citation_forensics` kernel, a mismatch is flagged only when a DOI resolves to a record of at least 10 characters in title and at least one author with zero surname overlap and title token Jaccard below 0.10. All five audited references scored title Jaccard 1.0 and 100% surname overlap, leaving zero ambiguity. Under the `citation_claim_integrity` kernel, a contradiction requires the target text to assert positive significance while the cited canonical record states a null finding or an explicit `p >= 0.10`; here, both cited abstracts affirm statistically significant positive outcomes matching Estrada et al.'s text. Beyond the seven kernel checks, manual screening of all 23 DOI-bearing entries out of 71 total references confirmed non-retracted status in OpenAlex, and inspection of Figure 1 (`es5fig1.jpg`, 760x328 pixels) showed monotonic bar widths ordered cleanly from 7.3% through 29.3% with minor 1 to 5 pixel bevel/shadow offsets typical of Excel raster exports rather than substantive scale distortion.

## Falsification Checks & Alternative Explanations

Before finalizing `REPRODUCED_CLEAN`, alternative sources of discrepancy were checked and ruled out. First, JATS XML parsing confirmed zero inline test statistics (`nhst_scanned = 0`), zero summary mean/SD tables (`fab_flagged = 0`), and purely qualitative cells in Tables 1 and 2, eliminating parametric arithmetic or contingency-table failure modes. Second, automated screening of all 23 DOI-bearing references in OpenAlex checked for pre-publication retractions and returned zero retracted citations. Third, secondary programmatic statistics quoted in the narrative were cross-checked against open-access PMC full texts where available: for Spelman College, Estrada et al. report "more than 22% of graduates obtaining advanced STEM, medical, and allied health degrees (Jackson and Winfield, 2014)", whereas Jackson and Winfield (`PMC4280840`) state "16 percent of its graduates have entered STEM graduate programs"; because Estrada et al. aggregate medical and allied health degrees alongside STEM graduate programs, this difference reflects a broader outcome definition rather than a significance reversal or sample-size error.

## Limitations & Scope of Verdict

This audit verified the canonical JATS XML of `PMC5008901`, the 23 DOI-bearing bibliography entries against OpenAlex, five full author-title `citation_forensics` checks, two `citation_claim_integrity` abstract checks, and visual inspection of Figure 1. Forty-eight bibliography entries lacked DOIs (books, government reports, conference papers, and websites) and were not queried via OpenAlex, and primary external Census/IPEDS microdata underlying Figure 1 were not re-tabulated. Within these explicit bounds, all verified bibliographic anchors and cited empirical claims reproduced cleanly without defect.

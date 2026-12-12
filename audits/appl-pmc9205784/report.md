# Audit Report: Sotigalimab and/or nivolumab with chemotherapy in first-line metastatic pancreatic cancer: clinical and immunologic analyses from the randomized phase 2 PRINCE trial.

- Work ID: `appl-pmc9205784`
- Track: `applied-econ` (scaffold value; the paper is a randomized clinical trial report)
- DOI: `10.1038/s41591-022-01829-9`
- PMCID: `PMC9205784`
- Journal: Nature medicine (2022)

## Target Work & Canonical Source Anchors

- `pmc_pmc9205784` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=9205784&retmode=xml` (SHA-256 recorded in source_snapshot.json)
- `ctgov_nct03214250` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT03214250` (SHA-256 recorded in source_snapshot.json)

The target work reports the randomized phase 2 portion of the PRINCE trial in first-line metastatic pancreatic ductal adenocarcinoma. The efficacy population has three arms: nivolumab with chemotherapy (n = 34), sotigalimab with chemotherapy (n = 36), and sotigalimab with nivolumab and chemotherapy (n = 35), for 105 patients in total. The primary endpoint is the one-year overall survival rate of each arm against a historical rate of 35 percent. Table 1 gives baseline characteristics by arm. Extended Data Tables 1 and 2 (clinical activity and treatment-related adverse events) are present in the cached source only as image files, so their contents were not analysed. The registry record NCT03214250 was cached but was not compared with the paper.

## Audited Claims & Verbatim Quotes

The primary survival claim for the nivolumab arm reads: "For nivo/chemo, the 1-year OS rate was 57.7% (one-sided P = 0.006, one-sided 95% lower confidence bound = 41.7%)". The sotigalimab arms read: "For sotiga/chemo, the 1-year OS rate was 48.1% (one-sided P = 0.062, one-sided 95% lower confidence bound = 33.7%)" and "For sotiga/nivo/chemo, the 1-year OS rate was 41.3% (one-sided P = 0.233, lower confidence bound=27.0%)".

The Methods state the response interval method: "CIs for ORRs were calculated using the Clopper–Pearson method." The Methods also state the test: "P values were calculated using a one-sided, one-sample z-test of the Kaplan–Meier estimate of the 1-year OS rate (and its standard error) against the historical rate of 35%." The one-sided bound is described only as "the lower bound of the CI" and the transformation is not named.

The baseline table claims are printed as counts and integer percentages, for example "Female 14 (41) 13 (36) 16 (46)" and "Head 14 (41) 17 (47) 19 (54)". The Table 1 footnote defines the population: "The efficacy population includes all randomized and dosed patients in phase 2 and DLT-evaluable patients from phase 1b enrolled at the recommended phase 2 dose of sotiga."

## Deterministic Forensic Verification

Five contingency checks were run on the Table 1 breakdowns (sex, race and ethnicity, ECOG performance status, tumor location, and stage at diagnosis). Each check tests whether the printed category counts sum to the three printed arm sizes. All five return REPRODUCED_CLEAN.

Printed values are the arm sizes 34, 36 and 35, the category counts and the integer percentages. Derived values are the column sums, the exact percentages from the counts and the comparisons at integer precision. All printed integer percentages in these five blocks reproduce at integer precision, except the prior chemotherapy cell discussed below, which is outside the blocks checked.

Two further derived checks were run without the kernel. First, the printed response rates and their 95 percent intervals match the Clopper–Pearson method. For example, 17 of 34 gives 50.0 percent with an exact interval of 32.4 to 67.6, which rounds to the printed 50 (32, 68). The counts were inferred from the printed percentages, so this is a consistency test and not a count check. Second, the one-year survival p values and lower bounds were tested against two one-sided bound forms, described in the next section. These derived checks are reported but not counted as verdict checks.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the link from the arm sizes and printed counts to the five margin checks, and the separate survival-bound test that was not counted.

For the nivolumab arm, the printed P of 0.006 with the z-test implies a standard error of about 0.090 (derived). Under the rounding ranges of the printed 57.7 percent and P, a normal one-sided lower bound would fall between 42.65 and 43.03 percent (derived), which does not overlap the printed 41.7 percent (rounding interval 41.65 to 41.75). Under a log-log transformed one-sided bound, the same ranges give 41.34 to 41.76 percent, which overlaps the printed value. For the sotigalimab with chemotherapy arm, the normal bound gives 34.05 to 34.13 percent against the printed 33.7 percent, and the log-log bound gives 33.59 to 33.68 percent, which overlaps the printed value. For the three-arm sotigalimab group, both forms overlap the printed 27.0 percent.

The printed values are therefore consistent with a log-log one-sided bound and inconsistent with a normal one for two arms. The Methods do not name the transformation, so the mismatch is attributable to an unstated method rather than a defect, and it was not counted.

Two printed integer percentages differ from their exact values by more than rounding at integer precision. The prior chemotherapy cell for the nivolumab arm is printed as 27 percent, and 9 of 34 is 26.47 percent (derived), a difference of 0.53 points. The nivolumab discontinuation count is printed in the text as "Six (17%)", and 6 of 34 is 17.65 percent (derived), a difference of 0.65 points. Under the one-percentage-point materiality rule used in this audit, neither was counted. A zero-tolerance percentage test would flag both, so the threshold choice matters and is disclosed here.

## Falsification Checks & Alternative Explanations

Each margin check cites the Table 1 footnote definition of the efficacy population (`methods_quote`). The footnote defines the population from which the arm sizes are taken, so the margin checks test the arithmetic of the printed table against that population.

Alternative explanations for the survival-bound mismatch under a normal form include a log-log or other transformed bound, a Greenwood standard error that differs from the one implied by P, or rounding of the printed P. The transformation and the standard error method are not stated, so none of these can be confirmed from the printed text.

Alternative explanations for the two integer-percentage differences include a denominator that excludes a missing participant. The Table 1 footnote a states that one nivolumab patient was excluded from the time-from-diagnosis calculation, but it does not state an exclusion for prior treatment, so this explanation is not established.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN covers five margin checks on Table 1. These checks reconcile category counts with arm sizes. They do not test the survival estimates, the response rates, the hazard or the biomarker analyses, which need individual-level records. The derived Clopper–Pearson and log-log comparisons are reported but not counted as verdict checks. The survival p values and lower bounds were not counted because the transformation is not stated in the Methods.

The Extended Data tables exist in the cache only as images and were not analysed. The supplementary tables were not accessible through the cache. The track label in the scaffold (applied-econ) does not match the clinical trial content, and it was left unchanged. The audit used the JATS full text and the registry record only, and it did not compare registered outcomes with the published endpoints.

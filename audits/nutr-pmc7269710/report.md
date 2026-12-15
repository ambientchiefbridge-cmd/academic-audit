# Audit Report: Investigation of three clusters of COVID-19 in Singapore: implications for surveillance and response measures

- Work ID: `nutr-pmc7269710`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(20)30528-6`
- PMCID: `PMC7269710`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target work is the epidemiological investigation of the first three COVID-19 clusters in Singapore (a tourist group and shopworkers, a company conference, and a church), published in The Lancet in 2020 (DOI `10.1016/s0140-6736(20)30528-6`, cited 702 times). The canonical source anchor is the PubMed Central JATS full-text XML (`pmc_pmc7269710`), hashed with SHA-256 in `source_snapshot.json`. No ClinicalTrials.gov identifier is present because the study is an outbreak surveillance and contact-tracing investigation rather than a clinical trial. The JATS XML contains one demographic and clinical table (Table, `tbl1`) covering the `17` cases confirmed in Singapore and three figure captions.

## Audited Claims & Verbatim Quotes

Five deterministic claims were anchored directly to verbatim strings in Table (`tbl1`) and the Results section (`cesec90`), alongside the case definition in Methods: "A confirmed case of COVID-19 is defined as an individual with a respiratory sample positive for SARS-CoV-2, using a laboratory-based PCR test".

1. Table gender counts (`.//table-wrap[@id='tbl1']`): "Gender Male 7 (41%) Female 10 (59%)".
2. Table cluster counts (`.//table-wrap[@id='tbl1']`): "Cluster A (tourist group from China and shopworkers) 9 (53%) B (company conference) 3 (18%) C (church) 5 (29%)".
3. Table chest radiography counts (`.//table-wrap[@id='tbl1']`): "Chest radiography findings on admission † Present 8 (53%) Absent 7 (47%)".
4. Cluster sizes in Results (`.//sec[@id='cesec90']`): "36 individuals were confirmed to have COVID-19, and these people were related to three local clusters, referred to as A (containing 11 people), B (consisting of 20 individuals), and C (comprising five people; figure 1 ).".
5. Local versus overseas reporting in Results (`.//sec[@id='cesec90']`): "Of these affected individuals, 17 tested positive for SARS-CoV-2 in Singapore, of whom only two (both from cluster C) had recent travel history to China 14 days before onset of symptoms ( table ). Two people from cluster A and 17 from cluster B were reported by the health authorities of countries where they resided or travelled to.".

## Deterministic Forensic Verification

Five kernel checks were executed against the SHA-256-verified XML:

1. `chk-t1-gender` (`contingency`). Male (`7`) and female (`10`) counts sum to `17`, and `7/17 = 41.18%` (`41%`) and `10/17 = 58.82%` (`59%`) reproduce at zero decimals. Verdict: `REPRODUCED_CLEAN`.
2. `chk-t1-cluster` (`contingency`). Singapore-confirmed cases by cluster (`9`, `3`, and `5`) sum to `17`, and `9/17 = 52.94%` (`53%`), `3/17 = 17.65%` (`18%`), and `5/17 = 29.41%` (`29%`) reproduce at zero decimals. Verdict: `REPRODUCED_CLEAN`.
3. `chk-t1-cxr-subset` (`contingency`). Admission chest radiography counts (`8` present, `7` absent) sum to `15`, matching footnote `†` ("Data available for 15 individuals"), and `8/15 = 53.33%` (`53%`) and `7/15 = 46.67%` (`47%`) reproduce at zero decimals. Verdict: `REPRODUCED_CLEAN`.
4. `chk-cluster-total-conservation` (`supplement_conservation`, mode `denominator_conservation`). Cluster counts `[11, 20, 5]` sum to `36` with zero gap. Verdict: `REPRODUCED_CLEAN`.
5. `chk-local-overseas-conservation` (`supplement_conservation`, mode `denominator_conservation`). Singapore cases (`17`) plus overseas-reported Cluster A (`2`) and Cluster B (`17`) cases sum to `36` with zero gap. Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Every remaining percentage in Table (`tbl1`) was inspected directly against `n = 17`: ethnic origin (`16` Chinese = `94%`, `1` Other = `6%`), nationality (`13` Singaporean = `76%`, `3` Chinese = `18%`, `1` Indonesian = `6%`), chronic illness (`3` Yes = `18%`, `14` No = `82%`), travel to China (`2` Yes = `12%`, `15` No = `88%`), and all nine symptom frequencies (`15` = `88%`, `14` = `82%`, `8` = `47%`, `6` = `35%`, `5` = `29%`, `4` = `24%`, `3` = `18%`, `1` = `6%`). All 25 count-percentage entries in Table (`tbl1`) reproduce exactly under half-to-even or half-up integer rounding. Cluster-level local and overseas counts also reconcile one-to-one: Cluster A (`9 + 2 = 11`), Cluster B (`3 + 17 = 20`), and Cluster C (`5 + 0 = 5`).

## Falsification Checks & Alternative Explanations

For admission chest radiography, `8 (53%)` and `7 (47%)` would fail against a denominator of `17` (`47%` and `41%`), whereas footnote `†` explicitly restricts the denominator to `15` individuals with available imaging, yielding `53.33%` and `46.67%`. Because the paper prints median (IQR) values for continuous age and onset-to-hospitalisation intervals without means, standard deviations, or regression ratios, integer granularity and log-ratio tests were not applied.

## Limitations & Scope of Verdict

This audit verifies internal count conservation and all printed percentages in the Table and Results text of the cached JATS XML. It does not audit the R transmission-interval estimation on `19` exposure-onset pairs, verify overseas case counts reported by foreign health authorities, or inspect the supplementary appendix or figure images. Crossref reference checking returned HTTP 429 during precheck.

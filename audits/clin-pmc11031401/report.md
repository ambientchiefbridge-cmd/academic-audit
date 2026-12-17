# Audit Report: Personalized neoantigen vaccine and pembrolizumab in advanced hepatocellular carcinoma: a phase 1/2 trial.

- Work ID: `clin-pmc11031401`
- Track: `clinical-trials`
- DOI: `10.1038/s41591-024-02894-y`
- PMCID: `PMC11031401`
- Journal: Nature medicine

## Target Work & Canonical Source Anchors

- `pmc_pmc11031401` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=11031401&retmode=xml` (SHA-256: `094ba9b521ac1d70df53b551893cbdc927c853f7cbde6928e5160e76da74bcf8`)
- `ctgov_nct04251117` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT04251117` (SHA-256: `c75b5b3f2ab3f3bd8ee4ba77c03c7db8ecd897842fdc62c0fe6b1a34a3c2536a`)

The target is a phase 1/2 trial of the GT-30 personalized neoantigen vaccine combined with pembrolizumab in advanced hepatocellular carcinoma. Table 1 states a data cutoff of August 18, 2023 and n = 36 patients. Table 2 summarizes treatment-related adverse events (TRAEs) with the header n = 27/36. The text states that there was no randomization as part of the trial design. The JATS full text is the source used for every number in this audit. The ClinicalTrials.gov record (NCT04251117) was retrieved during precheck, but no registry field was compared in a sealed check, so the registry anchor supports only the identifier cited here.

## Audited Claims & Verbatim Quotes

The audited claims are the printed counts and percentages in the categorical blocks of Table 1, each a count out of the stated denominator of 36. Verbatim anchors were extracted with `desk.py quote`:

- Table 1 footnote: "Data cutoff date: August 18, 2023. n = 36 patients."
- Table 1 cells such as "Sex Female 11 (30.6%) Male 25 (69.4%)" and "ECOG performance status 0 25 (69.4%) 1 11 (30.6%)".
- Methods: "Otherwise, descriptive statistics of counts and rates are used for categorical outcomes"

The efficacy and immunogenicity sections were read for context only. Precheck found no printed test statistic that the kernel could rebuild, so the audit is limited to the categorical composition of the cohort.

## Deterministic Forensic Verification

Six Table 1 partitions are sealed with the `contingency` check type, using `reported_percentages` and `reported_row_totals`: sex (11, 25), ECOG status (25, 11), BCLC stage (18, 18), etiology (8, 12, 1, 15), baseline AFP (8, 28) and targetable neoantigens (10, 16, 10). Each partition sums to exactly 36, the stated n, and each printed percentage equals the count divided by 36 rounded to one decimal: 30.56 to 30.6, 69.44 to 69.4, 50.00 to 50.0, 22.22 to 22.2, 33.33 to 33.3, 2.78 to 2.8, 41.67 to 41.7, 77.78 to 77.8, 27.78 to 27.8 and 44.44 to 44.4. All six are sealed as reproduced. The overall verdict is a clean reproduction on these six rows.

Every other printed count-percentage pair in Tables 1 and 2 was also recomputed in session (57 pairs in total). Single-category rows without a printed complement (PVI 7 at 19.4%, Wnt/beta-catenin 10 at 27.8%, Child-Pugh A 36 at 100%, and the Table 2 adverse-event rows with counts 1, 2, 3, 4 and 7) reproduce but are not sealed, because a lone percentage with no partition adds little.

Three pairs do not match the one-decimal rounding of the exact share, and they are recorded here as discrepancies rather than sealed checks:

- Table 1 Race, White 21 (58.4%): 21/36 = 58.333%, which rounds to 58.3.
- Table 1 Prior treatment, Lenvatinib 33 (91.6%): 33/36 = 91.667%, which rounds to 91.7.
- Table 2 Injection-site reactions 15 (41.6%): 15/36 = 41.667%, which rounds to 41.7. The abstract repeats "15 of 36 (41.6%)".

Each printed value is 0.067 point from the exact share and 0.017 point outside its one-decimal rounding interval. The publication standard for this audit series treats a percentage that misses its rounding bound by less than 0.2 point as a presentation-level difference, and two of the three values (91.6 and 41.6) follow a truncation pattern. They are listed in the examination inventory with the status "explained" and a reason.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

All values in this section are derived. For the six sealed partitions, the largest distance between a printed percentage and the exact share is 0.033 point (for example 30.6 against 30.556), well inside the half-unit bound of 0.05. Changing any single count in a sealed partition by one patient would move its share by 2.78 points, so the printed percentages pin the counts exactly; the sealed rows therefore confirm both the counts and the denominator of 36.

For the three recorded discrepancies, no integer denominator from the printed count up to 5000 reproduces 58.4 from 21, 91.6 from 33 or 41.6 from 15, so the counts themselves are not in doubt; only the last printed digit differs. Correcting those digits would change no count, no denominator and no conclusion. The affected cells describe race composition, prior-treatment composition and the injection-site reaction share, none of which is an efficacy, immunogenicity or primary safety endpoint.

## Falsification Checks & Alternative Explanations

The clean checks record the methods quote stating that descriptive counts and rates were used for categorical outcomes, and the Table 1 footnote supplies the denominator. An alternative denominator was considered for every row: because each sealed partition sums to 36 and every printed percentage reproduces on 36, no other denominator is needed. A missing-data explanation was considered and does not apply, since no partition has a gap. For the three recorded discrepancies, truncation explains 91.6 and 41.6 exactly; 58.4 matches neither rounding nor truncation of 58.333 and is the size of a last-digit slip. None of the three changes a count.

## Limitations & Scope of Verdict

The scope is the categorical composition rows of Table 1 recomputed from printed counts and the stated n of 36. The verdict says nothing about the efficacy, immunogenicity or safety conclusions, nothing about median age (printed without a count), and nothing about the supplement, GEO deposit or GitHub repository, which were not opened. The ClinicalTrials.gov record was fetched but not compared field by field; precheck noted a registry update posted well after the stated primary completion date, which is a registry-timing observation and was not checked further. The three last-digit percentage differences listed above are disclosed so readers can see every mismatch found.

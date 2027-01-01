# Audit Report: The oral VEGF receptor tyrosine kinase inhibitor pazopanib in combination with the MEK inhibitor trametinib in advanced cholangiocarcinoma.

- Work ID: `clin-pmc5520097`
- Track: `clinical-trials`
- DOI: `10.1038/bjc.2017.119`
- PMCID: `PMC5520097`
- Journal: British journal of cancer

## Target Work & Canonical Source Anchors

- `pmc_pmc5520097` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=5520097&retmode=xml` (SHA-256: `08b1216b75fea4478c1527a4db726281415152e4b83e7dc85c26dd88303770fd`)
- `ctgov_nct01438554` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT01438554` (SHA-256: `d11d62f7b42788e6a5d5c0c5822200d6bd90b47d5f27702bd26633f136f022a6`)

The paper reports an open-label, multicentre, single-arm expansion cohort of 25 adults with advanced cholangiocarcinoma, treated with pazopanib 800 mg and trametinib 2 mg daily. The primary outcome is stated as the 4-month progression-free survival (PFS) rate against a prespecified null of 25%. The trial is stated to be registered as NCT01438554. The cached registry record was last updated on 2018-08-29 and lists its primary outcomes as maximum tolerated dose and adverse events. The cached record was compared as retrieved; archived versions from before completion were not downloaded.

## Audited Claims & Verbatim Quotes

The audited claims are the baseline counts in Table 1, the adverse-event counts in Table 2, the disease control count in the Results text, and the registry record. Each table count and printed percentage was bound to its quoted passage. The denominator of 25 is bound to the Results sentence that states 25 patients were enrolled. The disease control count of 15 of 20 is bound to the sentence stating "15 out of 20 (75%)".

The primary outcome is quoted from the Statistical methods section: "The primary outcome measure was 4-month PFS rate." The abstract gives the same endpoint as "The primary end point was progression-free survival (PFS)". The cached registry record lists primary outcomes "Maximum tolerated dose (MTD) of pazopanib and GSK1120212" and "Adverse events as a measure of the safety and tolerability profile", and lists "Progression-free survival (PFS) in patients with advanced thyroid cancer, soft tissue sarcoma and cholangiocarcinoma being treated at MTD" as secondary.

## Deterministic Forensic Verification

Nine contingency checks were run. Together they cover 55 printed percentages: Table 1 sex (2 cells), race (4), treatment site (2), ECOG status (2), subtype (2), prior radiation (1), the disease control count (1), Table 2 grades 1-2 (31 rows) and Table 2 grades 3-4 (10 rows). Every printed percentage reproduced at its printed precision, and every count and total matched exactly. The Table 1 blocks sum to the 25 enrolled in each block. The Table 2 rows each divide by 25, the number treated. All 9 contingency checks passed the kernel.

The registry record was read but no registry check was sealed. Its primary outcomes are maximum tolerated dose and adverse events, and the paper's primary outcome is the 4-month PFS rate. The record covers the whole parent study: a phase 1 dose-finding trial in several solid tumours with 89 enrolled. The paper reports one 25-patient expansion cohort from it. The record lists progression-free survival in cholangiocarcinoma at the maximum tolerated dose as a secondary outcome and gives no cohort-specific primary outcome, so the two primary outcomes describe different populations. Nine checks were sealed in total, and all nine passed.

Values recomputed by hand, not sealed as checks: the exact binomial 95% interval for 15 of 20 is 50.9-91.3%, which rounds to the printed 51-91%. The exact binomial 95% interval for 1 of 20 is 0.127-24.87%, which rounds to the printed 0.13-24.9%. The flow of 20 evaluable plus 5 not evaluable equals 25, and the reasons 1 + 1 + 3 equal 5. The grade 3/4 total of 14 (56%) equals 14 of 25.

Not sealed: the 4-month PFS rate of 40% with its interval 24.7-64.6%, the P value of 0.063, the 2-month PFS rate, the median PFS and survival values, and the survival rates at 2, 4 and 6 months. These are Kaplan-Meier or Brookmeyer-Crowley estimates that need event times, which are not printed. No exact binomial test reproduces P = 0.063: one-sided P for 10 of 25 against 0.25 is 0.071, and two-sided P is 0.103. The paper does not name the test, so no p-value check was sealed.

The objective response count is printed as the word "one" (one (5%)). A word cannot be bound to a numeric input, so it was not sealed. The value 1 of 20 gives 5.0%, which agrees with the printed value.

The text list of grade 3/4 events omits elevated liver function tests, which Table 2 prints for 3 patients (12%). The abstract includes abnormal liver enzymes. This is a difference in a text list, not a numeric conflict, and was not sealed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The registry difference would be a discrepancy only if the record set a primary outcome for the cholangiocarcinoma cohort. It does not. The record's title is a phase 1 study in advanced solid tumours, enriched with thyroid cancer, soft tissue sarcoma and cholangiocarcinoma. The paper says the dose was set in an earlier dose escalation study and that it reports an expansion cohort. A reader should still know two things: the cached record lists cholangiocarcinoma PFS as secondary, with a time frame of about one year, and the paper does not mention this.

The table checks do not depend on any rounding allowance beyond whole-number precision. Each printed percentage differs from the exact value by less than half a unit. The disease control rate is 75.0% exactly, and its printed interval rounds from the exact binomial limits. No table value was found to fail a kernel check.

## Falsification Checks & Alternative Explanations

For the registry difference, three readings remain open: the cohort's primary outcome was set in a protocol amendment that was not entered in the registry; it was set in the protocol from the start and the registry described only the parent study; or it was chosen later. The paper describes a null rate of 25% as pre-established and a planned interim analysis, which fits the first two. The cached record cannot separate them, and no archived version or protocol was available.

For the table checks, the only alternative denominators tested were the printed N of 25 and the sum of the printed block counts. Both agree with the printed percentages. No alternative correction or test applies to the count checks.

## Limitations & Scope of Verdict

The verdict covers the full text and the cached registry record. Figures 2 and 3 (Kaplan-Meier curves) were not read, and no value was taken from them. The supplementary material was not available. Supplementary files were not found in the precheck.

The Kaplan-Meier PFS and survival estimates, the P value of 0.063 and the median values were not recomputed, because event times are not printed. Whether the cohort's primary outcome was registered anywhere before enrolment remains open.

The precheck flagged a published correction (erratum dated 2018-01-09). Its text was not downloaded, so its content is not reflected in this bundle.

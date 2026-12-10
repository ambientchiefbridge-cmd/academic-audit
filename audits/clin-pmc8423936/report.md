# Forensic Audit Report: clin-pmc8423936

## Target Work & Canonical Source Anchors

This audit evaluates Judith J. Prochaska, Erin A. Vogel, Amy Chieng, Michael Baiocchi, and Athena Robinson (2021), "A randomized controlled trial of a therapeutic relational agent for reducing substance misuse during the COVID-19 pandemic," Drug and Alcohol Dependence (DOI: 10.1016/j.drugalcdep.2021.108986; PMCID: PMC8423936; NCT04096001, NCT04460027). The JATS XML SHA-256 is d3a2a4c59ebcd86da8d0bdef36137172ac17cb9f9fdb06db9183cbea5d32d4a1, and OpenAlex metadata for DOI 10.2196/14567 is 905eecbc1f9c9cc3fafb922d7abb83b273af1b3433438441ed681317e5dfef7b.

Priority profiling recorded two links to prior audited work psyc-pmc8196355 (shared author Judith J. Prochaska and shared team with Erin A. Vogel, previously associated with an undisclosed funding or conflict-of-interest finding).

## Audited Claims & Verbatim Quotes

Table 1 specifies W-SUDS Group (N = 88) and Waitlist Control Group (N = 92). Audited quotes read:

- Table 1 row 29: "Self-help groups 13.0% (12) 11.4% (10)"
- Table 1 row 30: "Outpatient Services 13.0% (12) 12.5% (11)"
- Table 1 row 31: "Intensive Outpatient / Residential 1.7% (3) 0.6% (1)"
- Table 1 row 32: "Past 30 Day Medication Use for SUD Treatment 5.7% (5) 8.7% (8)"
- Table 2 row 27: "Worsening of Mental/Emotional Health (mod-to-extreme) 64.5% (57) 63.0% (58)"

Controls anchor Table 1 row 52 ("Alcohol 16.8 (9.4) 79 (89.8%) 16.8 (10.1) 74 (80.4%)") and primary GLM prose ("than the waitlist group (F (1,148) = 4.53, p = .035)").

## Deterministic Forensic Verification

![Mechanism diagram](diagrams/mechanism.svg)

Four contingency checks confirmed percentage-margin impossibilities alongside four clean controls. Under N = 88 and N = 92, exact shares are 13.6% and 10.9% for row 29 (printed 13.0%, 11.4%), 13.6% and 12.0% for row 30 (printed 13.0%, 12.5%), and 3.4% and 1.1% for row 31 (printed 1.7%, 0.6%). In Table 2 row 27, 57 of 88 equals 64.8%, not 64.5%.

All four controls reproduced cleanly: row 32 (5.7%, 8.7%), row 52 (89.8%, 80.4%), primary GLM F(1, 148) = 4.53 (exact p = 0.035), and all 29 DOI references verified against OpenAlex.

## Counterfactual Mechanism & Sensitivity Analysis

Denominator inversion reproduces every Table 1 error exactly. Swapping arm denominators in rows 29 and 30 yields 12/92 (13.0%), 10/88 (11.4%), and 11/88 (12.5%). Dividing row 31 by pooled N = 180 yields 3/180 (1.7%) and 1/180 (0.6%). Table 2 row 27 deviates by 0.27 percentage points from 64.8%.

## Falsification Checks & Alternative Explanations

Missing data cannot explain any confirmed error because missingness lowers denominators below arm N, whereas every W-SUDS error requires a denominator above 88 (92, 180, 88.37). Footnote N = 179 explains rows 21 and 22; no footnote marks rows 29 through 31 or Table 2 row 27. Three leads were falsified: nine Table 1 substance-use flags reflected parser misalignment, a Carlisle flag targeted Table 3 change-score standard errors, and NCT04460027 (enrollment 180) matches the primary endpoint while Woebot Health employment is disclosed.

## Limitations & Scope of Verdict

This audit establishes arithmetic errors in four baseline cells without inferring intent or efficacy. Outside these checks, prose reports F(1, 148) = 4.53, p = .035 while Table 3 reports F = 4.35, p = .039, and X2(1, 152) = 0.52, p = .572 matches Fisher exact p for 19/71 versus 18/81.

Bundle text and diagrams are released under CC0-1.0, verification code under Apache-2.0, compiled with contributor model antigravity-batch50.

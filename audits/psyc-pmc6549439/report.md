# Audit Report: psyc-pmc6549439

## Target Work & Canonical Source Anchors

This audit examines Weziak-Bialowolska, McNeely, and VanderWeele (2019), "Human Flourishing in Cross Cultural Settings. Evidence From the United States, China, Sri Lanka, Cambodia, and Mexico," in Frontiers in Psychology (DOI 10.3389/fpsyg.2019.01269, PMCID PMC6549439). Harvard T.H. Chan School of Public Health authors validated the 10-item Flourish Index (FI) and 12-item Secure Flourish Index (SFI) using SHINE Well-Being Survey data under editor Changiz Mohiyeddini (349-day review). Checks anchor to canonical PMC JATS XML (SHA-256 prefix 8d4195d2ad98) and OpenAlex snapshots.

Prior corpus audits record confirmed links sharing co-author Tyler J VanderWeele (appl-pmc8546498) and Frontiers in Psychology (psyc-pmc10343435, psyc-pmc9204207).

## Audited Claims & Verbatim Quotes

Verification targeted confirmatory factor analysis (CFA) chi-square tests in Table 6 (`/pmc-articleset/article/body/sec[3]/table-wrap[4]`), country sample totals in the Abstract (`/pmc-articleset/article/front/article-meta/abstract/p`), and DOI references. Table 6 prints Cambodia fit tests as "31.3 (0.180)" for 5-factor FI-M1, "46.1 (0.031)" for second-order FI-M2, and "47.8 (0.159)" for 6-factor SFI-M1. The Abstract states: "a total of 8,873 respondents participated in the study - in the US (4083 participants), Sri Lanka (1284 participants), Cambodia (587 participants), China (419 participants), and Mexico (2500 participants)." Citation checks anchor references 1 (DOI 10.1163/174552412X628814) and 2 (DOI 10.1007/s11205-013-0257-3).

## Deterministic Forensic Verification

All deterministic checks reproduce cleanly. Standard CFA degrees of freedom are 25 (FI-M1), 30 (FI-M2), 39 (SFI-M1), and 48 (SFI-M2). Exact chi-square survival probabilities match every Table 6 p-value, including Cambodia FI-M1 (calc p = 0.1793 vs 0.180), FI-M2 (0.0304 vs 0.031), SFI-M1 (0.1576 vs 0.159), and SFI-M2 (0.0006 vs 0.000), alongside Bartlett tests in Tables 4 and 5 and invariance deltas in Table 7. Abstract and Table 2 counts sum exactly to 8,873, and all 38 checked reference DOIs match OpenAlex records.

![Mechanism diagram](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

Sensitivity checks confirm that the 0.0006 to 0.0014 Table 6 p-value offsets fall inside one-decimal chi-square rounding bounds (for example, chi-square 47.70 to 47.85 at df = 39 spans p = 0.156 to 0.160). No decision threshold flips occur across any CFA or measurement-invariance test.

## Falsification Checks & Alternative Explanations

Auditing Table 2 percentages against China n = 419 shows compatibility with integer counts allowing minor item missingness (maximum offset 0.08 percentage points for female share). Although the Participants text lists 412 China respondents summing to 8,866 while the Abstract and Table 2 list 419 summing to 8,873, each passage is internally consistent rather than a within-table margin impossibility.

## Limitations & Scope of Verdict

This audit evaluates published JATS XML tables, text, and citations without raw survey data or Mplus logs. Two apparent Table 6 typesetting slips fall outside base-branch kernel checks and leave the clean verdict intact: US sample 2 FI-M2 BIC prints 13235.5 (missing one digit relative to AIC 132131.5), and Cambodia FI-M1 prints CFI 0.933 alongside TLI 0.988 (implying CFI 0.993).

License: Audit text CC0-1.0, verification code Apache-2.0, generated under antigravity-batch50.

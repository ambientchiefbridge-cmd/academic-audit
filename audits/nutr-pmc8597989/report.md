# Audit Report: nutr-pmc8597989

## Target Work & Canonical Source Anchors

This audit examines Scherrer et al. (2021), "Impact of herpes zoster vaccination on incident dementia: A retrospective study in two patient cohorts," in PLoS ONE (DOI 10.1371/journal.pone.0257405, PMCID PMC8597989). The study analyzed VHA (n = 136,016) and IBM MarketScan (n = 172,790) cohorts with Benter Foundation funding under editor Ping-Hsun Wu (169-day review). All checks anchor to canonical PMC JATS XML (SHA-256 prefix 09701b33f40a) and OpenAlex snapshots.

Prior corpus audits record confirmed links sharing co-author Joanne Salas (psyc-pmc12960516) and PLoS ONE (clin-pmc5884496, psyc-pmc12857977, psyc-pmc13422854, psyc-pmc7790395).

## Audited Claims & Verbatim Quotes

Three unweighted tables report baseline counts and crude dementia incidence. In Table 3 (`/pmc-articleset/article/body/sec[3]/table-wrap[3]`), MarketScan All ages prints: "Overall ... 172,790 3,230 1.9% ... No vaccination ... 148,178 2,888 2.0% ... HZ vaccination ... 24,612 447 1.4%" (p < .001).

In Table 2 (`/pmc-articleset/article/body/sec[3]/table-wrap[2]`), VHA No HZ vaccination (n = 108,597) prints well-visit counts as "0 6572 (59.9)", "1-2 28958 (26.7)", and ">= 3 14567 (13.4)". Table 1 (`/pmc-articleset/article/body/sec[3]/table-wrap[1]`) prints VHA West region as "14943 (1.0)" (n = 136,016) and MarketScan Statins as "63924 (3.0)" (n = 172,790). In addition, Methods define exposure via "product names: Proquad, Varivax, Zostavax, and Shingrix", while the Competing Interests footnote states verbatim: "The authors have declared that no competing interests exist." Controls include Table 3 VHA dementia counts (19,678 plus 3,032 = 22,710), the pooled hazard ratio ("HR = 0.69, 95% CI: 0.66-0.71"), and reference 2 (DOI 10.1093/epirev/mxs007).

## Deterministic Forensic Verification

Contingency checks confirm three margin and percentage impossibilities, and a federal CMS Open Payments cross-check confirms `UNDISCLOSED_FUNDING_OR_COI`. In Table 3 MarketScan All ages, 2,888 + 447 = 3,335 exceeds total 3,230 by 105 events, while 447 / 24,612 = 1.82% instead of 1.4%. In Table 2 VHA unvaccinated well visits, 6,572 + 28,958 + 14,567 = 50,097 omits 58,500 patients from 108,597, while 6,572 / 108,597 = 6.05% instead of 59.9%. In Table 1 VHA region, 14,943 / 136,016 = 10.99% (11.0%) rather than 1.0% (percentages sum to 90.1%); MarketScan Statins prints 3.0% instead of 37.00%. In `chk_cms_morley_merck_coi` (`funding_coi`, `check_mode="cms_open_payments_contradiction"`), canonical 2019 to 2021 CMS Open Payments General Payment data (SHA-256 `701f9d9012e8ac3f...`) for unique Missouri MD NPI `1851302418` (senior author John E. Morley, Saint Louis University School of Medicine) document six Consulting Fee payments from Merck Sharp & Dohme Corporation totaling `$2,875.00` (`$675` on 2019-01-25, `$250` on 2019-04-17, `$250` on 2019-12-06, `$725` on 2020-01-22, `$725` on 2021-01-29 six weeks before manuscript submission, and `$250` on 2021-06-08 during peer review). Proquad, Varivax, and Zostavax are Merck Sharp & Dohme vaccines, yet Merck Sharp & Dohme is omitted from the competing interests declaration. VHA Table 3 totals, all six text hazard ratio intervals, and all 28 checked DOIs reproduce cleanly.

![Mechanism diagram](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

Each table error resolves under a single typographical fix. In Table 3, MarketScan vaccinated age strata sum to 84 + 88 + 170 = 342. Substituting 342 for 447 restores 2,888 + 342 = 3,230, yields 342 / 24,612 = 1.39% (1.4%), and reconciles the chi-square test (p = 1.96e-9 vs p = 0.161 under 447). In Table 2, restoring 65,072 yields 108,597, matches Table 1 (65,072 + 15,699 = 80,771), and produces 59.92%. In Table 1, restoring dropped digits yields 11.0% and 37.0%. For the disclosure contradiction, citing Merck Sharp & Dohme consulting fees received during 2019 to 2021 inside the Competing Interests footnote would resolve the documentary mismatch with federal Open Payments disclosures.

## Falsification Checks & Alternative Explanations

Methods specify unweighted baseline counts after excluding missing demographics, and Tables 1 through 3 include no weighting or missing-category footnotes. IPTW weighting applies only to survival models. Rounding bounds cannot explain 0.42 to 53.85 percentage-point gaps or a 105-event margin excess. For the CMS Open Payments match, NPI Registry verification confirms a unique Missouri MD entry (`1851302418`, Saint Louis University geriatric medicine) matching senior author John E. Morley's Saint Louis University affiliation in the JATS header, and full-text search of `PMC8597989` confirms zero mention of Merck or consulting fees.

## Limitations & Scope of Verdict

This audit checks JATS XML arithmetic, citations, and public CMS Open Payments General Payment records without restricted VHA or MarketScan records or supplementary appendices. The confirmed table defects do not themselves invalidate the IPTW survival models, and the COI contradiction reports strictly the observable mismatch between the published competing interests statement and federal payment disclosures.

License: Audit text CC0-1.0, verification code Apache-2.0, generated under antigravity-batch50.

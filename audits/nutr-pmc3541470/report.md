# Audit Report: nutr-pmc3541470

## Target Work & Canonical Source Anchors

This audit examines An-Wen Chan, Jennifer M. Tetzlaff, Peter C. Gøtzsche, Douglas G. Altman, Howard Mann, Jesse A. Berlin, Kay Dickersin, Asbjørn Hróbjartsson, Kenneth F. Schulz, Wendy R. Parulekar, Karmela Krleža-Jerić, Andreas Laupacis, and David Moher, SPIRIT 2013 explanation and elaboration: guidance for protocols of clinical trials, BMJ 2013;346:e7586 (`DOI: 10.1136/bmj.e7586`, `PMCID: PMC3541470`, accepted `2012-10-04`, published `2013-01-09`, cited 5,687 times in OpenAlex). The guideline details the 33-item SPIRIT 2013 protocol checklist with 7 tables and 53 boxed excerpts drawn from published clinical trial protocols.

Three canonical public sources are SHA-256-pinned in `source_snapshot.json`:

- Target BMJ JATS XML (`pmc_pmc3541470`, `PMC3541470`): SHA-256 `344b5bea1f49dac5e25f62d0700c1c8a8730771b33f40ba5cd36a27e3dd63207`.
- Cited Reference 6 OpenAlex canonical snapshot (`oa_chan_2008`, Chan et al., BMJ 2008;337:a2299, `DOI: 10.1136/bmj.a2299`): SHA-256 `399218e7dc2a74f4419fa24f3403a5ec720aeb3334a8b6b8f2ac45a7d5e5de7d`.
- Cited Reference 9 OpenAlex canonical snapshot (`oa_gotzsche_2007`, Gøtzsche et al., PLoS Med 2007;4:e19, `DOI: 10.1371/journal.pmed.0040019`): SHA-256 `fd57ddac3be8dc897638698970d9d72666714f60556e73532f45568f82ae1f10`.

JATS contributor metadata records no BMJ handling editor (`editors = []`), and the back-matter disclosure explicitly confirms that BMJ deputy editor Trish Groves was a member of the SPIRIT group and took no part in peer review or editorial decisions. In the catalog priority profile, `nutr-pmc3541470` shares co-authors, institutions, or journal venue with prior audited works carrying confirmed findings (`nutr-pmc2020496`, `nutr-pmc2844943`, `appl-pmc8546498`, `psyc-pmc7790395`) and prior clean-verdict records (`ml-pmc8005925`, `ml-pmc11019967`, `nutr-pmc7383595`). Metadata linkages guide inspection priority only and never imply error.

## Audited Claims & Verbatim Quotes

We parsed and checked all 7 tables, all 53 boxed protocol examples, all numerical prose paragraphs, the competing-interests section, the 3 referenced ClinicalTrials.gov identifiers, and all 341 DOI-bearing entries in the 417-item bibliography. Six representative deterministic checks are anchored verbatim in `proof.json`:

- Check 1 (`c1_item14_peps_sfq_grimmer_clean`, XPath `/pmc-articleset/article/body/sec[4]/sec[9]/boxed-text`): `"for this larger sample (N=93), the mean pre-post- treatment difference was 1.79 (pre-treatment mean=13.85, SD=4.21; post-treatment mean=12.06, SD=4.21)."`
- Check 2 (`c2_item21a_dmc_surveys_contingency_clean`, XPath `/pmc-articleset/article/body/sec[8]/sec[1]/sec/p[2]`): `"A DMC was described in 65% (98/150) of cancer trial protocols with time-to-event outcomes in Italy in 2000-5, 327 and in 17% (12/70) of protocols for Danish randomised trials approved in 1994-5."`
- Check 3 (`c3_item21b_interim_surveys_contingency_clean`, XPath `/pmc-articleset/article/body/sec[8]/sec[2]/sec/p[1]`): `"Interim analyses were described in 71% (106/150) of cancer trial protocols with time-to-event outcomes in Italy in 2000-5, 327 and in 19% (13/70) of protocols for Danish randomised trials approved in 1994-5."`
- Check 4 (`c4_item21b_stopping_rules_grim_clean`, XPath `/pmc-articleset/article/body/sec[8]/sec[2]/sec/p[2]`): `"Among 86 protocols for randomised trials with a time-to-event cancer outcome that proposed efficacy interim analyses, all stated the planned timing of the analyses, 91% specified the overall reason to be used for stopping (eg, superiority, futility), and 94% detailed the statistical approach."`
- Check 5 (`c5_item24_rec_irb_contingency_clean`, XPath `/pmc-articleset/article/body/sec[9]/sec[1]/sec/p`): `"Among 767 trials published in leading general medical journals from 1993-95, 37 authors (5%) disclosed that such approval had not been sought for their trials."`
- Check 6 (`c6_ref6_chan2008_citation_forensics_clean`, XPath `//ref[@id='ref6']`): `"6 Chan A-W, Hróbjartsson A, Jørgensen KJ, Gøtzsche PC, Altman DG. Discrepancies in sample size calculations and data analyses reported in randomised trials: comparison of publications with protocols. BMJ 2008 ; 337 : a2299 . 19056791 10.1136/bmj.a2299 PMC2600604"`.

## Deterministic Forensic Verification

All six kernel checks return `REPRODUCED_CLEAN` against the SHA-256-verified BMJ XML and OpenAlex records:

- Check 1 (`verify_grimmer`): At `N = 93` for integer Social Functioning Questionnaire scores, pre-treatment `mean = 13.85` and `SD = 4.21` verify cleanly (`sum = 1288`, `sum_sq = 19466`, `exact_sd = 4.2065`), post-treatment `mean = 12.06` and `SD = 4.21` also verify cleanly (`sum = 1122`, `sum_sq = 15164`, `exact_sd = 4.2061`), and `13.85 - 12.06 = 1.79` holds exactly.
- Check 2 (`verify_contingency`): Both DMC cohort fractions match nearest-integer rounding (`98 / 150 = 65.333%` -> `65%`; `12 / 70 = 17.143%` -> `17%`).
- Check 3 (`verify_contingency`): Both interim-analysis cohort fractions match nearest-integer rounding (`106 / 150 = 70.667%` -> `71%`; `13 / 70 = 18.571%` -> `19%`).
- Check 4 (`verify_grim`): At `N = 86`, `91%` is feasible (`78 / 86 = 90.698%`) and `94%` is likewise feasible (`81 / 86 = 94.186%`).
- Check 5 (`verify_contingency`): `37 / 767 = 4.824%` rounds cleanly to `5%`.
- Check 6 (`verify_citation_forensics`): Reference 6 DOI `10.1136/bmj.a2299` matches all five author surnames (`Chan`, `Hrobjartsson`, `Jorgensen`, `Gotzsche`, `Altman`) and title (`Jaccard = 1.0`).

Beyond the six formal proof checks, every additional quantitative claim checked in `PMC3541470` reproduced cleanly: Item 16a (`14 / 102 = 13.725%` -> `14%`), Item 18a (`47 / 133 = 35.338%` -> `35%`), Item 31b (`33 / 44 = 75.0%`), Table 1 checklist counts (`33` numbered items spanning `51` sub-item rows), Box 9 surgical trial sums (`74 + 8 + 4 + 3 = 89` trials) and mortality risk ratio (`RR = 0.85`, 95% CI `0.63` to `1.14`, geometric midpoint `0.8475`), and both Item 14 sample-size derivations.

![Mechanism diagram](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

To test whether subtle calculation errors appeared inside the Item 14 power-calculation boxes, we recomputed both worked protocol examples from first principles:

- PEPS trial exemplar (Ref 183): Detecting a mean SFQ difference of `2.0` points with `SD = 4.53`, two-sided `alpha = 0.01` (`z = 2.5758`), and `80%` power (`z = 0.8416`) requires `n = 2 * ((2.5758 + 0.8416) * 4.53 / 2)^2 = 119.83`, matching the reported `120` patients per arm. Inflating for `30%` attrition gives `120 / 0.70 = 171.43`, which the original protocol authors rounded to the operational recruitment target `170` per arm (`340` total).
- PROUD trial exemplar (Ref 100): Comparing surgical site infection rates `p1 = 0.12` and `p2 = 0.06` with a one-sided chi-square test at `alpha = 0.025` (`z = 1.9600`) and `80%` power (`z = 0.8416`) yields `n = 355.94` per arm (`2 x 356 = 712` total). Inflating by `5%` for dropout gives `712 / 0.95 = 749.47`, matching `712 + 38 = 750`, with interim analysis at `50%` (`375` patients). Checking the Bauer-Köhne adaptive Fisher combination boundary (`alpha0 = 0.5`, `alpha1 = 0.0102`, `c_alpha = 0.0038`) yields exact overall type I error `0.0102 + 0.0038 * ln(0.5 / 0.0102) = 0.02499`, matching `0.025`.

## Falsification Checks & Alternative Explanations

We evaluated three potential false-positive surfaces specific to reporting guidelines before confirming `REPRODUCED_CLEAN`:

1. Referenced ClinicalTrials.gov identifiers: `PMC3541470` cites three NCT identifiers (`NCT00505778`, `NCT01066572`, and `NCT01143272` in Table 2). Live ClinicalTrials.gov APIv2 lookups confirm these are real external trials quoted solely as illustrative protocol registration examples (for example, Table 2 reproduces the June 2010 registration snapshot of the SacBo trial `NCT01143272` with target sample size `1520` while recruiting; the trial later completed with actual enrollment `477`). Because SPIRIT 2013 is a methodological guideline rather than the results report of those trials, registry-versus-publication divergence checks do not apply.
2. Bibliography DOI sweep: Across 341 DOI-bearing entries in the 417-reference list, 339 resolved in OpenAlex. Two protocol-supplement citations (`ref98` ARISTOTLE `10.1056/NEJMoa1107039` and `ref304` ROC PRIMED `10.1056/NEJMoa1010821`) link legitimately to the NEJM main trial articles hosting those protocols as supplements. Two older Annals of Internal Medicine entries (`ref27` and `ref293`) carry the legacy `10.1059` prefix later migrated to `10.7326`. Zero mismatched or phantom DOIs exist.
3. Funding and competing-interest disclosures: `back/notes[1]` contains full ICMJE disclosures naming Jesse A. Berlin's employment at Janssen Pharmaceutical Companies of Johnson & Johnson, Karmela Krleža-Jerić's former CIHR employment, Wendy R. Parulekar's NCIC Clinical Trials Group affiliation, Trish Groves's recusal as BMJ deputy editor, and GlaxoSmithKline's provision of sample protocols. No undisclosed conflict or erratum was found.

## Limitations & Scope of Verdict

This clean verdict reflects deterministic verification of all quantitative tables, protocol exemplar calculations, empirical survey fractions, checklist item counts, disclosure statements, and resolved bibliography DOIs in `PMC3541470`. It does not re-audit the primary empirical datasets of the 417 cited source studies or protocol exemplars beyond their numerical consistency as quoted inside SPIRIT 2013.

## License & AI-Assistance Disclosure

Audit narrative, proof JSON, source snapshot, and SVG diagram are dedicated to the public domain under `CC0-1.0`. Verification code in `tools/` is licensed under `Apache-2.0`. This audit bundle was prepared with AI assistance (`antigravity-top10`) and verified deterministically against SHA-256-pinned NCBI PMC XML and OpenAlex records with RFC 3161 cryptographic timestamping.

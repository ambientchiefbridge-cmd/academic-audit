# Computational audit of PMC8196355 (JMIR Mental Health)

## Target Work & Canonical Source Anchors

This audit examines the observational study "Problematic Social Media Use in Sexual and Gender Minority Young Adults: Observational Study" published in JMIR Mental Health (DOI `10.2196/23688`, PMCID `PMC8196355`, received August 19, 2020, accepted December 18, 2020, and published May 28, 2021 after a 121-day review turnaround; Handling Editor `John Torous`). All six authors are affiliated with US institutions: Stanford University (`ROR 00f54p054`), the University of California, San Francisco (`ROR 043mz5j54`), and HopeLab (`ROR 04e9vwv03`). All three canonical NCBI PubMed Central JATS XML files (`PMC8196355_fullText.xml`, pre-submission comparator `PMC7305557_fullText.xml`, and concurrent comparator `PMC8895280_fullText.xml`) are pinned by SHA-256 in `source_snapshot.json`.

## Audited Claims & Verbatim Quotes

Three canonical JMIR Publications XML records sharing co-author Judith J. Prochaska (`ORCID 0000-0001-7925-326X`, Stanford University) were cross-checked verbatim:

1. Target work `PMC8196355` (received `2020-08-19`, published `2021-05-28`): studies problematic social media use among `N = 302` sexual and gender minority (`SGM`) young adults who were regular social media users enrolled in Facebook smoking-cessation interventions (`"Facebook"` appears 32 times across the article). Under Conflicts of Interest, the article states verbatim: "Conflicts of Interest: None declared."
2. Pre-submission comparator `PMC7305557` (published `2020-06-05` in Journal of Medical Internet Research, two months before `PMC8196355` was submitted): states verbatim under Conflicts of Interest that "JP has provided consultation to pharmaceutical and technology companies that make medications and other treatments for quitting smoking and has received funding from Facebook for planning evaluation of a mobile health intervention. JP and CP have served as expert witnesses in lawsuits against tobacco companies."
3. Concurrent comparator `PMC8895280` (submitted `2021-03-12` in Journal of Medical Internet Research while `PMC8196355` was in production prior to `2021-05-28` publication): repeats verbatim that "JJP has provided consultation to pharmaceutical and technology companies that make medications and other treatments for quitting smoking and has received funding from Facebook for planning evaluation of a mobile health intervention. JJP has also served as an expert witness in lawsuits against tobacco companies."

## Deterministic Forensic Verification

Running `tools/forensics/funding_and_coi.py::verify_undisclosed_coi` in `cross_paper_orcid_coi_contradiction` mode against both bracketed JMIR comparators confirms `UNDISCLOSED_FUNDING_OR_COI` across both checks:

- Check 1 (`chk-pre-submission-facebook-coi-omission`) verifies that `PMC8196355` contains the anchored declaration "Conflicts of Interest: None declared.", that exact `ORCID 0000-0001-7925-326X` appears in `<contrib contrib-type="author">` of both `PMC8196355` and `PMC7305557`, and that `PMC7305557` contains the verbatim Facebook funding and pharmaceutical/technology company consultation disclosure.
- Check 2 (`chk-concurrent-publication-facebook-coi-omission`) verifies the same exact ORCID match (`0000-0001-7925-326X`) and verbatim disclosure in `PMC8895280`, confirming continuity of those commercial and litigation disclosures across the entire submission, peer-review, and publication window of `PMC8196355`.

![Temporally bracketed JMIR ORCID COI timeline for PMC8196355](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

Temporal bracketing (`2020-06-05` -> `2020-08-19 / 2021-05-28` -> `2021-03-12 / 2022-02-17`) eliminates the possibility that the Facebook funding, smoking-cessation pharmaceutical and technology consulting, or tobacco-litigation expert-witness roles began after `PMC8196355` was submitted or ended before ICMJE 36-month lookback windows expired. Because `PMC8196355` directly evaluates problematic social media use in a sample of sexual and gender minority young adults enrolled in Facebook-delivered smoking-cessation interventions, both the social-media platform (`Facebook`) and the smoking-cessation industry domain directly intersect the study population, platform context, and behavioral outcomes analyzed in the manuscript.

Moreover, all three manuscripts were published by the same publisher (JMIR Publications) under uniform ICMJE competing-interest rules. Disclosing those relationships in `PMC7305557` (June 2020) and `PMC8895280` (submitted March 2021), as well as in earlier and later JMIR and BMJ Tobacco Control articles (`PMC6898890`, `PMC6996731`, `PMC13696088`), while printing "Conflicts of Interest: None declared." in `PMC8196355` creates a verifiable documentary contradiction across canonical XML records.

## Falsification Checks & Alternative Explanations

Three alternative explanations were evaluated against the canonical XML before confirming the verdict:

1. Outdated disclosure window: Because `PMC7305557` (published June 5, 2020) predates submission of `PMC8196355` (August 19, 2020) by 75 days and `PMC8895280` (submitted March 12, 2021) predates final publication of `PMC8196355` (May 28, 2021), the relationships fell squarely inside standard 36-month ICMJE disclosure windows.
2. Topical non-relevance ("unrelated to this project"): Both comparator JMIR disclosures explicitly included the prefix "Unrelated to this project" when reporting Facebook funding and smoking-cessation industry consulting; here, `PMC8196355` explicitly studies problematic social media use among participants recruited into Facebook smoking-cessation trials, making the platform and domain overlap directly relevant.
3. Author disambiguation error: Matching relies strictly on the canonical `<contrib-id contrib-id-type="orcid">` URI `0000-0001-7925-326X` across all three JATS XML documents, ruling out name-collision artifacts.

## Limitations & Scope of Verdict

This audit evaluates documentary consistency of competing-interest disclosures across canonical PMC JATS XML records and does not assess the underlying observational survey data (`N = 302`) or allege personal intent. Authors or journal editors may submit a published JMIR corrigendum or supplemental disclosure context via a `[REBUTTAL]` pull request verified by `tools/verify_rebuttal.py`.

## License & AI-Assistance Disclosure

This audit record, structured `proof.json`, and SVG diagram are dedicated to the public domain under CC0-1.0. Verification kernel code and CLI tools are licensed under Apache-2.0. Screening and drafting were assisted by an autonomous coding agent, and all quote anchors and cross-XML ORCID matches were verified deterministically by `tools/verify_audit.py`.

# Audit Report: Addressing threats to validity in large dataset research.

- Work ID: `clin-pmc13726918`
- Track: `clinical-trials`
- DOI: `10.1371/journal.pmed.1005282`
- PMCID: `PMC13726918`
- Journal: PLoS medicine

## Target Work & Canonical Source Anchors

This audit examines *Addressing threats to validity in large dataset research* by Wonsuk Yoo and John P. A. Ioannidis, published in *PLOS Medicine* (`23(11):e1005282`, epub `2026-11-02`, DOI `10.1371/journal.pmed.1005282`, PMCID `PMC13726918`, PMID `42970497`). The paper is an 18-page Guidelines and Guidance article containing 0 tables (`table-wrap` count 0), 7 simulation figures (`Fig 1` through `Fig 7`), 80 numbered bibliography entries (61 with explicit DOIs and 19 without DOIs), and no registered clinical trial identifiers (`nct_ids: []`), deposited empirical datasets, or linked code repositories. Canonical JATS XML states that the authors received no specific funding and declared no competing interests, with an editorial note dedicating the manuscript to Wonsuk Yoo, who died in September 2026 before final submission.

Canonical source anchors pinned in `source_snapshot.json` are:

- `pmc_pmc13726918` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13726918&retmode=xml` (SHA-256: `e73c71c3f2607e2f7b7437ace15c37ae386327e1f515aa24e9abc6312b189c55`)
- `cr_43_statmed2012_lyles` (`public_url_blob`): Crossref 2012 ISSN `0277-6715` (*Statistics in Medicine*) query for author `Lyles` (SHA-256: `836734a7ee3eab92bed39a6dba81d8822e3eedf2a4f87f01ea7e2e3b9c2c7799`)
- `epmc_43_title` (`public_url_blob`): EuropePMC `TITLE:"A detailed evaluation of adjustment methods for misclassification"` query (SHA-256: `b9ff8fc3606df22881c621367545be71e2f9be423926e1bad3581d4c4652022d`)
- `epmc_43_auth` (`public_url_blob`): EuropePMC `AUTH:"Lyles RH" AND AUTH:"Kupper LL"` query (SHA-256: `d0559e202b6b70b3b5de7916074d262921994c7cff2f0fc940e543669aa5a890`)
- `cr_44_ije2012_cohort` (`public_url_blob`): Crossref 2012 ISSN `0300-5771` (*International Journal of Epidemiology*) title query for `Making the most of cohort data Harmonization and data integration` (SHA-256: `8da5783015ae27f280b036eb1f2ef514eceaf35a89842b3ce9394ea90f0d7679`)
- `epmc_44_title` (`public_url_blob`): EuropePMC `TITLE:"Making the most of cohort data"` query (SHA-256: `57b5aaae9d3c7d58d076470f026b61832f251467289a3fcfc90c7a64c0ff4294`)
- `epmc_44_ije_v41i5` (`public_url_blob`): EuropePMC `JOURNAL:"Int J Epidemiol" AND PUB_YEAR:2012 AND VOLUME:41 AND ISSUE:5` query (SHA-256: `e2112c9e7de03d3e10d16cc2c1e96b6efcbb643cdf78acc53643b6fc43fb1f87`)
- `oa_ref16` (`openalex_canonical_json`): OpenAlex immutable snapshot for DOI `10.1093/ije/dyw075` (SHA-256: `c87f35c98a862cf514bc92a1d5f1708686fb9f40e7b92ace6881d3553257cf82`)

## Audited Claims & Verbatim Quotes

Two DOI-less citations in Section 3 (*Harmonization and measurement error*, XML `sec005`) are used to support claims about differential measurement error across sites and measurement dilution from data harmonization:

- Reference 43 in `.//ref-list` (extracted via `desk.py quote`): `"2013 ; 10 ( 1 ). doi: 10.1186/1742-7622-10-12 PMC4175511 24257327 43 Lyles RH , Kupper LL . A detailed evaluation of adjustment methods for misclassification . Stat Med . 2012 ; 31 ( 19 ): 2194 - 210 . 44 Elliott P , Vazquez A . Making the most of"`
- In-text claim citing `[43]` in `.//sec[@id='sec005']`: `"systematically under-reporting symptoms or using a different laboratory assay—producing biased results whose direction and magnitude differ by site [ 43 ]. The direction and magnitude of bias may be possible to estimate or approximate (if"`
- Reference 44 in `.//ref-list`: `"for misclassification . Stat Med . 2012 ; 31 ( 19 ): 2194 - 210 . 44 Elliott P , Vazquez A . Making the most of cohort data: Harmonization and data integration . Int J Epidemiol . 2012 ; 41 ( 5 ): 1249 - 56 . 45 Carroll"`
- In-text claim citing `[44]` in `.//sec[@id='sec005']`: `"inclusiveness. Analysts often treat the harmonized variable as perfectly comparable across sites, ignoring that the underlying data quality differs. This can dilute or obscure true associations [ 44 ]. Analytically, these problems require"`

Three control anchors were also extracted verbatim: the abstract summary (`"We dissect here 4 major types of validity threats: (1) P -value inflation and trivial effects; (2) residual and differential confounding across"`), Reference 16 (`"16 Fortier I , Raina P , Van den Heuvel ER , Griffith LE , Craig C , Saliba M , et al . Maelstrom Research guidelines for rigorous retrospective data harmonization . Int J Epidemiol . 2017 ; 46 ( 1 ): 103 - 5 . doi: 10.1093/ije/dyw075 27272186 PMC5407152"`), and the header competing-interests and publication-date block (`"The authors declare that no competing interests exist. † Deceased. * E-mail: jioannid@stanford.edu 2 11 2026 11 2026 23 11 524592 e1005282 02 11"`).

## Deterministic Forensic Verification

All five deterministic checks in `proof.json` executed through the forensic kernel:

1. `ref43_doiless_phantom` (`llm_and_reference_forensics`, mode `doiless_phantom_reference`, verdict `PHANTOM_OR_MISMATCHED_CITATION`): Evaluated 11 candidate records from Crossref (`cr_43_statmed2012_lyles`, 2 items) and EuropePMC (`epmc_43_title` hitCount 0; `epmc_43_auth` 9 items). Zero candidates matched the claimed 2012 *Stat Med* paper (`verified_match: null`). The closest candidate is Lyles & Kupper (1997), *"A detailed evaluation of adjustment methods for multiplicative measurement error in linear regression with applications in occupational epidemiology"*, *Biometrics* 53(3):1008–1025 (DOI `10.2307/2533560`), yielding a title Jaccard of `0.3077`.
2. `ref44_doiless_phantom` (`llm_and_reference_forensics`, mode `doiless_phantom_reference`, verdict `PHANTOM_OR_MISMATCHED_CITATION`): Evaluated 46 candidate records from Crossref (`cr_44_ije2012_cohort`, 10 items) and EuropePMC (`epmc_44_title` hitCount 0; `epmc_44_ije_v41i5`, all 36 articles in *Int J Epidemiol* 2012;41(5)). Zero candidates matched either the claimed title or the claimed `(Elliott, Vazquez)` author pair (`verified_match: null`, best title Jaccard `0.1538`, surname overlap `0`).
3. `llm_prompt_residue_scan` (`llm_and_reference_forensics`, mode `llm_prompt_residue`, verdict `REPRODUCED_CLEAN`): Full-text scan of the canonical JATS XML found 0 unquoted conversational AI prompt or refusal phrases.
4. `ref16_doi_citation_verification` (`citation_forensics`, verdict `REPRODUCED_CLEAN`): Reference 16's explicit DOI `10.1093/ije/dyw075` resolved in OpenAlex (`oa_ref16`) to Fortier, Raina, and co-authors with title Jaccard `1.0`.
5. `editorial_review_timeline_check` (`editorial_and_cartel_forensics`, mode `review_timeline_impossibility`, verdict `REPRODUCED_CLEAN`): Verified epub publication date `2026-11-02` with zero date inversions (`received_date` and `accepted_date` are omitted from the JATS header).

Outside `proof.json`, batch screening of all remaining 78 references found that all 55 PMID-linked references matched PubMed `esummary` titles and authors with zero retraction flags, all 6 non-PMID DOI references resolved cleanly in Crossref, and the other 17 DOI-less citations corresponded to real books, journal articles, or arXiv preprints (with minor bibliographic typos such as omitting co-author Stefanski in Ref 47 and spelling Bollen as `Bolen` in Ref 48). Analytical checks on the conceptual simulations in `Fig 1A` (two-sample t-test at Cohen's $d = 0.15$) and `Fig 7B` ($\beta = 0.80$, sensitivity $0.60$, specificity $0.70$, theoretical attenuated slope $0.2424$ at $P(A=1)=0.5$) matched the plotted curves, though `Fig 7A`'s caption specifies $\beta=2.05$ while the plotted dashed line sits at $2.0$, and `Fig 2`'s legend calls a vertical dashed threshold line horizontal.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Both phantom citations exhibit bibliography-blending artifacts rather than simple typographical slips. For Reference 43, a real 1997 *Biometrics* paper by Lyles and Kupper shares the first seven words of the title (*"A detailed evaluation of adjustment methods for..."*), while its subject (*multiplicative measurement error in linear regression* vs. *misclassification*), journal (*Biometrics* vs. *Stat Med*), year (`1997` vs. `2012`), volume/issue (`53(3)` vs. `31(19)`), and pages (`1008–25` vs. `2194–210`) are entirely incompatible. Under the `doiless_phantom_reference` decision rule (`min_title_jaccard = 0.55`, or relaxed `0.25` when `abs(year - claimed_year) <= 1`), the 15-year gap (`1997` vs. `2012`) and divergent topic confirm that Reference 43 cannot be a minor typo for the 1997 *Biometrics* paper. For Reference 44, the cited bibliographic slot `Int J Epidemiol 2012;41(5):1249–56` overlaps two real articles in that exact issue (`1248–1255` by Thygesen and Hvidt on the Danish religious societies health study, and `1256–1264` by Egger et al. on IeDEA). Reproducing a clean match for either citation would require an indexed record matching the claimed title (`Jaccard >= 0.55`) and at least one claimed surname, or matching `Jaccard >= 0.25` within `+-1` year; no record meets either bound.

## Falsification Checks & Alternative Explanations

Adversarial falsification queries ruled out benign indexing gaps, year typos, and alternative journal issues:

- **Reference 43 issue and author sweeps**: PubMed confirms that *Statistics in Medicine* volume 31, issue 19 (2012) contains 9 articles spanning pages `2027–2150`, never reaching page `2194`. Issue 20 (pages `2151–2274`) assigns pages `2179–2195` to Kirkham & Riley and `2196–2208` to Ghosh & Song. Across all 9 PubMed-indexed papers co-authored by `Lyles RH` and `Kupper LL` (1995–2015) and all 13 `Stat Med` papers by `Lyles RH` (2010–2015), none was published in 2012 on misclassification (the 2012 papers address pooled-exposure regression in issue 22, pages `2461–2497`, and Lyles's 2010 *Stat Med* misclassification paper is `29(22):2297–2309` with no Kupper co-authorship).
- **Reference 44 issue and author sweeps**: EuropePMC and PubMed list all 36 articles in *International Journal of Epidemiology* `2012;41(5)`, with pages `1241–1264` completely occupied by Hundrup et al. (`1241–1247`), Thygesen & Hvidt (`1248–1255`), and Egger et al. (`1256–1264`). PubMed exact-title queries for `"Making the most of cohort data"[Title]` and `"adjustment methods for misclassification"[Title]` returned `0` hits each. Searches for `Elliott[Author] AND Vazquez[Author]` returned 4 unrelated 2025–2026 articles (three in *Journal of Economic Entomology* and one miRNA review), and `Elliott P[Author]` in *Int J Epidemiol* (2010–2015) returned only two unrelated papers (`23129720` in `2012;41(6):1737–1749` and `25324151` in `2015;44(4):1442–1449`).

## Limitations & Scope of Verdict

This audit is bounded to the canonical JATS XML of `PMC13726918`, the rendered figure images (`g001.webp`–`g007.webp`), and bibliographic metadata in OpenAlex, Crossref, EuropePMC, and PubMed. Because the article is a methodological guidance paper without raw empirical datasets, clinical trial registrations, or deposited simulation scripts (`nct_ids: []`, `table_count: 0`), simulation figures could only be verified analytically against their stated parameters rather than re-executed from author code, and peer-review turnaround times could not be evaluated because submission and acceptance dates are absent from the JATS metadata. The `PHANTOM_OR_MISMATCHED_CITATION` findings establish strictly that References 43 and 44 do not correspond to any indexed publication in Crossref, EuropePMC, or PubMed; they carry no inference regarding author intent or editorial workflow.

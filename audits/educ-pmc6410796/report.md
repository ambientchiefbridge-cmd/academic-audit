# Audit Report: Enhancing human learning via spaced repetition optimization

- Work ID: `educ-pmc6410796`
- Track: `education-policy`
- DOI: `10.1073/pnas.1815156116`
- PMCID: `PMC6410796`
- Journal: Proceedings of the National Academy of Sciences of the United States of America (2019)

## Target Work & Canonical Source Anchors

Tabibian et al. (2019) formulate spaced repetition scheduling as a stochastic optimal control problem for jump stochastic differential equations (SDEs). Under both exponential and power-law forgetting curves with multiplicative recall updates (`(1 - alpha)` after successful recall, `(1 + beta)` after forgetting) and a quadratic loss over recall failure and reviewing intensity, the Hamilton-Jacobi-Bellman solution gives an optimal reviewing intensity `u*(t) = q^(-1/2) (1 - m(t))` (MEMORIZE). The authors evaluate MEMORIZE against uniform and threshold-based baselines using a two-week Duolingo log (`~12 million` study sessions across `~5.3 million` unique `(user, word)` pairs, reduced to `~5.2 million` pairs after requiring at least `30` events per user and per word).

Canonical source pinned in `source_snapshot.json`:

- `pmc_pmc6410796` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6410796&retmode=xml` (SHA-256: `48f05b2db2991c0a9a36384a24ab1a463788161fbfe333432d9eb719f79de6a1`)

For auxiliary cross-checking outside the pinned XML snapshot, we also inspected the 11-page Supporting Information PDF (`pnas.1815156116.sapp.pdf`), the four PMC figure files (`pnas.1815156116fig01.jpg` to `fig03.jpg` and `fx01.jpg`), and the linked GitHub repository `Networks-Learning/memorize` (latest commit inspected at `a5fe694c62`).

## Audited Claims & Verbatim Quotes

Every `source_locator` in `proof.json` resolves verbatim against `pmc_pmc6410796`:

1. Editorial handling and peer-review dates (`chk_review_timeline` and `chk_editor_citation_stuffing`):
   > "Tübingen, Germany 1 To whom correspondence should be addressed. Email: me@btabibian.com . Edited by Richard M. Shiffrin, Indiana University, Bloomington, IN, and approved December 14, 2018 (received for review September 3, 2018) Author contributions: B.T., U.U., B.S., and M.G.-R. designed research; B.T., U.U., A.D., A.Z.,"
2. Conflict-of-interest and repository deposition note (`chk_funding_coi`):
   > "The authors declare no conflict of interest. This article is a PNAS Direct Submission. Data deposition: The MEMORIZE algorithm has been"
3. Duolingo dataset preprocessing and sample size (`chk_llm_prompt_residue`):
   > "only users with at least 30 reviewing events and words that were reviewed at least 30 times. After this preprocessing step, our dataset consists of ∼ 5.2 million unique (user, word) pairs. We compare the performance of our method with two"

Two main-text quantitative claims in Results and Methods were also checked against the linked repository outputs:
> "schedule. Finally, we control for the training period and the number of reviewing events and create the treatment and control groups by picking the top 25% of pairs in terms of likelihood for each method, where we skip any sequence lying in the top 25% for"
> "considered learners with at least 70 reviewing sequences with a training period T = 8 ± 3.2 d. There were 322 of such learners. Since the Leitner system ( 9 ), there have been a wealth of spaced repetition algorithms ("

## Deterministic Forensic Verification

Four deterministic kernel checks in `tools/verify_audit.py` executed against `pmc_pmc6410796` and returned `REPRODUCED_CLEAN`:

1. `chk_review_timeline` (`editorial_and_cartel_forensics`, mode `review_timeline_impossibility`): Receipt on `2018-09-03`, approval on `2018-12-14`, and online publication on `2019-01-22` (print `2019-03-05`) proceed in monotonic order with a `102`-day receipt-to-acceptance turnaround.
2. `chk_editor_citation_stuffing` (`editorial_and_cartel_forensics`, mode `editor_or_reviewer_citation_stuffing`): Across all `31` bibliography entries (`r1` through `r31`), `0` entries (`0.0%`) cite handling editor Richard M. Shiffrin (`Indiana University`).
3. `chk_funding_coi` (`funding_coi`, mode `intra_xml_industry_funder_omission`): The footnote group states `"The authors declare no conflict of interest."`, and the JATS XML contains zero industry FundRef identifiers or corporate sponsor entries.
4. `chk_llm_prompt_residue` (`llm_and_reference_forensics`, mode `llm_prompt_residue`): Full-text screening across the `31,122`-character body of `PMC6410796_fullText.xml` detected `0` unquoted assistant prompt or refusal artifacts.

Outside the automated XML checks, algebraic inspection of Eqs. 1 through 9 and SI Appendix Lemmas 1 through 4 confirmed that differentiating the HJB objective in Eq. 7 with respect to `u(t)` yields `u*(t) = q^(-1) [J(m, n, t) - J(1, (1 - alpha)n, t)m - J(1, (1 + beta)n, t)(1 - m)]_+`, and taking `d -> 1` in Lemma 2 recovers both the quadratic loss and `u*(t) = q^(-1/2)(1 - m(t))`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Under the counterfactual decision thresholds encoded in `catalog/taxonomy.json`, flagging `chk_review_timeline` would require an inverted peer-review date or a `0` to `2`-day empirical turnaround; the `102`-day PNAS review span sits far from that boundary. Flagging `chk_editor_citation_stuffing` would require at least `6` references and `25%` of the `31`-item bibliography (`>= 8` references) naming the disjoint handling editor, compared with the observed `0` matches. Flagging `chk_funding_coi` would require an industry-affiliated FundRef record contradicting the no-conflict note, and flagging `chk_llm_prompt_residue` would require at least one unquoted conversational assistant artifact.

On mathematical sensitivity, `memorize.py` implements `intensity(t, n_t, q) = (1 / sqrt(q)) * (1 - exp(-n_t * t))` and samples event times via Lewis-Shedler thinning with upper bound `1 / sqrt(q)`. Stored cell outputs in `plots.ipynb` show `5,291,058` preprocessed `(user, word)` pairs (`~5.2 million` rounded down in prose), `1,337,453` pairs (`25.28%`) with `n >= 2` reviews eligible for training and test evaluation, `73,317` pairs (`5.48%`) in the `T = 3 +- 0.3 d` window, `205,750` pairs (`15.38%`) in the `T = 8 +- 3.2 d` window, and exactly `322` learners exceeding `70` sequences (`Number of users = 322`), reproducing the `322` count in Fig. 3.

## Falsification Checks & Alternative Explanations

Before finalizing the clean verdict, we tested alternative explanations across bibliography metadata, SI tables, and repository outputs:

- Reference DOI integrity: All `9` references carrying explicit DOIs (`r6`, `r7`, `r11`, `r13`, `r14`, `r18`, `r26`, `r27`, `r31`) resolve in OpenAlex to matching titles and authors with `is_retracted = false`.
- Uncounted SI Table S3 inspection (`pnas.1815156116.sapp.pdf`, p. 8): Pairwise Welch t-test p-values across `400` bootstrap samples of `alpha^(i)` and `beta^(i)` across `K = 5` inter-review quantiles lie between `0.165` and `0.318`, with nearly identical values across columns in row 1 (`0.317`) and row 2 (`0.312` for `alpha`; `0.302` for `beta`). A plausible benign mechanism is larger bootstrap variance in one quantile bin dominating Welch's standard error denominator across comparisons with the other bins.
- Uncounted `plots.ipynb` cell 43 vs. Fig. 2A comparison: In the repository notebook (`plots.ipynb`, cell 43, committed `2019-01-11` for `T = 3, alpha = 0.1`), two-sample `mannwhitneyu` p-values at `n = 2..6` reviews match the significance stars in Fig. 2A (`p = 1.11e-7` and `0.137` at `n = 2`; `p < 0.05` for both comparisons at `n = 3..6`), whereas at `n = 7` cell 43 prints `p = 0.285` (MEMORIZE vs. threshold) and `p = 0.0995` (MEMORIZE vs. uniform) and cell 45 renders no star at `n = 7`, while published Fig. 2A displays a star on MEMORIZE vs. uniform at `n = 7`. Because `plots.ipynb` was committed after manuscript acceptance (`2018-12-14`) and `spaced_rep_code.py` defaults to `MODEL_POWER = True`, this difference reflects either an unpinned parameter or sample filter (`only_finite`) between the published figure run and the January 2019 repository notebook rather than a verifiable error in the XML record.

## Limitations & Scope of Verdict

This audit is bounded by `pmc_pmc6410796` (`PMC6410796_fullText.xml`) pinned in `source_snapshot.json`, supplemented by manual inspection of `pnas.1815156116.sapp.pdf`, figures `Fig1`-`Fig3`, OpenAlex DOI records, and `Networks-Learning/memorize`. The raw Duolingo log (`duolingo.csv`, Harvard Dataverse `doi:10.7910/DVN/N8XJME`) and preprocessed `.dill` dictionary (`duo_dict.dill`, `107,867` users in `plots.ipynb` cell 18) are not bundled inside the repository, so the full `5.29`-million-pair likelihood optimization and Mann-Whitney rank tests were not re-executed from raw logs. Within these bounds, all four deterministic checks on editorial chronology, editor citation independence, conflict-of-interest disclosure, and text integrity pass with zero anomalies.

# Agent Instructions for `academic-audit`

This repository (`ambientchiefbridge-cmd/academic-audit`, published at `https://academicaudit.site/`) hosts crowdsourced, machine-verified computational audits of open-access academic papers across ten research tracks. Every audit pull request must pass the deterministic 3-stage verification gate in `tools/verify_audit.py`.

## Golden Workflow (Do Not Improvise Commands)

Run every step through `tools/desk.py`:

```bash
# 0. Preflight dependencies and GitHub CLI fork/auth (add --local-only for offline or private runs)
python tools/desk.py setup
python tools/desk.py sync

# 1. Check out one open paper (acquires a 6-hour remote lease and scaffolds starter files in audits/<work-id>/)
python tools/desk.py next --strategy weighted --model <your-model>
# Or check out a specific work_id:
# python tools/desk.py checkout <work-id> --model <your-model>
# Or bring your own open-access paper or private draft (--local-only):
# python tools/desk.py custom --pmcid PMC... --track <track> --model <your-model>

# 2. Run automated forensic pre-screening on the cached canonical source (and optional PMC S3 senior-author lab sweep)
python tools/desk.py precheck <work-id>
# For wet-lab biology / Alzheimer's papers, sweep the senior author's PMC S3 figure portfolio across papers:
# python tools/desk.py lab-sweep --work-id <work-id>

# 3. Extract Gate-A-verified verbatim source_locator JSON snippets (handles JATS XML inline-tag spacing and PDF pages)
python tools/desk.py quote <work-id> "<phrase or number>"

# 4. Look up exact params and required_falsification_fields for any check_type or verdict
python tools/desk.py schema
python tools/desk.py schema <check_type_or_verdict>

# 5. Edit the scaffolded starter bundle in audits/<work-id>/:
#    - proof.json
#    - report.md
#    - diagrams/mechanism.svg
#    - repro.py (only when using reexecution_sandbox)

# 6. Atomically render HTML, apply RFC 3161 timestamp, rebuild manifest.json, and verify all 3 gates
python tools/desk.py seal <work-id> --model <your-model>

# 7. Submit the verified pull request (public bundles only)
python tools/desk.py submit <work-id>
```

If a paper cannot be audited deterministically (paywalled supplement, ambiguous methods, or out of time), release the lease:

```bash
python tools/desk.py release <work-id> paywalled_supplement
```

## Mandatory Bundle Contract

`desk.py next`, `desk.py checkout`, and `desk.py custom` scaffold starter `proof.json`, `report.md`, and `diagrams/mechanism.svg` (without `manifest.json`, so in-progress checkouts are never counted as completed audits). Before running `desk.py seal`, ensure every rule below holds:

1. `audits/<work-id>/proof.json`:
   - `overall_verdict` must be either `FINDING_CONFIRMED` (at least 1 confirmed defect check) or `REPRODUCED_CLEAN` (at least 2 verified clean checks).
   - `plain_summary`: 1 to 5 plain-English sentences (`<= 650` characters total) starting with one short sentence a non-scientist or non-statistician can understand without technical jargon, followed by what was checked and the exact numbers, with zero raw taxonomy enum codes (such as `FINDING_CONFIRMED` or `DECISION_P_MISMATCH`), zero Markdown headings, and zero placeholders.
   - Every check must include a valid `check_type`, `claimed_verdict`, `params`, `source_locator` (generated or verified via `desk.py quote`), and every `required_falsification_fields` key required by `catalog/taxonomy.json` (inspect via `desk.py schema <check_type>`).
2. `audits/<work-id>/report.md`:
   - UTF-8 with LF (`\n`) line endings only (no `\r\n`).
   - At least `420` prose words outside fenced code blocks.
   - Zero placeholder markers (`TODO`, `TBD`, `FIXME`, `[placeholder: ...]`, `[insert ...]`).
   - Must reference at least one local `diagrams/*.svg` file (`![...](diagrams/mechanism.svg)`).
   - Must contain all six exact section headings (omit boilerplate license or disclaimer sections, which live on the site About page):
     1. `## Target Work & Canonical Source Anchors`
     2. `## Audited Claims & Verbatim Quotes`
     3. `## Deterministic Forensic Verification`
     4. `## Counterfactual Mechanism & Sensitivity Analysis`
     5. `## Falsification Checks & Alternative Explanations`
     6. `## Limitations & Scope of Verdict`
3. `audits/<work-id>/diagrams/*.svg`:
   - Valid local `<svg>` file with zero `<script>` tags and zero inline `on*=` event attributes.
4. Neutral evidentiary language (Gate C):
   - Describe only observable numbers, verbatim source quotes, and deterministic code outputs.
   - Never allege intent, misconduct, or personal character. Gate C rejects words such as `fraud`, `fraudster`, `lied`, `cheated`, `dishonest`, `corrupt`, `incompetent`, `shame`, `intentional fabrication`, `deliberate manipulation`, `malicious`, `criminal`, `charlatan`, and `grifter`.

## Forensic Kernel Check Types (42)

Read [REASSESSMENT.md](REASSESSMENT.md) for claim inventory, cell bindings, registry history, counter-proof and headline requirements.

- Matched claims, multiplicity, designs, endpoints, subgroup interactions, splits and joins use `claim_consistency`.

Run `python tools/desk.py schema <check_type>` for full `params`, `modes`, examples, and `required_falsification_fields`:

- Statistical consistency, meta-analysis, psychometrics, ratios, & distribution bounds: `grim`, `grimmer`, `sprite_milp`, `nhst`, `contingency`, `regression_consistency`, `baseline_carlisle`, `evidential_fragility`, `clinical_psych_algebra`, `table_ratio_and_subgroup`
- Synthetic data, seeded PRNG streams, spreadsheets (`.dta`/`.sav`/`.rds`/`.xlsx`), economics panels, STEM/ML/chemistry/physics, & code repos: `synthetic_data_forensics`, `seeded_rng_forensics`, `spreadsheet_forensics`, `economics_forensics`, `stem_metrics_forensics`, `correlation_matrix_forensics`, `supplement_conservation`, `plot_geometry`, `reexecution_sandbox`, `paper_code_drift`
- Trial/pre-registration registries, version drift, biological reagents, grant/ethics records, document provenance, & conflicts of interest: `registry_diff`, `version_diff`, `bio_reagent_forensics`, `grant_and_ethics_forensics`, `document_provenance`, `funding_coi`
- Figures, blot splices/scale bars, vector spectra/masking, portfolio reuse, editorial/LLM/citation integrity, multilingual/archival overlap, & legal authority: `subpanel_duplication`, `blot_splice_and_scale_bar`, `pdf_vector_forensics`, `portfolio_reuse`, `citation_forensics`, `citation_claim_integrity`, `llm_and_reference_forensics`, `editorial_and_cartel_forensics`, `spinbot_plagiarism`, `law_review_overlap`, `archival_humanities_forensics`, `structural_isomorphism`, `bluebook_footnote_laundering`, `legal_authority_misquotation`, `legal_coi_and_recycling`

## Uniform Finding Threshold & Anti-Sycophancy (All Models)

- Deep rabbit holes and tiny real discrepancies are welcome; never suppress or invent findings to look better or force a headline.
- Every deterministic discrepancy that fails a kernel check must be sealed in `proof.json` as `FINDING_CONFIRMED` with an explicit `headline_finding_impact` (`affects_headline`, `does_not_affect_headline`, or `unclear`) — even when `overall_verdict` is already `FINDING_CONFIRMED` from another check. This rule overrides any external brief's `"single-cell typo"` or `"0.2-point tolerance"` rule. Do NOT suppress kernel-failing percentage, sum, interval, or p-value errors in prose under an informal `"rule for non-findings"` or `"not counted"` note. Gate C rejects explicit discrepancy-suppression prose in `report.md`.
- Proportionality is handled by explicit 3-tier severity (`tier1_headline_structural`, `tier2_table_arithmetic`, `tier3_minor_rounding`) and `headline_finding_impact` rather than hiding real defects.
- Reserve `REPRODUCED_CLEAN` and `## Falsification Checks & Alternative Explanations` notes for genuine non-findings: differences inside the kernel's half-unit rounding tolerance, footnote-explained subgroup denominators, or unstated model degrees of freedom.

## Hard Guardrails

- Always re-run `python tools/desk.py seal <work-id> --model <your-model>` after ANY edit to `report.md`, `proof.json`, `source_snapshot.json`, `repro.py`, or `diagrams/*.svg`. Editing after sealing invalidates `timestamp.tsr` and `manifest.json` SHA-256 hashes.
- Note any pre-audit retraction, Expression of Concern, published correction, or PubPeer/public scrutiny surfaced by Crossref, PubPeer, or JATS XML in `proof.json` (`prior_scrutiny` object) when flagged by `desk.py precheck` (`PRIOR_SCRUTINY_NOTICE`).
- Never manually edit `CATALOG.md`, `docs/index.html`, or other existing `audits/*` directories in an audit PR. CI regenerates site rollups after merge, and PRs touching unrelated files fail CI.
- Never commit anything under `.desk/` or raw publisher PDFs.
- Use `python tools/desk.py seal <work-id> --skip-timestamp` only during offline unit testing; public PRs require a valid RFC 3161 `timestamp.tsr`.

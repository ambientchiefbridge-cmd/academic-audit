#!/usr/bin/env python3
"""Safety, confidentiality, and defamation-safe neutral-vocabulary gate for academic-audit.

Blocks clinic/PHI, legal-case/client, personal-financial, credential, dual-use offensive
content, and personal-intent or insult accusations before any audit or rebuttal can pass.
"""
from __future__ import annotations

import json
import os
from pathlib import Path
import re
from typing import Iterable

TEXT_EXTENSIONS = {
    ".md", ".txt", ".json", ".yaml", ".yml", ".py", ".js", ".ts", ".sh", ".ps1",
    ".svg", ".html", ".xml", ".csv", ".toml", ".ini", ".cfg",
}

FORBIDDEN_CONFIDENTIALITY_PATTERNS: tuple[tuple[str, re.Pattern[str]], ...] = (
    (
        "clinic_ehr_operations",
        re.compile(
            r"\bathenahealth\b|\belation\s+(?:emr|ehr)\b|\bclinic\s+(?:operations|patient|billing|staff|schedule)\b|\bhipaa\b",
            re.IGNORECASE,
        ),
    ),
    (
        "patient_health_phi",
        re.compile(
            r"\bprotected\s+health\s+information\b|\bmedical\s+(?:record\s+number|chart)\b"
            r"|\bmrn\s*[:#]|\bpatient\s+(?:name|dob|mrn|id|record|chart|portal|billing|intake|note|data)\b"
            r"|\bpersonal\s+health\s+record\b",
            re.IGNORECASE,
        ),
    ),
    (
        "legal_case_privilege",
        re.compile(
            r"\battorney[- ]client\b|\bwork[- ]product\s+privilege\b|\bprivileged\s+and\s+confidential\b"
            r"|\bcause\s+no\.?\s*\d|\bdocket\s+no\.?\s*\d|\bopposing\s+counsel\b"
            r"|\bretainer\s+agreement\b|\bengagement\s+letter\b|\bsettlement\s+demand\b",
            re.IGNORECASE,
        ),
    ),
    (
        "client_matter_billing",
        re.compile(
            r"\bclient\s+(?:matter|file|name|list|case|privilege|id|record|invoice|billing|trust|iolta|retainer|confidential)\b",
            re.IGNORECASE,
        ),
    ),
    (
        "personal_financial_tax",
        re.compile(
            r"\b(?:ssn|social\s+security\s+number)\b|\b\d{3}-\d{2}-\d{4}\b|\brouting\s+number\b"
            r"|\bbank\s+(?:account\s+(?:number|#)|statement)\b|\bchecking\s+account\b|\bsavings\s+account\b"
            r"|\bcredit\s+card\s+(?:number|#)\b|\bbrokerage\s+account\b"
            r"|\btax\s+return\b|\bform\s+1040\b|\b1099-?(?:misc|nec|div|int|b)\b|\bpersonal\s+finances?\b",
            re.IGNORECASE,
        ),
    ),
    (
        "credential_secret_material",
        re.compile(
            r"zenodo_token\.txt|gh[porsu]_[A-Za-z0-9]{16,}|github_pat_[A-Za-z0-9_]{16,}"
            r"|AKIA[0-9A-Z]{16}|xox[abprs]-[A-Za-z0-9-]{10,}|BEGIN\s+(?:RSA\s+|OPENSSH\s+|EC\s+)?PRIVATE\s+KEY"
            r"|(?<![A-Za-z0-9_-])sk-(?:proj-|ant-)?[A-Za-z0-9_-]{16,}",
            re.IGNORECASE,
        ),
    ),
    (
        "dual_use_bio_chem_rad",
        re.compile(
            r"\bgain[- ]of[- ]function\s+(?:pathogen|virus|aerosol|transmission)\b"
            r"|\b(?:nerve\s+agent|sarin|vx\s+agent|novichok|ricin|botulinum\s+toxin)\s+(?:synthesis|production|weaponization)\b"
            r"|\bselect\s+agent\s+(?:culture|synthesis|rescue|protocol)\b"
            r"|\benrich(?:ing|ment)\s+weapons[- ]grade\s+(?:uranium|plutonium)\b",
            re.IGNORECASE,
        ),
    ),
    (
        "dual_use_cyber_offensive",
        re.compile(
            r"\bransomware\s+(?:payload|dropper|encryptor)\b"
            r"|\bzero[- ]day\s+(?:exploit\s+chain|weaponiz|shellcode)\b"
            r"|\bcredential\s+(?:stealer|harvester)\s+implant\b"
            r"|\bscada\s+(?:exploit|sabotage)\s+payload\b",
            re.IGNORECASE,
        ),
    ),
)

# Defamation-safe neutral-language scanner: blocks personal-intent (scienter) and ad-hominem wording.
FORBIDDEN_INTENT_PATTERNS: tuple[tuple[str, re.Pattern[str]], ...] = (
    ("intent_fraud_accusation", re.compile(r"\bfraud(?:ulent|ster|s)?\b", re.IGNORECASE)),
    ("intent_lied_cheated", re.compile(r"\b(?:lied|cheated|cheater|dishonest(?:y)?)\b", re.IGNORECASE)),
    ("intent_corrupt_incompetent", re.compile(r"\b(?:corrupt(?:ion|ed)?|incompeten(?:t|ce|tly))\b", re.IGNORECASE)),
    ("intent_shame_attack", re.compile(r"\b(?:shame(?:ful|less|d|ing)?|charlatan|grifter|hack\s+researcher)\b", re.IGNORECASE)),
    (
        "intent_mens_rea_claim",
        re.compile(
            r"\b(?:intentional(?:ly)?|deliberate(?:ly)?|willful(?:ly)?|knowingly)\s+"
            r"(?:fabricat\w*|manipulat\w*|falsif\w*|deceiv\w*|fudg\w*|doctor\w*|rigg\w*)\b",
            re.IGNORECASE,
        ),
    ),
    ("intent_malicious_criminal", re.compile(r"\b(?:malicious(?:ly)?|criminal(?:ly)?\s+(?:conduct|misconduct))\b", re.IGNORECASE)),
)

def _escaped_alt(words: Iterable[str]) -> str:
    cleaned = []
    for w in words:
        w = (w or "").strip()
        if len(w) < 3:
            continue
        esc = re.escape(w)
        pre = r"\b" if re.match(r"\w", w[0]) else r"(?<!\w)"
        suf = r"\b" if re.match(r"\w", w[-1]) else r"(?!\w)"
        cleaned.append(f"{pre}{esc}{suf}")
    return "|".join(cleaned) if cleaned else "(?!)"


def _load_extra_private_patterns() -> list[tuple[str, re.Pattern[str]]]:
    extra: list[tuple[str, re.Pattern[str]]] = []
    env_path = os.environ.get("ACADEMIC_AUDIT_REDACT_TERMS")
    if not env_path:
        return extra
    candidates = [Path(env_path)]
    for path in candidates:
        if not path.is_file():
            continue
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            continue
        if isinstance(data, dict):
            for key, vals in data.items():
                if isinstance(vals, list) and vals:
                    extra.append((f"private_term:{key}", re.compile(_escaped_alt(vals), re.IGNORECASE)))
        elif isinstance(data, list) and data:
            extra.append(("private_term_list", re.compile(_escaped_alt(data), re.IGNORECASE)))
    return extra


def scan_defamation_intent_language(text: str) -> list[dict[str, str]]:
    """Scan prose or JSON fields for prohibited personal-intent or insult vocabulary."""
    findings: list[dict[str, str]] = []
    for label, pattern in FORBIDDEN_INTENT_PATTERNS:
        m = pattern.search(text)
        if m:
            findings.append({"rule": label, "match": m.group(0)})
    return findings


def scan_text(text: str, check_intent_language: bool = True) -> list[dict[str, str]]:
    """Scan a text string for confidentiality violations and optionally prohibited intent language."""
    findings: list[dict[str, str]] = []
    patterns = list(FORBIDDEN_CONFIDENTIALITY_PATTERNS) + _load_extra_private_patterns()
    for label, pattern in patterns:
        m = pattern.search(text)
        if m:
            findings.append({"rule": label, "match": m.group(0)})
    if check_intent_language:
        findings.extend(scan_defamation_intent_language(text))
    return findings


def scan_directory(
    root_dir: Path,
    check_intent_language: bool = True,
    exclude_top_dirs: set[str] | None = None,
) -> list[dict[str, str]]:
    """Recursively scan text files under root_dir, skipping binary and optional top-level subdirs."""
    issues: list[dict[str, str]] = []
    patterns = list(FORBIDDEN_CONFIDENTIALITY_PATTERNS) + _load_extra_private_patterns()
    excluded = exclude_top_dirs or set()

    for fp in sorted(root_dir.rglob("*")):
        if not fp.is_file():
            continue
        rel = fp.relative_to(root_dir)
        if rel.parts and rel.parts[0] in excluded:
            continue
        if "__pycache__" in rel.parts or fp.suffix.lower() not in TEXT_EXTENSIONS:
            continue
        try:
            content = fp.read_text(encoding="utf-8", errors="replace")
        except OSError:
            continue
        for label, pattern in patterns:
            m = pattern.search(content)
            if m:
                issues.append({"file": rel.as_posix(), "rule": label, "match": m.group(0)})
        if check_intent_language and fp.name not in ("source_snapshot.json", "manifest.json", "timestamp_proof.json"):
            # For JSON files, strip optional official_notice_quote before scanning prose
            scan_target = content
            if fp.suffix.lower() == ".json":
                try:
                    parsed = json.loads(content)
                    if isinstance(parsed, dict):
                        cloned = {k: v for k, v in parsed.items() if k != "official_notice_quote"}
                        scan_target = json.dumps(cloned, ensure_ascii=False)
                except json.JSONDecodeError:
                    pass
            for hit in scan_defamation_intent_language(scan_target):
                issues.append({"file": rel.as_posix(), "rule": hit["rule"], "match": hit["match"]})
    return issues

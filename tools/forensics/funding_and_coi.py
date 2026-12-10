#!/usr/bin/env python3
"""Deterministic verifier for undisclosed industry funding, CMS Open Payments, patent, and ORCID COI contradictions."""
from __future__ import annotations

import json
from pathlib import Path
import re
import time
from typing import Any
import urllib.parse

from lxml import etree

from forensics.source_anchor import (
    _http_get,
    _http_get_browser_ua,
    extract_pdf_pages_text,
    fetch_jats_xml,
    normalize_pdf_text,
)

KNOWN_INDUSTRY_FUNDREF_PARENTS: dict[str, dict[str, Any]] = {
    "10.13039/100019021": {
        "funder_name": "Foundation for a Smoke-Free World",
        "renamed_to": "Global Action to End Smoking",
        "corporate_parent": "Philip Morris International",
        "sector": "tobacco_nicotine",
    },
    "10.13039/100015009": {
        "funder_name": "International Life Sciences Institute",
        "renamed_to": "",
        "corporate_parent": "Food and beverage corporate members",
        "sector": "food_beverage",
    },
    "10.13039/100004319": {"funder_name": "Pfizer", "renamed_to": "", "corporate_parent": "Pfizer", "sector": "pharma"},
    "10.13039/100004325": {"funder_name": "AstraZeneca", "renamed_to": "", "corporate_parent": "AstraZeneca", "sector": "pharma"},
    "10.13039/100004336": {"funder_name": "Novartis", "renamed_to": "", "corporate_parent": "Novartis", "sector": "pharma"},
    "10.13039/100004337": {"funder_name": "F. Hoffmann-La Roche", "renamed_to": "Roche", "corporate_parent": "Roche", "sector": "pharma"},
    "10.13039/100004334": {"funder_name": "Merck", "renamed_to": "MSD", "corporate_parent": "Merck", "sector": "pharma"},
    "10.13039/100004330": {"funder_name": "GlaxoSmithKline", "renamed_to": "GSK", "corporate_parent": "GlaxoSmithKline", "sector": "pharma"},
    "10.13039/100004338": {"funder_name": "Sanofi", "renamed_to": "", "corporate_parent": "Sanofi", "sector": "pharma"},
    "10.13039/100004312": {"funder_name": "Eli Lilly and Company", "renamed_to": "", "corporate_parent": "Eli Lilly", "sector": "pharma"},
    "10.13039/501100004191": {"funder_name": "Novo Nordisk", "renamed_to": "", "corporate_parent": "Novo Nordisk", "sector": "pharma"},
    "10.13039/100006483": {"funder_name": "AbbVie", "renamed_to": "", "corporate_parent": "AbbVie", "sector": "pharma"},
    "10.13039/100002491": {"funder_name": "Bristol-Myers Squibb", "renamed_to": "", "corporate_parent": "Bristol-Myers Squibb", "sector": "pharma"},
    "10.13039/100002429": {"funder_name": "Amgen", "renamed_to": "", "corporate_parent": "Amgen", "sector": "pharma"},
    "10.13039/100005564": {"funder_name": "Gilead Sciences", "renamed_to": "", "corporate_parent": "Gilead Sciences", "sector": "pharma"},
    "10.13039/100005565": {"funder_name": "Janssen Pharmaceuticals", "renamed_to": "", "corporate_parent": "Johnson & Johnson", "sector": "pharma"},
    "10.13039/100004326": {"funder_name": "Bayer", "renamed_to": "", "corporate_parent": "Bayer", "sector": "pharma"},
    "10.13039/100001003": {"funder_name": "Boehringer Ingelheim", "renamed_to": "", "corporate_parent": "Boehringer Ingelheim", "sector": "pharma"},
    "10.13039/100004328": {"funder_name": "Genentech", "renamed_to": "", "corporate_parent": "Roche", "sector": "pharma"},
    "10.13039/100004339": {"funder_name": "Philip Morris", "renamed_to": "Altria", "corporate_parent": "Philip Morris International", "sector": "tobacco_nicotine"},
    "10.13039/100007055": {"funder_name": "Coca-Cola Company", "renamed_to": "", "corporate_parent": "Coca-Cola", "sector": "food_beverage"},
    "10.13039/100008392": {"funder_name": "Nestle", "renamed_to": "", "corporate_parent": "Nestle", "sector": "food_beverage"},
    "10.13039/100004323": {"funder_name": "Abbott Laboratories", "renamed_to": "", "corporate_parent": "Abbott", "sector": "pharma_device"},
    "10.13039/100004374": {"funder_name": "Medtronic", "renamed_to": "", "corporate_parent": "Medtronic", "sector": "device"},
    "10.13039/100008497": {"funder_name": "Boston Scientific", "renamed_to": "", "corporate_parent": "Boston Scientific", "sector": "device"},
    "10.13039/100004322": {"funder_name": "Takeda Pharmaceutical Company", "renamed_to": "", "corporate_parent": "Takeda", "sector": "pharma"},
}

NO_COI_RE = re.compile(
    r"\b(?:declare(?:s)?\s+no\s+(?:competing|conflict)|no\s+competing\s+(?:financial\s+)?interests|"
    r"no\s+conflicts?\s+of\s+interest|nothing\s+to\s+disclose|"
    r"(?:conflicts?\s+of\s+interest|competing\s+interests?)\s*[:.]?\s*none\s+declared)\b",
    re.IGNORECASE,
)
ORCID_RE = re.compile(r"\b\d{4}-\d{4}-\d{4}-\d{3}[0-9X]\b")
YEAR_RE = re.compile(r"\b(19\d{2}|20\d{2})\b")

# Fallback CMS Open Payments General Payment dataset UUIDs by program year (auto-refreshed via metastore when online)
DEFAULT_CMS_GENERAL_DATASETS: dict[int, str] = {
    2025: "fb0b1734-1410-429d-92f6-3f4b35218e5e",
    2024: "e6b17c6a-2534-4207-a4a1-6746a14911ff",
    2023: "fb3a65aa-c901-4a38-a813-b04b00dfa2a9",
    2022: "df01c2f8-dc1f-4e79-96cb-8208beaf143c",
    2021: "0380bbeb-aea1-58b6-b708-829f92a48202",
    2020: "a08c4b30-5cf3-4948-ad40-36f404619019",
    2019: "4e54dd6c-30f8-4f86-86a7-3c109a89528e",
}


def _norm(text: str) -> str:
    return " ".join(text.replace("\u2019", "'").split())


def _extract_doc_text(raw_bytes: bytes) -> str:
    head = raw_bytes.lstrip()
    if head.startswith(b"%PDF-"):
        return _norm(normalize_pdf_text(" ".join(extract_pdf_pages_text(raw_bytes))))
    if head.startswith(b"{"):
        return _norm(raw_bytes.decode("utf-8", errors="replace"))
    parser = etree.XMLParser(recover=True)
    root = etree.fromstring(raw_bytes, parser=parser)
    return _norm(" ".join(root.itertext()))


def _extract_author_orcids(root: etree._Element) -> set[str]:
    found: set[str] = set()
    for cid in root.xpath(".//contrib[@contrib-type='author']//contrib-id"):
        m = ORCID_RE.search("".join(cid.itertext()))
        if m:
            found.add(m.group(0))
    return found


def extract_coi_section_text(xml_bytes: bytes) -> str:
    """Extract JATS XML competing-interest / conflict-of-interest notes text."""
    parser = etree.XMLParser(recover=True)
    root = etree.fromstring(xml_bytes, parser=parser)
    chunks: list[str] = []
    for node in root.xpath(".//fn[@fn-type='COI-statement' or @fn-type='conflict'] | .//notes[@notes-type='COI-statement']"):
        txt = _norm(" ".join(node.itertext()))
        if txt:
            chunks.append(txt)
    for sec in root.xpath(".//sec"):
        title = _norm(" ".join(" ".join(t.itertext()) for t in sec.xpath("./title"))).lower()
        if any(k in title for k in ("competing interest", "conflict of interest", "conflicts of interest", "disclosure")):
            txt = _norm(" ".join(sec.itertext()))
            if txt and txt not in chunks:
                chunks.append(txt)
    return " | ".join(chunks)


def verify_undisclosed_coi(
    target_xml_bytes: bytes,
    claimed_no_coi_quote: str,
    check_mode: str = "intra_xml_industry_funder_omission",
    expected_fundref_id: str = "",
    industry_parent_terms: list[str] | None = None,
    comparator_xml_bytes: bytes | None = None,
    shared_orcid: str = "",
    comparator_coi_quote: str = "",
    undisclosed_entity_terms: list[str] | None = None,
    shared_author_surname: str = "",
    cms_payments_json_bytes: bytes | None = None,
    author_npi: str = "",
    manufacturer_terms: list[str] | None = None,
    intervention_terms: list[str] | None = None,
    min_payment_usd: float = 5000.0,
    paper_pub_year: int | None = None,
    patent_record_json_bytes: bytes | None = None,
    paper_submission_or_pub_date: str = "",
) -> dict[str, Any]:
    """Verify documentary contradiction between a 'no competing interests' declaration and FundRef, ORCID, CMS Open Payments, or Patent records."""
    if check_mode == "pdf_undisclosed_affiliation_or_funder":
        t_text = _extract_doc_text(target_xml_bytes)
        norm_bio = _norm(normalize_pdf_text(claimed_no_coi_quote))
        bio_quote_anchored = bool(norm_bio and norm_bio in t_text)
        entity_terms = [str(t).strip() for t in (undisclosed_entity_terms or industry_parent_terms or []) if str(t).strip()]
        entity_mentions = [t for t in entity_terms if t.lower() in t_text.lower()]
        entity_omitted_in_target = bool(entity_terms) and (len(entity_mentions) == 0)

        comparator_verified = False
        if comparator_xml_bytes is not None and comparator_coi_quote and shared_author_surname:
            c_text = _extract_doc_text(comparator_xml_bytes)
            norm_comp = _norm(normalize_pdf_text(comparator_coi_quote))
            comp_quote_ok = bool(norm_comp and norm_comp in c_text)
            surname_re = re.compile(rf"\b{re.escape(shared_author_surname.strip())}\b", re.IGNORECASE)
            author_in_both = bool(surname_re.search(t_text) and surname_re.search(c_text))
            entity_in_comp = any(t.lower() in c_text.lower() for t in entity_terms)
            comparator_verified = comp_quote_ok and author_in_both and entity_in_comp

        confirmed = bio_quote_anchored and entity_omitted_in_target and comparator_verified
        return {
            "check_type": "funding_coi",
            "check_mode": check_mode,
            "bio_disclosure_quote_anchored": bio_quote_anchored,
            "undisclosed_entity_terms_checked": entity_terms,
            "entity_terms_mentioned_in_target": entity_mentions,
            "entity_omitted_in_target": entity_omitted_in_target,
            "shared_author_surname": shared_author_surname or None,
            "comparator_disclosure_verified": comparator_verified,
            "feasible": not confirmed,
            "verdict_code": "UNDISCLOSED_FUNDING_OR_COI" if confirmed else "REPRODUCED_CLEAN",
        }

    t_text = _extract_doc_text(target_xml_bytes)
    norm_no_coi = _norm(claimed_no_coi_quote)
    no_coi_anchored = (norm_no_coi in t_text) and bool(NO_COI_RE.search(norm_no_coi))

    # New Mode A: Federal CMS Open Payments General Payment contradiction
    if check_mode == "cms_open_payments_contradiction":
        if cms_payments_json_bytes is None:
            raise ValueError("cms_payments_json_bytes is required for cms_open_payments_contradiction")
        cms_obj = json.loads(cms_payments_json_bytes.decode("utf-8"))
        records = cms_obj.get("records") or cms_obj.get("results") or []
        mfr_terms = [str(t).strip() for t in (manufacturer_terms or undisclosed_entity_terms or []) if str(t).strip()]
        int_terms = [str(t).strip() for t in (intervention_terms or []) if str(t).strip()]
        surname_ok = bool(
            shared_author_surname
            and re.search(rf"\b{re.escape(shared_author_surname.strip())}\b", t_text, re.IGNORECASE)
        )
        intervention_ok = (not int_terms) or any(t.lower() in t_text.lower() for t in int_terms)
        coi_text = extract_coi_section_text(target_xml_bytes) if target_xml_bytes.lstrip().startswith(b"<") else norm_no_coi
        coi_blob = f"{norm_no_coi} {coi_text}".lower()
        mfr_omitted_in_coi = bool(mfr_terms) and not any(t.lower() in coi_blob for t in mfr_terms)

        matched_total = 0.0
        product_matched_total = 0.0
        matched_count = 0
        for rec in records:
            if not isinstance(rec, dict):
                continue
            rec_npi = str(rec.get("covered_recipient_npi") or "").strip()
            if author_npi and rec_npi and rec_npi != str(author_npi).strip():
                continue
            rec_mfr = str(rec.get("applicable_manufacturer_or_applicable_gpo_making_payment_name") or "").lower()
            if mfr_terms and not any(t.lower() in rec_mfr for t in mfr_terms):
                continue
            py_raw = str(rec.get("program_year") or rec.get("date_of_payment") or "")
            m_yr = YEAR_RE.search(py_raw)
            rec_year = int(m_yr.group(1)) if m_yr else None
            if paper_pub_year and rec_year is not None:
                if rec_year < int(paper_pub_year) - 3 or rec_year > int(paper_pub_year):
                    continue
            try:
                amt = float(rec.get("total_amount_of_payment_usdollars") or 0.0)
            except (TypeError, ValueError):
                amt = 0.0
            matched_total += amt
            matched_count += 1
            prod = str(rec.get("name_of_drug_or_biological_or_device_or_medical_supply_1") or "").lower()
            if int_terms and any(t.lower() in prod for t in int_terms):
                product_matched_total += amt

        threshold_met = (matched_total >= float(min_payment_usd)) or (product_matched_total >= 1000.0)
        confirmed = no_coi_anchored and surname_ok and intervention_ok and mfr_omitted_in_coi and threshold_met
        return {
            "check_type": "funding_coi",
            "check_mode": check_mode,
            "no_coi_quote_anchored": no_coi_anchored,
            "author_npi": author_npi or cms_obj.get("npi"),
            "shared_author_surname": shared_author_surname,
            "surname_in_target": surname_ok,
            "intervention_in_target": intervention_ok,
            "manufacturer_omitted_in_coi": mfr_omitted_in_coi,
            "matched_payment_count": matched_count,
            "matched_payment_total_usd": round(matched_total, 2),
            "product_matched_payment_total_usd": round(product_matched_total, 2),
            "min_payment_usd": float(min_payment_usd),
            "feasible": not confirmed,
            "verdict_code": "UNDISCLOSED_FUNDING_OR_COI" if confirmed else "REPRODUCED_CLEAN",
        }

    # New Mode B: Patent inventor/assignee COI contradiction
    if check_mode == "patent_inventor_coi_contradiction":
        if patent_record_json_bytes is None:
            raise ValueError("patent_record_json_bytes is required for patent_inventor_coi_contradiction")
        pat = json.loads(patent_record_json_bytes.decode("utf-8"))
        pat_title = str(pat.get("title") or "")
        pat_abstract = str(pat.get("abstract") or "")
        pat_inventors = " ".join(str(x) for x in (pat.get("inventors") or [pat.get("inventor") or ""]))
        pat_date = str(pat.get("priority_date") or pat.get("filing_date") or pat.get("publication_date") or "")
        pat_num = str(pat.get("publication_number") or pat.get("patent_number") or "")

        int_terms = [str(t).strip() for t in (intervention_terms or []) if str(t).strip()]
        surname_in_target = bool(
            shared_author_surname
            and re.search(rf"\b{re.escape(shared_author_surname.strip())}\b", t_text, re.IGNORECASE)
        )
        surname_in_patent = bool(
            shared_author_surname
            and re.search(rf"\b{re.escape(shared_author_surname.strip())}\b", pat_inventors, re.IGNORECASE)
        )
        pat_blob = f"{pat_title} {pat_abstract}".lower()
        intervention_in_both = bool(int_terms) and all(
            any(t.lower() in blob for t in int_terms) for blob in (t_text.lower(), pat_blob)
        )
        coi_text = extract_coi_section_text(target_xml_bytes) if target_xml_bytes.lstrip().startswith(b"<") else norm_no_coi
        patent_disclosed = bool(re.search(r"\b(?:patent|intellectual\s+property|licensed|royalt)\b", f"{norm_no_coi} {coi_text}", re.IGNORECASE))
        predates_paper = bool(
            pat_date and paper_submission_or_pub_date and pat_date[:10] <= paper_submission_or_pub_date[:10]
        )
        confirmed = (
            no_coi_anchored
            and surname_in_target
            and surname_in_patent
            and intervention_in_both
            and predates_paper
            and (not patent_disclosed)
        )
        return {
            "check_type": "funding_coi",
            "check_mode": check_mode,
            "no_coi_quote_anchored": no_coi_anchored,
            "patent_number": pat_num,
            "patent_title": pat_title,
            "patent_priority_or_filing_date": pat_date,
            "paper_submission_or_pub_date": paper_submission_or_pub_date,
            "predates_paper": predates_paper,
            "surname_in_target_and_patent": surname_in_target and surname_in_patent,
            "intervention_in_both": intervention_in_both,
            "patent_disclosed_in_coi": patent_disclosed,
            "feasible": not confirmed,
            "verdict_code": "UNDISCLOSED_FUNDING_OR_COI" if confirmed else "REPRODUCED_CLEAN",
        }

    # Existing XML modes (preserved verbatim in behavior)
    parser = etree.XMLParser(recover=True)
    t_root = etree.fromstring(target_xml_bytes, parser=parser)

    funding_group_texts = [_norm(" ".join(fg.itertext())) for fg in t_root.xpath(".//funding-group")]
    funding_ids = [_norm("".join(fid.itertext())) for fid in t_root.xpath(".//funding-group//institution-id")]
    funding_blob = " | ".join(funding_group_texts + funding_ids)

    fundref_matched = False
    matched_fundref_meta: dict[str, Any] = {}
    if expected_fundref_id:
        if expected_fundref_id.lower() in funding_blob.lower():
            fundref_matched = True
            matched_fundref_meta = KNOWN_INDUSTRY_FUNDREF_PARENTS.get(expected_fundref_id, {"fundref_id": expected_fundref_id})
    else:
        for fid, meta in KNOWN_INDUSTRY_FUNDREF_PARENTS.items():
            if fid.lower() in funding_blob.lower() or meta["funder_name"].lower() in funding_blob.lower():
                fundref_matched = True
                matched_fundref_meta = {"fundref_id": fid, **meta}
                break

    parent_terms = industry_parent_terms or (
        [matched_fundref_meta["corporate_parent"]] if matched_fundref_meta.get("corporate_parent") else []
    )
    parent_mentions = [term for term in parent_terms if term.lower() in t_text.lower()]
    parent_omitted = bool(parent_terms) and (len(parent_mentions) == 0)

    comparator_verified = False
    target_orcids = _extract_author_orcids(t_root)
    if comparator_xml_bytes is not None and shared_orcid and comparator_coi_quote:
        c_root = etree.fromstring(comparator_xml_bytes, parser=parser)
        comparator_orcids = _extract_author_orcids(c_root)
        c_text = _norm(" ".join(c_root.itertext()))
        orcid_in_both = (shared_orcid in target_orcids) and (shared_orcid in comparator_orcids)
        comp_quote_ok = _norm(comparator_coi_quote) in c_text
        comparator_verified = orcid_in_both and comp_quote_ok

    if check_mode == "intra_xml_industry_funder_omission":
        confirmed = no_coi_anchored and fundref_matched and parent_omitted
        if comparator_xml_bytes is not None:
            confirmed = confirmed and comparator_verified
    elif check_mode == "cross_paper_orcid_coi_contradiction":
        confirmed = no_coi_anchored and comparator_verified
    else:
        raise ValueError(f"Unsupported check_mode: {check_mode!r}")

    return {
        "check_type": "funding_coi",
        "check_mode": check_mode,
        "no_coi_quote_anchored": no_coi_anchored,
        "funding_group_found": funding_group_texts,
        "fundref_matched": fundref_matched,
        "matched_funder_meta": matched_fundref_meta,
        "parent_terms_checked": parent_terms,
        "parent_terms_mentioned_in_target": parent_mentions,
        "parent_corporate_source_omitted": parent_omitted,
        "shared_orcid": shared_orcid or None,
        "comparator_orcid_coi_verified": comparator_verified,
        "feasible": not confirmed,
        "verdict_code": "UNDISCLOSED_FUNDING_OR_COI" if confirmed else "REPRODUCED_CLEAN",
    }


# ---- Automated External COI Discovery Helpers for Retro-Scan & Desk Precheck ----

_CORPORATE_DISCLOSURE_RE = re.compile(
    r"\b(?:consultant|consulting|advisory\s+board|speaker(?:'s)?\s+bureau|honoraria|grant\s+support|"
    r"research\s+funding\s+from|stock\s+options|equity|employed\s+by|royalties|patent)\b",
    re.IGNORECASE,
)


def scan_orcid_portfolio_coi(
    orcids: list[str],
    target_pmcid: str,
    target_pub_year: int | None,
    cache_dir: Path,
    max_orcids: int = 3,
    max_works_per_orcid: int = 4,
) -> list[dict[str, Any]]:
    """Query OpenAlex for same-ORCID OA PMC papers within +/-3 years and inspect their JATS COI disclosures."""
    leads: list[dict[str, Any]] = []
    clean_target = target_pmcid.strip().upper()
    cache_dir.mkdir(parents=True, exist_ok=True)

    for orcid in orcids[:max_orcids]:
        clean_o = str(orcid).removeprefix("https://orcid.org/").strip()
        if not ORCID_RE.fullmatch(clean_o):
            continue
        cache_file = cache_dir / f"orcid_coi_{clean_o}.json"
        works: list[dict[str, Any]] = []
        if cache_file.is_file():
            try:
                works = json.loads(cache_file.read_text(encoding="utf-8"))
            except (OSError, json.JSONDecodeError):
                works = []
        else:
            yr_filter = ""
            if target_pub_year:
                yr_filter = f",publication_year:{target_pub_year - 3}-{target_pub_year + 3}"
            qs = urllib.parse.urlencode(
                {
                    "filter": f"authorships.author.orcid:{clean_o},has_pmcid:true{yr_filter}",
                    "per-page": str(max_works_per_orcid + 2),
                    "select": "id,doi,title,publication_year,ids",
                }
            )
            try:
                raw = _http_get(f"https://api.openalex.org/works?{qs}", timeout=20, retries=1)
                works = (json.loads(raw.decode("utf-8")).get("results") or [])[: max_works_per_orcid + 2]
                cache_file.write_text(json.dumps(works, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
            except Exception:
                continue

        checked = 0
        for w in works:
            pmcid_url = str((w.get("ids") or {}).get("pmcid") or "")
            m_pmc = re.search(r"PMC\d+", pmcid_url, re.IGNORECASE)
            if not m_pmc:
                continue
            cand_pmc = m_pmc.group(0).upper()
            if cand_pmc == clean_target:
                continue
            if checked >= max_works_per_orcid:
                break
            checked += 1
            try:
                xml_bytes, _, _, _ = fetch_jats_xml(cand_pmc, cache_dir)
                coi_txt = extract_coi_section_text(xml_bytes)
                if coi_txt and not NO_COI_RE.search(coi_txt) and _CORPORATE_DISCLOSURE_RE.search(coi_txt):
                    leads.append(
                        {
                            "orcid": clean_o,
                            "comparator_pmcid": cand_pmc,
                            "comparator_pub_year": w.get("publication_year"),
                            "comparator_title": str(w.get("title") or "")[:140],
                            "comparator_coi_excerpt": coi_txt[:450],
                        }
                    )
            except Exception:
                continue
    return leads


def resolve_cms_general_payment_datasets(cache_dir: Path) -> dict[int, str]:
    """Fetch CMS Open Payments General Payment dataset UUIDs keyed by program year (with local cache)."""
    cache_dir.mkdir(parents=True, exist_ok=True)
    dest = cache_dir / "cms_general_payment_datasets.json"
    if dest.is_file():
        try:
            raw_map = json.loads(dest.read_text(encoding="utf-8"))
            return {int(k): str(v) for k, v in raw_map.items()}
        except (OSError, json.JSONDecodeError, ValueError):
            pass
    mapping = dict(DEFAULT_CMS_GENERAL_DATASETS)
    try:
        raw = _http_get_browser_ua("https://openpaymentsdata.cms.gov/api/1/metastore/schemas/dataset/items", timeout=20, retries=1)
        items = json.loads(raw.decode("utf-8"))
        for it in items:
            title = str(it.get("title") or "").strip()
            if title.lower().endswith("general payment data"):
                m_y = YEAR_RE.search(title)
                ident = str(it.get("identifier") or "").strip()
                if m_y and ident:
                    mapping[int(m_y.group(1))] = ident
        dest.write_text(json.dumps({str(k): v for k, v in sorted(mapping.items())}, indent=2) + "\n", encoding="utf-8")
    except Exception:
        pass
    return mapping


def lookup_us_physician_cms_payments(
    first_name: str,
    last_name: str,
    state_hint: str,
    pub_year: int | None,
    cache_dir: Path,
) -> dict[str, Any] | None:
    """Resolve a unique U.S. physician NPI (requiring exact state/MD-DO match) and fetch CMS General Payments."""
    fn = re.sub(r"[^A-Za-z-]+", "", (first_name or "").split()[0] if first_name else "")
    ln = re.sub(r"[^A-Za-z-]+", "", (last_name or "").strip())
    st = re.sub(r"[^A-Za-z]+", "", (state_hint or "").strip()).upper()
    if len(fn) < 2 or len(ln) < 2 or len(st) != 2:
        return None
    cache_dir.mkdir(parents=True, exist_ok=True)
    npi_cache = cache_dir / f"npi_{fn.lower()}_{ln.lower()}_{st.lower()}.json"
    if npi_cache.is_file():
        try:
            cached = json.loads(npi_cache.read_text(encoding="utf-8"))
            return cached if cached else None
        except (OSError, json.JSONDecodeError):
            pass

    qs = urllib.parse.urlencode({"version": "2.1", "first_name": fn, "last_name": ln, "state": st, "limit": "10"})
    try:
        raw = _http_get(f"https://npiregistry.cms.hhs.gov/api/?{qs}", timeout=15, retries=1)
        data = json.loads(raw.decode("utf-8"))
    except Exception:
        return None

    phys_matches: list[dict[str, Any]] = []
    for rec in data.get("results") or []:
        basic = rec.get("basic") or {}
        cred = str(basic.get("credential") or "").upper().replace(".", "")
        if "MD" not in cred and "DO" not in cred:
            continue
        if str(basic.get("last_name") or "").strip().lower() != ln.lower():
            continue
        phys_matches.append(rec)

    # Require unique physician match in that state to prevent homonym false positives
    if len(phys_matches) != 1:
        npi_cache.write_text("null\n", encoding="utf-8")
        return None

    npi = str(phys_matches[0].get("number") or "").strip()
    if len(npi) != 10:
        return None

    ds_map = resolve_cms_general_payment_datasets(cache_dir)
    target_years = [y for y in range((pub_year or 2023) - 3, (pub_year or 2023) + 1) if y in ds_map]
    if not target_years:
        target_years = sorted(ds_map.keys())[-2:]

    totals_by_mfr: dict[str, float] = {}
    sample_records: list[dict[str, Any]] = []
    used_datasets: dict[str, str] = {}
    for idx_y, yr in enumerate(target_years[-3:]):
        if idx_y > 0:
            time.sleep(0.35)
        ds_id = ds_map[yr]
        p_qs = urllib.parse.urlencode(
            {
                "conditions[0][property]": "covered_recipient_npi",
                "conditions[0][value]": npi,
                "limit": "100",
            }
        )
        try:
            p_raw = _http_get_browser_ua(
                f"https://openpaymentsdata.cms.gov/api/1/datastore/query/{ds_id}/0?{p_qs}",
                timeout=20,
                retries=1,
            )
            rows = (json.loads(p_raw.decode("utf-8")).get("results") or [])
            if rows:
                used_datasets[str(yr)] = ds_id
            for row in rows:
                mfr = str(row.get("applicable_manufacturer_or_applicable_gpo_making_payment_name") or "").strip()
                try:
                    amt = float(row.get("total_amount_of_payment_usdollars") or 0.0)
                except (TypeError, ValueError):
                    amt = 0.0
                if mfr and amt > 0:
                    totals_by_mfr[mfr] = totals_by_mfr.get(mfr, 0.0) + amt
                    if len(sample_records) < 10:
                        sample_records.append(
                            {
                                "program_year": yr,
                                "manufacturer": mfr,
                                "amount_usd": round(amt, 2),
                                "product": str(row.get("name_of_drug_or_biological_or_device_or_medical_supply_1") or "").strip(),
                                "nature": str(row.get("nature_of_payment_or_transfer_of_value") or "").strip(),
                            }
                        )
        except Exception:
            continue

    top_mfrs = sorted(totals_by_mfr.items(), key=lambda kv: kv[1], reverse=True)[:10]
    out = {
        "npi": npi,
        "name": f"{fn} {ln}",
        "state": st,
        "dataset_ids_matched": used_datasets,
        "total_usd_all_manufacturers": round(sum(totals_by_mfr.values()), 2),
        "top_manufacturers": [{"manufacturer": m, "total_usd": round(v, 2)} for m, v in top_mfrs],
        "sample_records": sample_records,
    }
    npi_cache.write_text(json.dumps(out, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return out


def search_google_patents_inventor(
    author_full_name: str,
    intervention_keywords: str,
    cache_dir: Path,
) -> list[dict[str, Any]]:
    """Query Google Patents XHR JSON API for patents naming author_full_name as inventor on intervention_keywords."""
    clean_name = " ".join(author_full_name.split()).strip()
    clean_kw = " ".join(intervention_keywords.split()).strip()
    if len(clean_name) < 4 or len(clean_kw) < 3:
        return []
    cache_dir.mkdir(parents=True, exist_ok=True)
    safe_key = re.sub(r"[^A-Za-z0-9._-]+", "_", f"{clean_name}_{clean_kw}".lower())[:90]
    dest = cache_dir / f"gpatents_{safe_key}.json"
    if dest.is_file():
        try:
            return json.loads(dest.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            pass

    inner_q = urllib.parse.urlencode({"inventor": clean_name, "q": clean_kw})
    url = f"https://patents.google.com/xhr/query?url={urllib.parse.quote(inner_q, safe='')}"
    matches: list[dict[str, Any]] = []
    try:
        raw = _http_get_browser_ua(url, timeout=18, retries=1)
        data = json.loads(raw.decode("utf-8"))
        clusters = (data.get("results") or {}).get("cluster") or []
        for cl in clusters:
            for item in (cl.get("result") or [])[:5]:
                pat = item.get("patent") or {}
                if pat.get("title"):
                    matches.append(
                        {
                            "publication_number": str(pat.get("publication_number") or item.get("id") or "").strip(),
                            "title": " ".join(str(pat.get("title") or "").split()),
                            "inventor": str(pat.get("inventor") or "").strip(),
                            "assignee": str(pat.get("assignee") or "").strip(),
                            "priority_date": str(pat.get("priority_date") or "").strip(),
                            "filing_date": str(pat.get("filing_date") or "").strip(),
                            "publication_date": str(pat.get("publication_date") or "").strip(),
                        }
                    )
    except Exception:
        pass
    dest.write_text(json.dumps(matches, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return matches

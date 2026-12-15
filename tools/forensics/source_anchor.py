#!/usr/bin/env python3
"""Canonical open-access source fetching, JATS editorial extraction, and quote anchoring."""
from __future__ import annotations

import calendar
from datetime import date
import hashlib
import io
import json
import os
from pathlib import Path
import re
import time
from typing import Any
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET

from lxml import etree
from pypdf import PdfReader

USER_AGENT = "academic-audit/1.0 (+https://github.com/ambientchiefbridge-cmd/academic-audit; mailto:academic-audit@users.noreply.github.com)"
BROWSER_USER_AGENT = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) academic-audit/1.0"
ALLOWED_PUBLIC_BLOB_HOSTS: set[str] = {
    "web.archive.org",
    "cdn.ncbi.nlm.nih.gov",
    "pmc.ncbi.nlm.nih.gov",
    "pmc-oa-opendata.s3.amazonaws.com",
    "zenodo.org",
    "api.osf.io",
    "files.osf.io",
    "osf.io",
    "ndownloader.figshare.com",
    "api.figshare.com",
    "figshare.com",
    "datadryad.org",
    "raw.githubusercontent.com",
    "api.github.com",
    "api.crossref.org",
    "openpaymentsdata.cms.gov",
    "npiregistry.cms.hhs.gov",
    "patents.google.com",
    "static.case.law",
    "openicpsr.org",
    "www.openicpsr.org",
    "dataverse.harvard.edu",
    "nber.org",
    "www.nber.org",
    "data.nber.org",
    "aeaweb.org",
    "www.aeaweb.org",
    "assets.aeaweb.org",
    "www.govinfo.gov",
    "api.census.gov",
    "eutils.ncbi.nlm.nih.gov",
    "rest.ensembl.org",
    "web.expasy.org",
    "www.ebi.ac.uk",
    "files.rcsb.org",
    "trialsearch.who.int",
    "www.isrctn.com",
    "www.crd.york.ac.uk",
    "api.fda.gov",
    "www.ema.europa.eu",
    "aspredicted.org",
    "www.socialscienceregistry.org",
    "socialscienceregistry.org",
    "huggingface.co",
    "arxiv.org",
    "export.arxiv.org",
    "api2.openreview.net",
    "openreview.net",
    "www.crystallography.net",
    "crystallography.net",
    "pubchem.ncbi.nlm.nih.gov",
    "www.ncei.noaa.gov",
    "earthquake.usgs.gov",
    "chroniclingamerica.loc.gov",
    "archive.org",
    "babel.hathitrust.org",
    "gallica.bnf.fr",
    "api.reporter.nih.gov",
    "api.nsf.gov",
    "www.courtlistener.com",
    "static-content.springer.com",
}
PMC_S3_BUCKET_URL = "https://pmc-oa-opendata.s3.amazonaws.com"
PMC_SUPP_NAME_RE = re.compile(r"(?:^|[._-])(?:esm|supp|mmc\d+|media-\d+|s\d+\.)", re.IGNORECASE)
PMC_BLOB_URL_RE = re.compile(r"https://cdn\.ncbi\.nlm\.nih\.gov/pmc/blobs/[^\s\"'<>)]+", re.IGNORECASE)
PMC_REL_BIN_RE = re.compile(r"/articles/instance/\d+/bin/[^\s\"'<>)]+", re.IGNORECASE)
IMAGE_EXTS = {".jpg", ".jpeg", ".png", ".webp", ".gif", ".tif", ".tiff"}
SUPPLEMENT_EXTS = {
    ".xlsx", ".xls", ".csv", ".tsv", ".pdf", ".docx", ".doc", ".zip", ".txt",
    ".sav", ".dta", ".rds", ".ipynb", ".cif", ".jdx", ".dx", ".jsonl", ".npz",
}
NCT_RE = re.compile(r"\bNCT\d{8}\b")
DATA_DEPOSIT_RE = re.compile(
    r"https?://(?:doi\.org/10\.(?:5281/zenodo|17605/osf\.io|6084/m9\.figshare|5061/dryad)[^\s<>\"')]+|"
    r"(?:zenodo\.org|osf\.io|figshare\.com|datadryad\.org|github\.com|www\.ncbi\.nlm\.nih\.gov/geo)[^\s<>\"')]+)",
    re.IGNORECASE,
)
ORCID_RE = re.compile(r"\b\d{4}-\d{4}-\d{4}-\d{3}[0-9X]\b")
GITHUB_REPO_URL_RE = re.compile(
    r"https?://(?:www\.)?github\.com/([A-Za-z0-9_.-]+)/([A-Za-z0-9_.-]+?)(?:\.git)?(?:/(?:tree|blob)/([A-Za-z0-9._/-]+))?(?=[/\s<>\"'(),;]|$)",
    re.IGNORECASE,
)
_GITHUB_NON_REPO_OWNERS = {
    "about", "apps", "collections", "contact", "customer-stories", "enterprise", "events",
    "explore", "features", "issues", "login", "marketplace", "new", "notifications",
    "orgs", "pricing", "pulls", "search", "security", "settings", "site", "sponsors", "topics",
}
GIT_SHA40_RE = re.compile(r"^[0-9a-f]{40}$")


def extract_linked_github_repos(text: str) -> list[dict[str, str]]:
    """Extract unique linked GitHub repositories (owner/repo + optional pinned ref/path) from paper text."""
    seen: set[str] = set()
    out: list[dict[str, str]] = []
    for m in GITHUB_REPO_URL_RE.finditer(text or ""):
        owner = m.group(1).strip()
        repo = m.group(2).strip().rstrip(".,;:")
        ref_tail = (m.group(3) or "").strip().rstrip(".,;:")
        if not owner or not repo or owner.lower() in _GITHUB_NON_REPO_OWNERS:
            continue
        if repo.lower() in {"issues", "pulls", "releases", "wiki", "actions", "projects"}:
            continue
        slug = f"{owner}/{repo}"
        key = slug.lower()
        if key in seen:
            continue
        seen.add(key)
        out.append(
            {
                "repo": slug,
                "url": f"https://github.com/{slug}",
                "ref_hint": ref_tail.split("/", 1)[0] if ref_tail else "",
            }
        )
    return out


def fetch_github_pinned_file(
    repo: str,
    commit_sha: str,
    file_path: str,
    cache_dir: Path,
    source_id: str = "",
    force_refresh: bool = False,
) -> tuple[bytes, Path, str, str]:
    """Fetch a raw file from a pinned 40-char GitHub commit SHA and return (bytes, path, sha256, raw_url)."""
    repo_clean = str(repo or "").strip().strip("/")
    if not re.fullmatch(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+", repo_clean):
        raise ValueError(f"Invalid GitHub repo slug: {repo!r}")
    sha_clean = str(commit_sha or "").strip().lower()
    if not GIT_SHA40_RE.fullmatch(sha_clean):
        raise ValueError(f"GitHub code anchoring requires a 40-char hex commit_sha, got {commit_sha!r}")
    rel_clean = str(file_path or "").strip().lstrip("/")
    if not rel_clean or ".." in rel_clean.split("/") or "\\" in rel_clean:
        raise ValueError(f"Invalid repository file_path: {file_path!r}")
    raw_url = f"https://raw.githubusercontent.com/{repo_clean}/{sha_clean}/{rel_clean}"
    raw_bytes, cache_path, digest = fetch_public_url_blob(
        raw_url,
        cache_dir=cache_dir,
        source_id=source_id or f"gh_{sha_clean[:10]}_{Path(rel_clean).name}",
        force_refresh=force_refresh,
    )
    return raw_bytes, cache_path, digest, raw_url


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        while True:
            chunk = fh.read(65536)
            if not chunk:
                break
            h.update(chunk)
    return h.hexdigest()


def _http_get(url: str, timeout: int = 30, retries: int = 2) -> bytes:
    last_err: Exception | None = None
    for attempt in range(retries + 1):
        req = urllib.request.Request(
            url,
            headers={
                "User-Agent": USER_AGENT,
                "Accept": "*/*",
            },
        )
        try:
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                return resp.read()
        except (urllib.error.URLError, TimeoutError, OSError) as exc:
            last_err = exc
            if attempt < retries:
                time.sleep(1.5 * (attempt + 1))
    raise RuntimeError(f"HTTP GET failed for {url}: {last_err}")


def fetch_jats_xml(
    pmcid: str,
    cache_dir: Path,
    url_override: str = "",
    force_refresh: bool = False,
) -> tuple[bytes, Path, str, str]:
    """Fetch canonical JATS XML (defaulting to fast NCBI PMC E-utilities, respecting url_override)."""
    clean_id = pmcid.strip().upper()
    if not clean_id.startswith("PMC"):
        clean_id = f"PMC{clean_id}"
    numeric_id = clean_id.removeprefix("PMC")
    cache_dir.mkdir(parents=True, exist_ok=True)
    dest = cache_dir / f"{clean_id}_fullText.xml"
    default_ncbi_url = f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id={numeric_id}&retmode=xml"
    epmc_url = f"https://www.ebi.ac.uk/europepmc/webservices/rest/{clean_id}/fullTextXML"
    used_url = url_override.strip() or default_ncbi_url

    if dest.is_file() and not force_refresh:
        raw = dest.read_bytes()
        return raw, dest, sha256_bytes(raw), used_url

    if url_override.strip():
        candidates = [url_override.strip()]
    else:
        candidates = [default_ncbi_url, epmc_url]

    last_err: Exception | None = None
    for cand_url in candidates:
        try:
            raw = _http_get(cand_url, timeout=35)
            if b"<article" not in raw[:8192].lower():
                raise RuntimeError(f"Response from {cand_url} is not valid JATS XML")
            dest.write_bytes(raw)
            return raw, dest, sha256_bytes(raw), cand_url
        except Exception as exc:
            last_err = exc
    raise RuntimeError(f"JATS XML fetch failed for {clean_id}: {last_err}")


def fetch_europe_pmc_jats(pmcid: str, cache_dir: Path, force_refresh: bool = False) -> tuple[bytes, Path, str]:
    """Fetch canonical JATS fullTextXML, cache locally, and return (bytes, path, sha256)."""
    raw, dest, sha, _ = fetch_jats_xml(pmcid, cache_dir, force_refresh=force_refresh)
    return raw, dest, sha


def fetch_openalex_work(doi_or_id: str, cache_dir: Path, force_refresh: bool = False) -> dict[str, Any]:
    """Fetch OpenAlex work JSON by DOI or OpenAlex work ID (W...) and cache locally."""
    cache_dir.mkdir(parents=True, exist_ok=True)
    safe = re.sub(r"[^A-Za-z0-9._-]+", "_", doi_or_id.strip())
    dest = cache_dir / f"openalex_{safe}.json"
    if dest.is_file() and not force_refresh:
        return json.loads(dest.read_text(encoding="utf-8"))
    ident = doi_or_id.strip()
    if ident.upper().startswith("W") and ident[1:].isdigit():
        url = f"https://api.openalex.org/works/{ident}"
    else:
        if not ident.lower().startswith("https://doi.org/"):
            ident = f"https://doi.org/{ident.removeprefix('doi:').strip()}"
        url = f"https://api.openalex.org/works/{urllib.parse.quote(ident, safe='')}"
    raw = _http_get(url, timeout=30)
    data = json.loads(raw.decode("utf-8"))
    dest.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
    return data


def reconstruct_openalex_abstract(inv_index: dict[str, list[int]] | None) -> str:
    if not isinstance(inv_index, dict) or not inv_index:
        return ""
    pos_map: dict[int, str] = {}
    for word, positions in inv_index.items():
        for pos in positions:
            pos_map[int(pos)] = str(word)
    return " ".join(pos_map[i] for i in sorted(pos_map))


def fetch_canonical_openalex_snapshot(
    doi_or_id: str,
    cache_dir: Path,
    force_refresh: bool = False,
) -> tuple[bytes, Path, str]:
    """Build an immutable canonical OpenAlex JSON snapshot (excluding mutable citation counts) for stable CI SHA-256."""
    cache_dir.mkdir(parents=True, exist_ok=True)
    safe = re.sub(r"[^A-Za-z0-9._-]+", "_", doi_or_id.strip())
    dest = cache_dir / f"openalex_canonical_{safe}.json"
    if dest.is_file() and not force_refresh:
        raw = dest.read_bytes()
        return raw, dest, sha256_bytes(raw)
    oa = fetch_openalex_work(doi_or_id, cache_dir, force_refresh=force_refresh)
    authors = [
        {
            "name": str((a.get("author") or {}).get("display_name") or "").strip(),
            "orcid": str((a.get("author") or {}).get("orcid") or "").removeprefix("https://orcid.org/").strip() or None,
        }
        for a in (oa.get("authorships") or [])
    ]
    immutable = {
        "schema": "openalex-immutable.v1",
        "id": str(oa.get("id") or ""),
        "doi": str(oa.get("doi") or ""),
        "title": str(oa.get("title") or ""),
        "publication_year": oa.get("publication_year"),
        "authors": authors,
        "abstract_text": reconstruct_openalex_abstract(oa.get("abstract_inverted_index")),
    }
    raw = (json.dumps(immutable, indent=2, sort_keys=True, ensure_ascii=False) + "\n").encode("utf-8")
    dest.write_bytes(raw)
    return raw, dest, sha256_bytes(raw)


def fetch_clinicaltrials_study(nct_id: str, cache_dir: Path, force_refresh: bool = False) -> dict[str, Any]:
    """Fetch ClinicalTrials.gov APIv2 study record and cache locally."""
    clean = nct_id.strip().upper()
    if not NCT_RE.fullmatch(clean):
        raise ValueError(f"Invalid NCT identifier: {nct_id!r}")
    cache_dir.mkdir(parents=True, exist_ok=True)
    dest = cache_dir / f"{clean}.json"
    if dest.is_file() and not force_refresh:
        return json.loads(dest.read_text(encoding="utf-8"))
    url = f"https://clinicaltrials.gov/api/v2/studies/{clean}"
    raw = _http_get(url, timeout=30)
    data = json.loads(raw.decode("utf-8"))
    dest.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
    return data


def fetch_oa_pdf(
    url: str,
    cache_dir: Path,
    source_id: str,
    mirror_urls: list[str] | None = None,
    force_refresh: bool = False,
) -> tuple[bytes, Path, str, str]:
    """Fetch a canonical public open-access or archival PDF, validate %PDF- magic, cache locally, and return (bytes, path, sha256, used_url)."""
    cache_dir.mkdir(parents=True, exist_ok=True)
    safe = re.sub(r"[^A-Za-z0-9._-]+", "_", source_id.strip()) or "source_pdf"
    dest = cache_dir / f"{safe}.pdf"
    primary = url.strip()
    if dest.is_file() and not force_refresh:
        raw = dest.read_bytes()
        if raw[:5] == b"%PDF-" and len(raw) > 256:
            return raw, dest, sha256_bytes(raw), primary

    candidates: list[str] = []
    for cand in [primary, *(mirror_urls or [])]:
        c = str(cand or "").strip()
        if c and c not in candidates:
            candidates.append(c)
    if not candidates:
        raise RuntimeError(f"No URL provided for oa_pdf source {source_id!r}")

    last_err: Exception | None = None
    for cand_url in candidates:
        try:
            raw = _http_get(cand_url, timeout=45, retries=3)
            if raw[:5] != b"%PDF-" or len(raw) <= 256:
                raise RuntimeError(f"Response from {cand_url} is not a valid PDF (magic={raw[:16]!r}, bytes={len(raw)})")
            dest.write_bytes(raw)
            return raw, dest, sha256_bytes(raw), cand_url
        except Exception as exc:
            last_err = exc
    raise RuntimeError(f"OA PDF fetch failed for {source_id!r}: {last_err}")


def normalize_pdf_text(text: str) -> str:
    """Normalize PDF ligatures, typography, soft hyphenation, and whitespace for deterministic lexical checks."""
    repl = (
        ("\ufb00", "ff"),
        ("\ufb01", "fi"),
        ("\ufb02", "fl"),
        ("\ufb03", "ffi"),
        ("\ufb04", "ffl"),
        ("\u2018", "'"),
        ("\u2019", "'"),
        ("\u201c", '"'),
        ("\u201d", '"'),
        ("\u2212", "-"),
        ("\u2013", "-"),
        ("\u2014", "-"),
        ("\u00a0", " "),
        ("\u2009", " "),
        ("\u00ad", ""),
    )
    cleaned = text
    for old, new in repl:
        cleaned = cleaned.replace(old, new)
    cleaned = re.sub(r"([A-Za-z])-\s*\r?\n\s*([a-z])", r"\1\2", cleaned)
    return " ".join(cleaned.split())


def extract_pdf_pages_text(pdf_bytes: bytes) -> list[str]:
    """Extract normalized text per 1-based page from canonical PDF bytes using pypdf."""
    reader = PdfReader(io.BytesIO(pdf_bytes))
    return [normalize_pdf_text(page.extract_text() or "") for page in reader.pages]


def resolve_doi_open_access(doi: str, cache_dir: Path) -> dict[str, Any]:
    """Resolve a DOI to OpenAlex metadata plus open-access PMCID or OA PDF URL when publicly available."""
    clean_doi = doi.strip()
    clean_doi = re.sub(r"^https?://(?:dx\.)?doi\.org/", "", clean_doi, flags=re.IGNORECASE)
    clean_doi = re.sub(r"^doi:\s*", "", clean_doi, flags=re.IGNORECASE).strip()

    pmcid = ""
    oa_pdf_url = ""
    work_meta: dict[str, Any] = {
        "doi": clean_doi,
        "pmcid": "",
        "title": "",
        "pub_year": None,
        "journal_name": "",
        "journal_issn": "",
        "subfield": "",
        "is_retracted": False,
        "authors": [],
        "institutions": [],
        "funders": [],
    }

    if clean_doi:
        try:
            q = urllib.parse.urlencode({"query": f'DOI:"{clean_doi}"', "format": "json", "resultType": "core", "pageSize": "3"})
            raw_epmc = _http_get(f"https://www.ebi.ac.uk/europepmc/webservices/rest/search?{q}", timeout=20, retries=1)
            results = (json.loads(raw_epmc.decode("utf-8")).get("resultList") or {}).get("result") or []
            for rec in results:
                cand_pmc = str(rec.get("pmcid") or "").strip().upper()
                if cand_pmc:
                    pmcid = cand_pmc
                    work_meta["pmcid"] = pmcid
                    if rec.get("title"):
                        work_meta["title"] = " ".join(str(rec.get("title")).split())
                    if str(rec.get("pubYear") or "").isdigit():
                        work_meta["pub_year"] = int(rec["pubYear"])
                    jinfo = (rec.get("journalInfo") or {}).get("journal") or {}
                    if jinfo.get("title"):
                        work_meta["journal_name"] = str(jinfo["title"]).strip()
                    if jinfo.get("issn") or jinfo.get("essn"):
                        work_meta["journal_issn"] = str(jinfo.get("issn") or jinfo.get("essn")).strip()
                    break
        except Exception:
            pass

        try:
            oa = fetch_openalex_work(clean_doi, cache_dir)
            authors: list[dict[str, Any]] = []
            inst_seen: dict[str, dict[str, Any]] = {}
            for auth in oa.get("authorships") or []:
                a_obj = auth.get("author") or {}
                orcid = str(a_obj.get("orcid") or "").removeprefix("https://orcid.org/").strip() or None
                insts = []
                for inst in auth.get("institutions") or []:
                    iname = str(inst.get("display_name") or "").strip()
                    ror = str(inst.get("ror") or "").removeprefix("https://ror.org/").strip() or None
                    if iname:
                        entry = {"name": iname, "ror": ror}
                        insts.append(entry)
                        inst_seen[ror or iname.lower()] = entry
                authors.append(
                    {
                        "name": str(a_obj.get("display_name") or "").strip(),
                        "orcid": orcid,
                        "position": str(auth.get("author_position") or "middle"),
                        "is_corresponding": bool(auth.get("is_corresponding", False)),
                        "institutions": insts,
                    }
                )
            primary_loc = (oa.get("primary_location") or {}).get("source") or {}
            primary_topic = oa.get("primary_topic") or {}
            work_meta["openalex_id"] = str(oa.get("id") or "").removeprefix("https://openalex.org/")
            work_meta["title"] = str(oa.get("title") or work_meta["title"] or "").strip()
            work_meta["pub_year"] = oa.get("publication_year") or work_meta["pub_year"]
            work_meta["journal_name"] = str(primary_loc.get("display_name") or work_meta["journal_name"] or "").strip()
            work_meta["journal_issn"] = str(primary_loc.get("issn_l") or work_meta["journal_issn"] or "").strip()
            work_meta["subfield"] = str((primary_topic.get("subfield") or {}).get("display_name") or "").strip()
            work_meta["is_retracted"] = bool(oa.get("is_retracted", False))
            work_meta["authors"] = authors
            work_meta["institutions"] = list(inst_seen.values())
            work_meta["funders"] = sorted(
                {str(g.get("funder_display_name") or "").strip() for g in (oa.get("grants") or []) if g.get("funder_display_name")}
            )
            best_oa = oa.get("best_oa_location") or {}
            cand_pdf = str(best_oa.get("pdf_url") or "").strip()
            if not cand_pdf:
                oa_url = str((oa.get("open_access") or {}).get("oa_url") or "").strip()
                if oa_url.lower().endswith(".pdf") or "/pdf/" in oa_url.lower():
                    cand_pdf = oa_url
            oa_pdf_url = cand_pdf
        except Exception:
            pass

    return {
        "doi": clean_doi,
        "pmcid": pmcid,
        "oa_pdf_url": oa_pdf_url,
        "work_meta": work_meta,
    }


def _parse_jats_date(node: etree._Element | None) -> str | None:
    if node is None:
        return None
    year_s = (node.findtext("year") or "").strip()
    month_s = (node.findtext("month") or "1").strip()
    day_s = (node.findtext("day") or "1").strip()
    if not year_s.isdigit():
        return None
    try:
        y = int(year_s)
        m = max(1, min(12, int(month_s) if month_s.isdigit() else 1))
        max_day = calendar.monthrange(y, m)[1]
        d = max(1, min(max_day, int(day_s) if day_s.isdigit() else 1))
        return date(y, m, d).isoformat()
    except ValueError:
        return f"{year_s}-01-01"


def _contrib_name(contrib: etree._Element) -> str:
    surname = " ".join((contrib.findtext(".//surname") or "").split())
    given = " ".join((contrib.findtext(".//given-names") or "").split())
    string_name = " ".join((contrib.findtext(".//string-name") or "").split())
    if given and surname:
        return f"{given} {surname}"
    if surname:
        return surname
    return string_name


def extract_jats_editorial_metadata(xml_bytes: bytes) -> dict[str, Any]:
    """Extract JATS handling editors, review turnaround timeline, NCT IDs, and data deposit URLs."""
    parser = etree.XMLParser(recover=True, remove_comments=False)
    root = etree.fromstring(xml_bytes, parser=parser)
    tree = etree.ElementTree(root)

    editors: list[dict[str, Any]] = []
    seen_editors: set[str] = set()
    for contrib in root.xpath(".//contrib"):
        ctype = (contrib.get("contrib-type") or "").strip().lower()
        role_text = " ".join(" ".join(r.itertext()) for r in contrib.xpath(".//role")).strip().lower()
        if "editor" not in ctype and "editor" not in role_text:
            continue
        name = _contrib_name(contrib)
        if not name:
            continue
        orcid = None
        for cid in contrib.xpath(".//contrib-id"):
            txt = " ".join(cid.itertext())
            m = ORCID_RE.search(txt)
            if m:
                orcid = m.group(0)
                break
        role = "handling_editor"
        if "academic" in role_text:
            role = "academic_editor"
        elif "review" in role_text:
            role = "reviewing_editor"
        elif "senior" in role_text:
            role = "senior_editor"
        dedup_key = orcid or name.lower()
        if dedup_key in seen_editors:
            continue
        seen_editors.add(dedup_key)
        editors.append(
            {
                "name": name,
                "orcid": orcid,
                "role": role,
                "source_xpath": tree.getpath(contrib),
            }
        )

    # Also check JATS custom-meta or author-notes for "Academic Editor:" / "Handling Editor:" / "Edited by:" text
    if not editors:
        front_text = " ".join(" ".join(n.itertext()) for n in root.xpath(".//front"))
        for match in re.finditer(
            r"(?:(?:Academic|Handling|Reviewing|Section)\s+Editor|Edited\s+by)\s*[:]\s*([A-Z][A-Za-z.' -]{2,60}?)(?:,|\.|;|\n|$)",
            front_text,
        ):
            name = " ".join(match.group(1).split())
            if name and name.lower() not in seen_editors:
                seen_editors.add(name.lower())
                editors.append(
                    {
                        "name": name,
                        "orcid": None,
                        "role": "handling_editor",
                        "source_xpath": "//front",
                    }
                )

    received = _parse_jats_date(root.find(".//history/date[@date-type='received']"))
    accepted = _parse_jats_date(root.find(".//history/date[@date-type='accepted']"))
    pub_node = root.find(".//pub-date[@pub-type='epub']")
    if pub_node is None:
        pub_node = root.find(".//pub-date")
    published = _parse_jats_date(pub_node)

    turnaround_days: int | None = None
    if received and accepted:
        try:
            d_rec = date.fromisoformat(received)
            d_acc = date.fromisoformat(accepted)
            delta = (d_acc - d_rec).days
            if delta >= 0:
                turnaround_days = delta
        except ValueError:
            pass

    full_text = " ".join(root.itertext())
    nct_ids = sorted(set(NCT_RE.findall(full_text)))
    raw_urls = set(DATA_DEPOSIT_RE.findall(full_text))
    for ext in root.xpath(".//@*[local-name()='href']"):
        if DATA_DEPOSIT_RE.match(str(ext)):
            raw_urls.add(str(ext))
    deposit_urls = sorted(u.rstrip(".,;)]") for u in raw_urls)

    return {
        "editors": editors,
        "review_timeline": {
            "received_date": received,
            "accepted_date": accepted,
            "published_date": published,
            "turnaround_days": turnaround_days,
        },
        "nct_ids": nct_ids,
        "data_deposit_urls": deposit_urls,
        "table_count": len(root.xpath(".//table-wrap")),
        "figure_count": len(root.xpath(".//fig")),
    }


def _normalize_ws(text: str) -> str:
    # Normalize unicode minus/spaces so typography differences do not break exact token checks
    cleaned = text.replace("\u2212", "-").replace("\u2013", "-").replace("\u00a0", " ").replace("\u2009", " ")
    return " ".join(cleaned.split())


def verify_quote_anchor(canonical_bytes: bytes, locator: dict[str, Any]) -> tuple[bool, str]:
    """Verify verbatim_quote and optional anchored_numbers exist verbatim in canonical JATS XML or JSON."""
    quote = str(locator.get("verbatim_quote") or "").strip()
    if not quote:
        return False, "locator missing non-empty verbatim_quote"

    source_kind = str(locator.get("source_kind") or "jats_xml").lower()
    xpath_expr = str(locator.get("xpath") or "").strip()
    is_pdf_kind = source_kind == "oa_pdf" or (
        source_kind in ("local_private_file", "public_url_blob")
        and (str(locator.get("file_format") or "").lower() == "pdf" or canonical_bytes[:5] == b"%PDF-")
    )
    if source_kind == "jats_xml" or (
        source_kind in ("authorized_text", "local_private_file")
        and xpath_expr
        and canonical_bytes.lstrip().startswith(b"<")
    ):
        parser = etree.XMLParser(recover=True)
        root = etree.fromstring(canonical_bytes, parser=parser)
        if xpath_expr:
            try:
                nodes = root.xpath(xpath_expr)
            except etree.XPathError as exc:
                return False, f"Invalid XPath {xpath_expr!r}: {exc}"
            if not nodes:
                return False, f"XPath matched zero nodes: {xpath_expr!r}"
            haystack = " ".join(" ".join(n.itertext()) if isinstance(n, etree._Element) else str(n) for n in nodes)
        else:
            haystack = " ".join(root.itertext())
        norm_haystack = _normalize_ws(haystack)
        norm_quote = _normalize_ws(quote)
    elif is_pdf_kind:
        pages = extract_pdf_pages_text(canonical_bytes)
        if not pages:
            return False, "PDF contained zero extractable pages"
        p_start = locator.get("page_start")
        p_end = locator.get("page_end")
        if p_start is not None or p_end is not None:
            try:
                ps = int(p_start if p_start is not None else p_end)
                pe = int(p_end if p_end is not None else p_start)
            except (TypeError, ValueError):
                return False, f"Invalid page_start/page_end: {p_start!r}, {p_end!r}"
            if ps < 1 or pe < ps or pe > len(pages):
                return False, f"Page range [{ps}, {pe}] out of bounds for {len(pages)}-page PDF"
            norm_haystack = " ".join(pages[ps - 1 : pe])
        else:
            norm_haystack = " ".join(pages)
        norm_quote = normalize_pdf_text(quote)
        if norm_quote not in norm_haystack:
            # Also tolerate intra-word line-break hyphenation that remained as '- ' in single-line extraction
            dehyph_hay = re.sub(r"([A-Za-z])-\s+([a-z])", r"\1\2", norm_haystack)
            dehyph_q = re.sub(r"([A-Za-z])-\s+([a-z])", r"\1\2", norm_quote)
            if dehyph_q in dehyph_hay:
                norm_haystack, norm_quote = dehyph_hay, dehyph_q
            else:
                loc_desc = f"pages {p_start}-{p_end}" if p_start is not None else "document"
                return False, f"Verbatim quote not found in canonical {source_kind} at {loc_desc}"
    elif source_kind == "repo_code_file":
        raw_text = canonical_bytes.decode("utf-8", errors="replace")
        all_lines = raw_text.splitlines()
        l_start = locator.get("line_start")
        l_end = locator.get("line_end")
        if l_start is not None or l_end is not None:
            try:
                ls = int(l_start if l_start is not None else l_end)
                le = int(l_end if l_end is not None else l_start)
            except (TypeError, ValueError):
                return False, f"Invalid line_start/line_end: {l_start!r}, {l_end!r}"
            if ls < 1 or le < ls or le > len(all_lines):
                return False, f"Line range [{ls}, {le}] out of bounds for {len(all_lines)}-line file"
            haystack = "\n".join(all_lines[ls - 1 : le])
        else:
            haystack = raw_text
        norm_haystack = _normalize_ws(haystack)
        norm_quote = _normalize_ws(quote)
    elif source_kind == "linked_external_source":
        norm_quote = _normalize_ws(quote)
        if not (15 <= len(norm_quote) <= 600):
            return (
                False,
                f"linked_external_source verbatim_quote must be 15 to 600 characters (got {len(norm_quote)})",
            )
        return False, "An external link alone cannot verify a quotation. Provide pinned source bytes."
    else:
        haystack = canonical_bytes.decode("utf-8", errors="replace")
        norm_haystack = _normalize_ws(haystack)
        norm_quote = _normalize_ws(quote)

    if not is_pdf_kind and norm_quote not in norm_haystack:
        return False, f"Verbatim quote not found in canonical {source_kind} at {locator.get('xpath') or 'document'}"

    for num_tok in locator.get("anchored_numbers") or []:
        tok = _normalize_ws(str(num_tok))
        if tok and not re.search(r"(?<![\d.])"+re.escape(tok)+r"(?!\d|\.\d)", norm_quote):
            return False, f"Anchored numeric token {tok!r} not present inside verbatim_quote"

    return True, "OK"


def _http_get_browser_ua(url: str, timeout: int = 25, retries: int = 2) -> bytes:
    """HTTP GET with a standard browser-prefixed User-Agent for PMC CDN, CMS Open Payments, and Patents XHR."""
    last_err: Exception | None = None
    for attempt in range(retries + 1):
        req = urllib.request.Request(
            url,
            headers={
                "User-Agent": BROWSER_USER_AGENT,
                "Accept": "application/json,text/html,*/*",
            },
        )
        try:
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                return resp.read()
        except (urllib.error.URLError, TimeoutError, OSError) as exc:
            last_err = exc
            if attempt < retries:
                time.sleep(1.5 * (attempt + 1))
    raise RuntimeError(f"HTTP GET failed for {url}: {last_err}")


def normalize_pmcid(raw_pmcid: str) -> str:
    """Normalize a PMCID or OpenAlex PMC URL to uppercase 'PMC<digits>' (or '' if invalid)."""
    text = str(raw_pmcid or "").strip()
    if not text:
        return ""
    tail = text.rstrip("/").rsplit("/", 1)[-1].strip().upper()
    m = re.fullmatch(r"(?:PMC)?(\d+)", tail)
    if not m:
        return ""
    return f"PMC{m.group(1)}"


def fetch_pmc_s3_manifest(
    pmcid: str,
    cache_dir: Path,
    force_refresh: bool = False,
) -> dict[str, Any]:
    """List canonical PMC Open Data S3 keys for a PMCID, choosing only the highest version directory."""
    clean_id = normalize_pmcid(pmcid)
    if not clean_id:
        raise ValueError(f"Invalid PMCID for S3 manifest: {pmcid!r}")
    cache_dir.mkdir(parents=True, exist_ok=True)
    dest = cache_dir / f"{clean_id}_s3_manifest.json"
    if dest.is_file() and not force_refresh:
        try:
            return json.loads(dest.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            pass

    list_url = f"{PMC_S3_BUCKET_URL}/?list-type=2&prefix={urllib.parse.quote(clean_id + '.', safe='.')}&max-keys=300"
    xml_bytes = _http_get(list_url, timeout=20, retries=2)
    root = ET.fromstring(xml_bytes.decode("utf-8", errors="replace"))
    ver_re = re.compile(rf"^{re.escape(clean_id)}\.(\d+)/(.+)$")

    by_ver: dict[int, list[tuple[str, str]]] = {}
    for el in root.findall(".//{*}Key"):
        key = str(el.text or "").strip()
        m = ver_re.match(key)
        if not m:
            continue
        ver_num = int(m.group(1))
        fname = m.group(2)
        by_ver.setdefault(ver_num, []).append((key, fname))

    if not by_ver:
        empty_manifest = {
            "schema": "pmc-s3-manifest.v1",
            "pmcid": clean_id,
            "version": None,
            "jats_xml_url": "",
            "pdf_url": "",
            "figures": [],
            "supplements": [],
            "other_blobs": [],
        }
        dest.write_text(json.dumps(empty_manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
        return empty_manifest

    best_ver = max(by_ver.keys())
    prefix_base = f"{clean_id}.{best_ver}"
    jats_xml_url = ""
    pdf_url = ""
    figures: list[dict[str, str]] = []
    supplements: list[dict[str, str]] = []
    other: list[str] = []

    for key, fname in sorted(by_ver[best_ver], key=lambda kv: kv[0]):
        full_url = f"{PMC_S3_BUCKET_URL}/{urllib.parse.quote(key, safe='/._-')}"
        low_fname = fname.lower()
        ext = Path(fname).suffix.lower()
        if low_fname == f"{prefix_base.lower()}.xml":
            jats_xml_url = full_url
            continue
        if low_fname == f"{prefix_base.lower()}.pdf":
            pdf_url = full_url
            continue
        if low_fname in (f"{prefix_base.lower()}.txt", f"{prefix_base.lower()}.json"):
            other.append(full_url)
            continue
        if ext in IMAGE_EXTS:
            if PMC_SUPP_NAME_RE.search(fname):
                supplements.append({"url": full_url, "filename": fname, "ext": ext, "source": "pmc_s3"})
            else:
                figures.append({"url": full_url, "filename": fname, "ext": ext, "source": "pmc_s3"})
        elif ext in SUPPLEMENT_EXTS:
            supplements.append({"url": full_url, "filename": fname, "ext": ext, "source": "pmc_s3"})
        else:
            other.append(full_url)

    manifest = {
        "schema": "pmc-s3-manifest.v1",
        "pmcid": clean_id,
        "version": best_ver,
        "jats_xml_url": jats_xml_url,
        "pdf_url": pdf_url,
        "figures": figures,
        "supplements": supplements,
        "other_blobs": other,
    }
    dest.write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
    return manifest


def fetch_pmc_media_manifest(
    pmcid: str,
    cache_dir: Path,
    force_refresh: bool = False,
) -> dict[str, Any]:
    """Enumerate PMC figure and supplement URLs, trying PMC Open Data S3 first and falling back to PMC HTML."""
    clean_id = normalize_pmcid(pmcid) or pmcid.strip().upper()
    if not clean_id.startswith("PMC"):
        clean_id = f"PMC{clean_id}"
    cache_dir.mkdir(parents=True, exist_ok=True)
    dest = cache_dir / f"{clean_id}_media_manifest.json"
    if dest.is_file() and not force_refresh:
        try:
            return json.loads(dest.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            pass

    article_url = f"https://pmc.ncbi.nlm.nih.gov/articles/{clean_id}/"
    try:
        s3_mf = fetch_pmc_s3_manifest(clean_id, cache_dir, force_refresh=force_refresh)
        if s3_mf.get("figures") or s3_mf.get("supplements"):
            manifest = {
                "schema": "pmc-media-manifest.v1",
                "pmcid": clean_id,
                "article_url": article_url,
                "s3_backed": True,
                "s3_version": s3_mf.get("version"),
                "jats_xml_url": s3_mf.get("jats_xml_url", ""),
                "figures": list(s3_mf.get("figures") or []),
                "supplements": list(s3_mf.get("supplements") or []),
                "other_blobs": list(s3_mf.get("other_blobs") or []),
            }
            dest.write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
            return manifest
    except Exception:
        pass

    html_bytes = _http_get_browser_ua(article_url, timeout=25, retries=2)
    html_text = html_bytes.decode("utf-8", errors="replace")

    seen: set[str] = set()
    urls: list[str] = []
    for m in PMC_BLOB_URL_RE.finditer(html_text):
        u = m.group(0).rstrip(".,;:")
        if u not in seen:
            seen.add(u)
            urls.append(u)
    for m in PMC_REL_BIN_RE.finditer(html_text):
        u = "https://pmc.ncbi.nlm.nih.gov" + m.group(0).rstrip(".,;:")
        if u not in seen:
            seen.add(u)
            urls.append(u)

    figures: list[dict[str, str]] = []
    supplements: list[dict[str, str]] = []
    other: list[str] = []
    for u in urls:
        parsed_path = urllib.parse.urlparse(u).path
        fname = Path(parsed_path).name
        ext = Path(fname).suffix.lower()
        if ext in IMAGE_EXTS:
            figures.append({"url": u, "filename": fname, "ext": ext})
        elif ext in SUPPLEMENT_EXTS:
            supplements.append({"url": u, "filename": fname, "ext": ext})
        else:
            other.append(u)

    manifest = {
        "schema": "pmc-media-manifest.v1",
        "pmcid": clean_id,
        "article_url": article_url,
        "figures": figures,
        "supplements": supplements,
        "other_blobs": other,
    }
    dest.write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
    return manifest


def fetch_public_url_blob(
    url: str,
    cache_dir: Path,
    source_id: str,
    force_refresh: bool = False,
    max_bytes: int = 25_000_000,
) -> tuple[bytes, Path, str]:
    """Fetch an immutable public archival/scientific blob from an allowlisted host and cache locally."""
    parsed = urllib.parse.urlparse(url.strip())
    host = (parsed.hostname or "").lower()
    if parsed.scheme not in ("http", "https") or host not in ALLOWED_PUBLIC_BLOB_HOSTS:
        raise ValueError(f"Disallowed public blob host {host!r} for url {url!r}")

    cache_dir.mkdir(parents=True, exist_ok=True)
    safe_id = re.sub(r"[^A-Za-z0-9._-]+", "_", source_id.strip() or "blob")
    ext = Path(parsed.path).suffix.lower()
    if not ext or len(ext) > 8 or not re.fullmatch(r"\.[a-z0-9]+", ext):
        ext = ".bin"
    dest = cache_dir / f"blob_{safe_id}{ext}"
    if dest.is_file() and not force_refresh:
        raw = dest.read_bytes()
        return raw, dest, sha256_bytes(raw)

    raw = _http_get_browser_ua(url.strip(), timeout=35, retries=2)
    if len(raw) > max_bytes:
        raise ValueError(f"Blob {url!r} exceeds max_bytes ({len(raw)} > {max_bytes})")
    dest.write_bytes(raw)
    return raw, dest, sha256_bytes(raw)


def fetch_canonical_openalex_retraction_snapshot(
    doi_or_id: str,
    cache_dir: Path,
    force_refresh: bool = False,
) -> tuple[bytes, Path, str]:
    """Build an immutable OpenAlex retraction & reference-graph snapshot for stable CI SHA-256 verification."""
    cache_dir.mkdir(parents=True, exist_ok=True)
    safe = re.sub(r"[^A-Za-z0-9._-]+", "_", doi_or_id.strip())
    dest = cache_dir / f"openalex_retraction_{safe}.json"
    if dest.is_file() and not force_refresh:
        raw = dest.read_bytes()
        return raw, dest, sha256_bytes(raw)

    oa = fetch_openalex_work(doi_or_id, cache_dir, force_refresh=force_refresh)
    authors = [
        {
            "name": str((a.get("author") or {}).get("display_name") or "").strip(),
            "orcid": str((a.get("author") or {}).get("orcid") or "").removeprefix("https://orcid.org/").strip() or None,
        }
        for a in (oa.get("authorships") or [])
    ]
    refs = sorted({str(r).strip() for r in (oa.get("referenced_works") or []) if str(r).strip()})
    immutable = {
        "schema": "openalex-retraction-immutable.v1",
        "id": str(oa.get("id") or ""),
        "doi": str(oa.get("doi") or ""),
        "title": str(oa.get("title") or ""),
        "publication_year": oa.get("publication_year"),
        "publication_date": str(oa.get("publication_date") or ""),
        "is_retracted": bool(oa.get("is_retracted", False)),
        "authors": authors,
        "referenced_works": refs,
    }
    raw = (json.dumps(immutable, indent=2, sort_keys=True, ensure_ascii=False) + "\n").encode("utf-8")
    dest.write_bytes(raw)
    return raw, dest, sha256_bytes(raw)


def fetch_canonical_cms_open_payments_snapshot(
    npi: str,
    dataset_id: str,
    manufacturer_filter: str = "",
    cache_dir: Path | None = None,
    force_refresh: bool = False,
) -> tuple[bytes, Path, str]:
    """Fetch and canonicalize CMS Open Payments General Payment rows (supporting comma-separated multi-year dataset UUIDs)."""
    clean_npi = re.sub(r"\D+", "", str(npi or ""))
    if len(clean_npi) != 10:
        raise ValueError(f"Invalid 10-digit NPI: {npi!r}")
    clean_ds_list = [
        re.sub(r"[^A-Za-z0-9-]+", "", part.strip())
        for part in str(dataset_id or "").split(",")
        if re.sub(r"[^A-Za-z0-9-]+", "", part.strip())
    ]
    if not clean_ds_list:
        raise ValueError("dataset_id is required for CMS Open Payments snapshot")
    joined_ds = ",".join(clean_ds_list)
    ds_slug = hashlib.sha256(joined_ds.encode("utf-8")).hexdigest()[:12] if len(clean_ds_list) > 1 else clean_ds_list[0]
    mf_clean = re.sub(r"[^A-Za-z0-9._-]+", "_", manufacturer_filter.strip().lower()) or "all"
    target_dir = cache_dir or Path(".")
    target_dir.mkdir(parents=True, exist_ok=True)
    dest = target_dir / f"cms_open_payments_{clean_npi}_{ds_slug}_{mf_clean}.json"
    if dest.is_file() and not force_refresh:
        raw = dest.read_bytes()
        return raw, dest, sha256_bytes(raw)

    qs = urllib.parse.urlencode(
        {
            "conditions[0][property]": "covered_recipient_npi",
            "conditions[0][value]": clean_npi,
            "limit": "200",
        }
    )
    mf_low = manufacturer_filter.strip().lower()
    canonical_rows: list[dict[str, Any]] = []
    for idx_ds, ds_item in enumerate(clean_ds_list):
        if idx_ds > 0:
            time.sleep(0.35)
        url = f"https://openpaymentsdata.cms.gov/api/1/datastore/query/{ds_item}/0?{qs}"
        payload = json.loads(_http_get_browser_ua(url, timeout=30, retries=2).decode("utf-8"))
        for row in payload.get("results") or []:
            if not isinstance(row, dict):
                continue
            mfr = str(row.get("applicable_manufacturer_or_applicable_gpo_making_payment_name") or "").strip()
            if mf_low and mf_low not in mfr.lower():
                continue
            canonical_rows.append(
                {
                    "record_id": str(row.get("record_id") or "").strip(),
                    "program_year": str(row.get("program_year") or "").strip(),
                    "date_of_payment": str(row.get("date_of_payment") or "").strip(),
                    "covered_recipient_npi": str(row.get("covered_recipient_npi") or clean_npi).strip(),
                    "covered_recipient_first_name": str(row.get("covered_recipient_first_name") or "").strip(),
                    "covered_recipient_last_name": str(row.get("covered_recipient_last_name") or "").strip(),
                    "applicable_manufacturer_or_applicable_gpo_making_payment_name": mfr,
                    "total_amount_of_payment_usdollars": str(row.get("total_amount_of_payment_usdollars") or "0").strip(),
                    "nature_of_payment_or_transfer_of_value": str(row.get("nature_of_payment_or_transfer_of_value") or "").strip(),
                    "name_of_drug_or_biological_or_device_or_medical_supply_1": str(
                        row.get("name_of_drug_or_biological_or_device_or_medical_supply_1") or ""
                    ).strip(),
                }
            )
    canonical_rows.sort(key=lambda r: (r["record_id"], r["date_of_payment"], r["total_amount_of_payment_usdollars"]))
    immutable = {
        "schema": "cms-open-payments-immutable.v1",
        "npi": clean_npi,
        "dataset_id": joined_ds,
        "manufacturer_filter": manufacturer_filter.strip(),
        "record_count": len(canonical_rows),
        "records": canonical_rows,
    }
    raw = (json.dumps(immutable, indent=2, sort_keys=True, ensure_ascii=False) + "\n").encode("utf-8")
    dest.write_bytes(raw)
    return raw, dest, sha256_bytes(raw)


REPORTER_SLUG_MAP: dict[str, str] = {
    "u.s.": "us",
    "u. s.": "us",
    "s. ct.": "s-ct",
    "s.ct.": "s-ct",
    "l. ed. 2d": "l-ed-2d",
    "f.": "f",
    "f.2d": "f2d",
    "f. 2d": "f2d",
    "f.3d": "f3d",
    "f. 3d": "f3d",
    "f.4th": "f4th",
    "f. 4th": "f4th",
    "f. supp.": "f-supp",
    "f.supp.": "f-supp",
    "f. supp. 2d": "f-supp-2d",
    "f.supp.2d": "f-supp-2d",
    "f. supp. 3d": "f-supp-3d",
    "f.supp.3d": "f-supp-3d",
    "f. app'x": "f-appx",
    "f. r. d.": "frd",
    "f.r.d.": "frd",
    "b.r.": "br",
    "cal. 2d": "cal2d",
    "cal. 3d": "cal3d",
    "cal. 4th": "cal4th",
    "n.y.2d": "ny2d",
    "n.y.3d": "ny3d",
    "n.e.2d": "ne2d",
    "n.e.3d": "ne3d",
    "a.2d": "a2d",
    "a.3d": "a3d",
    "p.2d": "p2d",
    "p.3d": "p3d",
    "so. 2d": "so2d",
    "so. 3d": "so3d",
    "s.e.2d": "se2d",
    "s.w.2d": "sw2d",
    "s.w.3d": "sw3d",
    "n.w.2d": "nw2d",
}

_CASE_CITE_PARSE_RE = re.compile(
    r"\b(?P<vol>\d{1,4})\s+"
    r"(?P<rep>"
    r"U\.\s*S\.|S\.\s*Ct\.|L\.\s*Ed\.\s*2d|"
    r"F\.\s*Supp\.\s*(?:3d|2d)?|F\.\s*App'x|F\.\s*R\.\s*D\.|F\.\s*(?:4th|3d|2d)|F\.|"
    r"B\.R\.|Cal\.\s*(?:4th|3d|2d)|N\.Y\.\s*(?:3d|2d)|N\.E\.\s*(?:3d|2d)|"
    r"A\.\s*(?:3d|2d)|P\.\s*(?:3d|2d)|So\.\s*(?:3d|2d)|S\.E\.\s*2d|S\.W\.\s*(?:3d|2d)|N\.W\.\s*2d"
    r")\s+(?P<page>\d{1,5})\b",
    re.IGNORECASE,
)


def parse_bluebook_case_cite(citation: str) -> dict[str, Any]:
    """Parse a standard Bluebook volume/reporter/first-page citation into canonical components."""
    raw = " ".join(str(citation or "").split()).strip()
    m = _CASE_CITE_PARSE_RE.search(raw)
    if not m:
        raise ValueError(f"Unsupported or unparseable Bluebook case citation: {citation!r}")
    vol = str(int(m.group("vol")))
    rep_raw = " ".join(m.group("rep").split()).strip()
    rep_norm = re.sub(r"\s+", " ", rep_raw.lower()).strip()
    slug = REPORTER_SLUG_MAP.get(rep_norm)
    if not slug:
        slug = REPORTER_SLUG_MAP.get(rep_norm.replace(" ", ""))
    if not slug:
        raise ValueError(f"Reporter {rep_raw!r} not mapped to static.case.law slug")
    page = str(int(m.group("page")))
    return {
        "volume": vol,
        "reporter": rep_raw,
        "reporter_slug": slug,
        "first_page": page,
        "normalized_citation": f"{vol} {rep_raw} {page}",
    }


def _canonicalize_caselaw_obj(
    raw_obj: dict[str, Any],
    *,
    reporter_slug: str,
    volume: str,
    page: str,
    source_url: str,
) -> dict[str, Any]:
    """Strip volatile metadata and normalize a CAP/CourtListener opinion payload into deterministic JSON."""
    casebody = raw_obj.get("casebody") or {}
    if isinstance(casebody, dict) and isinstance(casebody.get("data"), dict):
        casebody = casebody["data"]
    opinions_raw = casebody.get("opinions") if isinstance(casebody, dict) else []
    opinions: list[dict[str, str]] = []
    for op in opinions_raw or []:
        if not isinstance(op, dict):
            continue
        opinions.append(
            {
                "type": str(op.get("type") or "").strip().lower(),
                "author": str(op.get("author") or "").strip(),
                "text": str(op.get("text") or "").strip(),
            }
        )
    attorneys_raw = casebody.get("attorneys") if isinstance(casebody, dict) else []
    attorneys = [str(a).strip() for a in (attorneys_raw or []) if str(a).strip()]
    citations = [
        {
            "cite": str(c.get("cite") or "").strip(),
            "type": str(c.get("type") or "").strip().lower(),
        }
        for c in (raw_obj.get("citations") or [])
        if isinstance(c, dict) and c.get("cite")
    ]
    first_page_val = str(raw_obj.get("first_page") or page).strip()
    last_page_val = str(raw_obj.get("last_page") or first_page_val).strip()
    full_text_parts: list[str] = []
    head_matter = str(casebody.get("head_matter") or "").strip() if isinstance(casebody, dict) else ""
    if head_matter:
        full_text_parts.append(head_matter)
    for op in opinions:
        if op["text"]:
            full_text_parts.append(op["text"])
    if not full_text_parts and raw_obj.get("full_text"):
        full_text_parts.append(str(raw_obj["full_text"]).strip())

    return {
        "schema": "caselaw-opinion-immutable.v1",
        "source_url": source_url,
        "reporter_slug": reporter_slug,
        "volume": str(volume),
        "first_page": first_page_val,
        "last_page": last_page_val,
        "name": str(raw_obj.get("name") or "").strip(),
        "name_abbreviation": str(raw_obj.get("name_abbreviation") or "").strip(),
        "decision_date": str(raw_obj.get("decision_date") or "").strip(),
        "docket_number": str(raw_obj.get("docket_number") or "").strip(),
        "court": str((raw_obj.get("court") or {}).get("name") or raw_obj.get("court_name") or "").strip()
        if isinstance(raw_obj.get("court"), dict)
        else str(raw_obj.get("court") or "").strip(),
        "citations": citations,
        "attorneys": attorneys,
        "opinions": opinions,
        "full_text": "\n\n".join(full_text_parts).strip(),
    }


def fetch_canonical_caselaw_snapshot(
    citation: str,
    cache_dir: Path,
    force_refresh: bool = False,
    case_name_hint: str = "",
) -> tuple[bytes, Path, str]:
    """Fetch a deterministic canonical caselaw opinion snapshot from static.case.law (zero auth).

    When `case_name_hint` is supplied, disambiguates multi-case reporter pages via `CasesMetadata.json`
    (e.g., selecting `0647-02.json` over `0647-01.json` when two opinions begin on the same page).
    Falls back to CourtListener v4 API only if `COURTLISTENER_API_TOKEN` is set in the environment.
    """
    parsed = parse_bluebook_case_cite(citation)
    slug = parsed["reporter_slug"]
    vol = parsed["volume"]
    page = parsed["first_page"]
    hint_clean = re.sub(r"[^a-z0-9]+", "_", str(case_name_hint or "").lower()).strip("_")[:24]
    safe_key = f"caselaw_{slug}_{vol}_{page}" + (f"_{hint_clean}" if hint_clean else "")
    cache_dir.mkdir(parents=True, exist_ok=True)
    dest = cache_dir / f"{safe_key}.json"
    if not force_refresh and dest.is_file():
        raw = dest.read_bytes()
        return raw, dest, sha256_bytes(raw)

    base = f"https://static.case.law/{slug}/{vol}"
    padded = page.zfill(4)
    raw_obj: dict[str, Any] | None = None
    used_url = ""
    last_err: Exception | None = None
    hint_tokens = [w for w in re.findall(r"[a-z]{3,}", str(case_name_hint or "").lower()) if w not in {"inc", "corp", "the", "and", "state", "united", "states"}]

    def _matches_hint(obj: dict[str, Any]) -> bool:
        if not hint_tokens:
            return True
        nm = f"{obj.get('name') or ''} {obj.get('name_abbreviation') or ''}".lower()
        return any(tok in nm for tok in hint_tokens)

    if not hint_tokens:
        try:
            cand_url = f"{base}/cases/{padded}-01.json"
            data = _http_get_browser_ua(cand_url, timeout=25, retries=2)
            raw_obj = json.loads(data.decode("utf-8"))
            used_url = cand_url
        except Exception as exc:
            last_err = exc

    if raw_obj is None:
        # Inspect static.case.law CasesMetadata.json for the volume to match exact file_name (handles multi-case pages)
        meta_url = f"{base}/CasesMetadata.json"
        try:
            meta_bytes = _http_get_browser_ua(meta_url, timeout=25, retries=2)
            meta_rows = json.loads(meta_bytes.decode("utf-8"))
            page_rows = [
                row for row in (meta_rows if isinstance(meta_rows, list) else [])
                if isinstance(row, dict) and str(row.get("first_page") or "").strip() == page
            ]
            chosen_row = next((r for r in page_rows if _matches_hint(r)), page_rows[0] if page_rows else None)
            if chosen_row is not None:
                fname = str(chosen_row.get("file_name") or "").strip()
                if fname:
                    case_url = f"{base}/cases/{fname}.json" if not fname.endswith(".json") else f"{base}/cases/{fname}"
                    data = _http_get_browser_ua(case_url, timeout=25, retries=2)
                    raw_obj = json.loads(data.decode("utf-8"))
                    used_url = case_url
        except Exception as exc:
            last_err = exc

    if raw_obj is None and hint_tokens:
        try:
            cand_url = f"{base}/cases/{padded}-01.json"
            data = _http_get_browser_ua(cand_url, timeout=25, retries=2)
            raw_obj = json.loads(data.decode("utf-8"))
            used_url = cand_url
        except Exception as exc:
            last_err = exc

    if raw_obj is None:
        cl_token = os.environ.get("COURTLISTENER_API_TOKEN", "").strip()
        if cl_token:
            cl_url = (
                "https://www.courtlistener.com/api/rest/v4/search/?"
                + urllib.parse.urlencode({"q": f'"{parsed["normalized_citation"]}"', "type": "o"})
            )
            req = urllib.request.Request(
                cl_url,
                headers={
                    "User-Agent": USER_AGENT,
                    "Accept": "application/json",
                    "Authorization": f"Token {cl_token}",
                },
            )
            try:
                with urllib.request.urlopen(req, timeout=25) as resp:
                    cl_payload = json.loads(resp.read().decode("utf-8"))
                results = cl_payload.get("results") or []
                if results:
                    top = results[0]
                    raw_obj = {
                        "name": top.get("caseName") or "",
                        "name_abbreviation": top.get("caseName") or "",
                        "decision_date": top.get("dateFiled") or "",
                        "docket_number": top.get("docketNumber") or "",
                        "court": top.get("court") or "",
                        "first_page": page,
                        "last_page": page,
                        "citations": [{"cite": c, "type": "official"} for c in (top.get("citation") or [])],
                        "attorneys": [top.get("attorney")] if top.get("attorney") else [],
                        "full_text": str(top.get("snippet") or ""),
                    }
                    used_url = cl_url
            except Exception as exc:
                last_err = exc

    if raw_obj is None:
        raise RuntimeError(
            f"Could not fetch canonical caselaw opinion for {citation!r} from static.case.law ({last_err})"
        )

    immutable = _canonicalize_caselaw_obj(
        raw_obj,
        reporter_slug=slug,
        volume=vol,
        page=page,
        source_url=used_url,
    )
    raw = (json.dumps(immutable, indent=2, sort_keys=True, ensure_ascii=False) + "\n").encode("utf-8")
    dest.write_bytes(raw)
    return raw, dest, sha256_bytes(raw)

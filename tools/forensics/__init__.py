"""Deterministic forensic verification kernel owned by the base branch."""
from __future__ import annotations

from .baseline_and_figures import (
    verify_baseline_table_carlisle,
    verify_subpanel_duplication,
)
from .reexecution_sandbox import run_reexecution_witness
from .registry_diff import verify_trial_registry_alignment
from .source_anchor import (
    extract_jats_editorial_metadata,
    fetch_clinicaltrials_study,
    fetch_europe_pmc_jats,
    fetch_jats_xml,
    fetch_openalex_work,
    verify_quote_anchor,
)
from .sprite_feasibility import check_bounded_moment_feasibility
from .stat_consistency import (
    verify_contingency,
    verify_grim,
    verify_grimmer,
    verify_nhst,
)

__all__ = [
    "check_bounded_moment_feasibility",
    "extract_jats_editorial_metadata",
    "fetch_clinicaltrials_study",
    "fetch_europe_pmc_jats",
    "fetch_jats_xml",
    "fetch_openalex_work",
    "run_reexecution_witness",
    "verify_baseline_table_carlisle",
    "verify_contingency",
    "verify_grim",
    "verify_grimmer",
    "verify_nhst",
    "verify_quote_anchor",
    "verify_subpanel_duplication",
    "verify_trial_registry_alignment",
]

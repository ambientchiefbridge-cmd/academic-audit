"""Deterministic seeded-PRNG stream verification and shortlist pre-screening.

Inspired by and attributing the affine-invariant fingerprinting, dual-value table
extraction, mojibake repair, cubic-detrended residual matching, jitter-seed pivoting,
and information-theoretic excess-bits scoring to:
  The Metascience Observatory — `metascience-observatory-rng-detector` (`rngdetect`),
  Apache License 2.0 (https://github.com/The-Metascience-Observatory/metascience-observatory-rng-detector).

This module keeps execution lightweight and zero-dependency beyond the repository's
standard scientific stack (Python stdlib, NumPy, SciPy, lxml) so Gate-B verification
and `desk.py precheck` run on CPU in sub-second time without multi-GB GPU indexes.
"""

from __future__ import annotations

from collections import defaultdict
from functools import lru_cache
import html
import math
import random
import re
from typing import Any

from lxml import etree
import numpy as np
from scipy import optimize, stats

SUPPORTED_GENERATORS: tuple[str, ...] = (
    "numpy_legacy:normal",
    "numpy_legacy:uniform",
    "numpy_legacy:normal_ws1",
    "numpy_legacy:uniform_ws1",
    "numpy_pcg64:normal",
    "numpy_pcg64:uniform",
    "numpy_mt19937:normal",
    "numpy_mt19937:uniform",
    "python_random:random",
    "python_random:gauss",
    "python_random:normalvariate",
    "stata_mt64:uniform",
    "stata_mt64:invnormal",
    "stata_kiss32:uniform",
    "stata_kiss32:invnormal",
)

SHORTLIST_GENERATORS: tuple[str, ...] = (
    "numpy_legacy:normal",
    "numpy_legacy:uniform",
    "numpy_pcg64:normal",
    "numpy_pcg64:uniform",
    "python_random:random",
    "python_random:gauss",
    "stata_mt64:uniform",
)

SHORTLIST_SEEDS: tuple[int, ...] = (
    0,
    1,
    2,
    3,
    4,
    5,
    6,
    7,
    8,
    9,
    10,
    11,
    12,
    13,
    14,
    15,
    16,
    17,
    18,
    19,
    20,
    21,
    24,
    32,
    42,
    64,
    99,
    100,
    101,
    123,
    200,
    256,
    314,
    1000,
    1234,
    1337,
    2020,
    2021,
    2022,
    2023,
    2024,
    2025,
    2026,
    5489,
    12345,
    123456,
    123456789,
)

SHORTLIST_STREAM_LENGTH = 2048

SIMULATION_DISCLOSURE_RE = re.compile(
    r"\b(simulat(?:e|ed|ing|ion)|monte\s+carlo|synthetic\s+data|bootstrap(?:ped|ping)?|"
    r"random\s+number\s+generator|pseudorandom|np\.random|set\.seed|random\s+seed|"
    r"in\s+silico|toy\s+example|illustrative\s+example|mock\s+data)\b",
    re.IGNORECASE,
)

NUM_TOKEN_RE = re.compile(
    r"^[+-]?(?:\d{1,3}(?:,\d{3})+|\d+)(?:\.\d+)?(?:[eE][+-]?\d+)?$"
)

CENSORED_OR_RANGE_RE = re.compile(
    r"(?:^|\s)[<>]=?\s*\d|^\s*[-+]?\d+(?:\.\d+)?\s*(?:-|to|\u2013|\u2014)\s*[-+]?\d+(?:\.\d+)?\s*$",
    re.IGNORECASE,
)


def fix_mojibake_math(text: str) -> str:
    """Repair common UTF-8-as-Latin-1 mojibake and Unicode math punctuation."""
    s = html.unescape(str(text or ""))
    replacements = (
        ("\u00e2\u02c6\u2019", "-"),  # âˆ' -> -
        ("âˆ'", "-"),
        ("âˆ’", "-"),
        ("\u00c2\u00b1", "±"),  # Â± -> ±
        ("Â±", "±"),
        ("â€“", "-"),
        ("â€”", "-"),
        ("\u2212", "-"),  # Unicode minus
        ("\u2013", "-"),
        ("\u2014", "-"),
        ("\u00a0", " "),
    )
    for bad, good in replacements:
        s = s.replace(bad, good)
    return s


def _stata_mt64_uniform(seed: int, length: int) -> np.ndarray:
    """Generate Stata 14+ MT19937-64 uniform doubles matching init_genrand64."""
    nn = 312
    mm = 156
    matrix_a = 0xB5026F5AA96619E9
    um = 0xFFFFFFFF80000000
    lm = 0x7FFFFFFF
    mask64 = 0xFFFFFFFFFFFFFFFF

    mt = [0] * nn
    mt[0] = int(seed) & mask64
    for i in range(1, nn):
        prev = mt[i - 1]
        mt[i] = (6364136223846793005 * (prev ^ (prev >> 62)) + i) & mask64

    mti = nn
    mag01 = (0, matrix_a)
    out = np.empty(length, dtype=np.float64)
    for k in range(length):
        if mti >= nn:
            for kk in range(nn - mm):
                x = (mt[kk] & um) | (mt[kk + 1] & lm)
                mt[kk] = mt[kk + mm] ^ (x >> 1) ^ mag01[x & 1]
            for kk in range(nn - mm, nn - 1):
                x = (mt[kk] & um) | (mt[kk + 1] & lm)
                mt[kk] = mt[kk + (mm - nn)] ^ (x >> 1) ^ mag01[x & 1]
            x = (mt[nn - 1] & um) | (mt[0] & lm)
            mt[nn - 1] = mt[mm - 1] ^ (x >> 1) ^ mag01[x & 1]
            mti = 0

        y = mt[mti]
        mti += 1
        y ^= (y >> 29) & 0x5555555555555555
        y ^= (y << 17) & 0x71D67FFFEDA60000
        y ^= (y << 37) & 0xFFF7EEE000000000
        y ^= y >> 43
        out[k] = float(y >> 11) / 9007199254740992.0
    return out


def _stata_kiss32_uniform(seed: int, length: int) -> np.ndarray:
    """Generate Stata <=13 KISS32 uniform draws with the standard 100-draw warmup."""
    mask32 = 0xFFFFFFFF
    s = int(seed) & mask32
    z = (362436069 ^ s) & mask32 or 362436069
    w = (521288629 ^ ((s * 2654435761) & mask32)) & mask32 or 521288629
    jsr = (123456789 ^ s) & mask32 or 123456789
    jcong = (380116160 ^ s) & mask32

    def _next32() -> int:
        nonlocal z, w, jsr, jcong
        z = (36969 * (z & 65535) + (z >> 16)) & mask32
        w = (18000 * (w & 65535) + (w >> 16)) & mask32
        jcong = (69069 * jcong + 1234567) & mask32
        jsr ^= (jsr << 13) & mask32
        jsr ^= jsr >> 17
        jsr ^= (jsr << 5) & mask32
        mwc = (((z << 16) + w) & mask32)
        return ((mwc ^ jcong) + jsr) & mask32

    for _ in range(100):
        _next32()

    out = np.empty(length, dtype=np.float64)
    for k in range(length):
        out[k] = float(_next32()) / 4294967296.0
    return out


@lru_cache(maxsize=2048)
def generate_stream(generator: str, seed: int, length: int = 4096) -> np.ndarray:
    """Deterministically generate a read-only PRNG stream of given length."""
    gen = str(generator or "").strip().lower()
    if gen not in SUPPORTED_GENERATORS:
        raise ValueError(f"Unsupported PRNG generator {generator!r}")
    s = int(seed)
    n = int(length)
    if n <= 0:
        raise ValueError(f"Stream length must be positive, got {n}")

    if gen == "numpy_legacy:normal":
        rs = np.random.RandomState(s)
        arr = rs.standard_normal(n)
    elif gen == "numpy_legacy:uniform":
        rs = np.random.RandomState(s)
        arr = rs.random_sample(n)
    elif gen == "numpy_legacy:normal_ws1":
        rs = np.random.RandomState(s)
        rs.randint(0, 2)
        arr = rs.standard_normal(n)
    elif gen == "numpy_legacy:uniform_ws1":
        rs = np.random.RandomState(s)
        rs.randint(0, 2)
        arr = rs.random_sample(n)
    elif gen == "numpy_pcg64:normal":
        rng = np.random.default_rng(s)
        arr = rng.standard_normal(n)
    elif gen == "numpy_pcg64:uniform":
        rng = np.random.default_rng(s)
        arr = rng.random(n)
    elif gen == "numpy_mt19937:normal":
        rng = np.random.Generator(np.random.MT19937(s))
        arr = rng.standard_normal(n)
    elif gen == "numpy_mt19937:uniform":
        rng = np.random.Generator(np.random.MT19937(s))
        arr = rng.random(n)
    elif gen == "python_random:random":
        pr = random.Random(s)
        arr = np.fromiter((pr.random() for _ in range(n)), dtype=np.float64, count=n)
    elif gen == "python_random:gauss":
        pr = random.Random(s)
        arr = np.fromiter((pr.gauss(0.0, 1.0) for _ in range(n)), dtype=np.float64, count=n)
    elif gen == "python_random:normalvariate":
        pr = random.Random(s)
        arr = np.fromiter((pr.normalvariate(0.0, 1.0) for _ in range(n)), dtype=np.float64, count=n)
    elif gen == "stata_mt64:uniform":
        arr = _stata_mt64_uniform(s, n)
    elif gen == "stata_mt64:invnormal":
        u = np.clip(_stata_mt64_uniform(s, n), 1e-15, 1.0 - 1e-15)
        arr = np.asarray(stats.norm.ppf(u), dtype=np.float64)
    elif gen == "stata_kiss32:uniform":
        arr = _stata_kiss32_uniform(s, n)
    elif gen == "stata_kiss32:invnormal":
        u = np.clip(_stata_kiss32_uniform(s, n), 1e-15, 1.0 - 1e-15)
        arr = np.asarray(stats.norm.ppf(u), dtype=np.float64)
    else:
        raise ValueError(f"Unsupported PRNG generator {generator!r}")

    arr = np.asarray(arr, dtype=np.float64)
    arr.setflags(write=False)
    return arr


def _infer_token_decimals(token: str) -> int:
    s = fix_mojibake_math(token).strip().replace(",", "")
    if "e" in s.lower():
        mantissa, exp_part = s.lower().split("e", 1)
        exp = int(exp_part)
        frac = len(mantissa.split(".", 1)[1]) if "." in mantissa else 0
        return max(0, frac - exp)
    if "." in s:
        return len(s.split(".", 1)[1])
    return 0


def _parse_observed_values(
    values: list[Any],
    *,
    decimals: int | None = None,
    tolerance: float | None = None,
) -> tuple[np.ndarray, np.ndarray, list[str]]:
    """Parse float array, half-ULP tolerances, and display strings from values."""
    parsed: list[float] = []
    half_steps: list[float] = []
    labels: list[str] = []

    for item in values:
        if isinstance(item, (int, float)) and not isinstance(item, bool):
            val = float(item)
            if not math.isfinite(val):
                raise ValueError(f"Non-finite value in sequence: {item!r}")
            parsed.append(val)
            if tolerance is not None:
                half_steps.append(float(tolerance))
            elif decimals is not None:
                half_steps.append(0.5 * (10.0 ** (-int(decimals))))
            elif isinstance(item, int):
                half_steps.append(0.5)
            else:
                half_steps.append(1e-4)
            labels.append(str(item))
        else:
            raw = fix_mojibake_math(str(item)).strip()
            clean = raw.replace(",", "")
            val = float(clean)
            if not math.isfinite(val):
                raise ValueError(f"Non-finite string token in sequence: {item!r}")
            parsed.append(val)
            if tolerance is not None:
                half_steps.append(float(tolerance))
            elif decimals is not None:
                half_steps.append(0.5 * (10.0 ** (-int(decimals))))
            else:
                dec = _infer_token_decimals(raw)
                half_steps.append(0.5 * (10.0 ** (-dec)))
            labels.append(raw)

    return np.asarray(parsed, dtype=np.float64), np.asarray(half_steps, dtype=np.float64), labels


def _roundest_affine_params(
    y: np.ndarray,
    w: np.ndarray,
    half_steps: np.ndarray,
    a_ols: float,
    b_ols: float,
) -> tuple[float, float]:
    """Choose the simplest decimal (a, b) that stays inside half-ULP bounds, refined via LP minimax if needed."""
    best_a, best_b = float(a_ols), float(b_ols)
    for dec in range(0, 7):
        ca = round(float(a_ols), dec)
        cb = round(float(b_ols), dec)
        if cb == 0.0:
            continue
        ulp_ratio = np.max(np.abs(y - (ca + cb * w)) / half_steps)
        if ulp_ratio <= 1.05:
            return ca, cb
    ols_ratio = float(np.max(np.abs(y - (best_a + best_b * w)) / half_steps))
    if 1.05 < ols_ratio <= 2.5:
        design = np.column_stack([np.ones_like(w), w])
        lp_coef = _minimax_linprog_fit(design, y, half_steps)
        if lp_coef is not None and abs(float(lp_coef[1])) > 1e-12:
            lp_ratio = float(np.max(np.abs(y - (design @ lp_coef)) / half_steps))
            if lp_ratio < ols_ratio:
                best_a, best_b = float(lp_coef[0]), float(lp_coef[1])
    return round(best_a, 8), round(best_b, 8)


def _minimax_linprog_fit(design: np.ndarray, y: np.ndarray, half_steps: np.ndarray) -> np.ndarray | None:
    """Solve minimax normalized-residual fit min t s.t. |y - design @ c| <= t * half_steps."""
    k = design.shape[1]
    c_obj = np.zeros(k + 1, dtype=np.float64)
    c_obj[-1] = 1.0
    hs = half_steps.reshape(-1, 1)
    a_pos = np.hstack([design, -hs])
    a_neg = np.hstack([-design, -hs])
    a_ub = np.vstack([a_pos, a_neg])
    b_ub = np.concatenate([y, -y])
    bounds = [(None, None)] * k + [(0.0, None)]
    res = optimize.linprog(c_obj, A_ub=a_ub, b_ub=b_ub, bounds=bounds, method="highs")
    if res.success and res.x is not None:
        return np.asarray(res.x[:k], dtype=np.float64)
    return None


def _format_replay_call(generator: str, seed: int, offset: int, n: int, a: float, b: float) -> str:
    """Return a zero-dependency deterministic replay snippet for the matched block."""
    if generator.startswith("numpy_legacy:"):
        method = "standard_normal" if "normal" in generator else "random_sample"
        skip_line = "rng.randint(0, 2); " if "_ws1" in generator else ""
        return (
            f"rng = np.random.RandomState({seed}); {skip_line}"
            f"z = rng.{method}({offset + n})[{offset}:]; y = {a!r} + {b!r} * z"
        )
    if generator.startswith("numpy_pcg64:"):
        method = "standard_normal" if "normal" in generator else "random"
        return (
            f"rng = np.random.default_rng({seed}); "
            f"z = rng.{method}({offset + n})[{offset}:]; y = {a!r} + {b!r} * z"
        )
    if generator.startswith("numpy_mt19937:"):
        method = "standard_normal" if "normal" in generator else "random"
        return (
            f"rng = np.random.Generator(np.random.MT19937({seed})); "
            f"z = rng.{method}({offset + n})[{offset}:]; y = {a!r} + {b!r} * z"
        )
    if generator.startswith("python_random:"):
        fn = generator.split(":", 1)[1]
        call = f"rng.{fn}(0.0, 1.0)" if fn in ("gauss", "normalvariate") else "rng.random()"
        return (
            f"rng = random.Random({seed}); "
            f"z = np.array([{call} for _ in range({offset + n})])[{offset}:]; y = {a!r} + {b!r} * z"
        )
    return (
        f"z = generate_stream({generator!r}, {seed}, {offset + n})[{offset}:]; "
        f"y = {a!r} + {b!r} * z"
    )


def _compute_evidence_bits(
    target_for_spread: np.ndarray,
    residuals: np.ndarray,
    half_steps: np.ndarray,
    fitted_params: int,
    search_space_size: int,
) -> tuple[float, float]:
    """Compute information-theoretic evidence bits and excess bits over search space."""
    n = len(target_for_spread)
    df = max(n - fitted_params, 0)
    if df == 0:
        return 0.0, -math.log2(max(search_space_size, 1))
    spread = max(float(np.ptp(target_for_spread)), 4.0 * float(np.std(target_for_spread)), 1e-12)
    eff_widths = 2.0 * np.maximum(np.abs(residuals), half_steps)
    per_point_bits = -np.log2(np.clip(eff_widths / spread, 1e-12, 1.0))
    # Drop the `fitted_params` highest-bit points so fitted DOFs cannot donate evidence bits.
    sorted_bits = np.sort(per_point_bits)
    evidence_bits = float(np.sum(sorted_bits[:df]))
    excess_bits = evidence_bits - math.log2(max(float(search_space_size), 1.0))
    return round(evidence_bits, 2), round(excess_bits, 2)


def _fit_affine_window(
    y: np.ndarray,
    half_steps: np.ndarray,
    labels: list[str],
    generator: str,
    seed: int,
    offset: int,
    search_space_size: int,
    margin_bits: float,
    max_ulp_tolerance: float,
    simulation_or_jitter_disclosed: bool,
    is_jitter_axis: bool,
) -> dict[str, Any]:
    n = len(y)
    stream = generate_stream(generator, int(seed), int(offset) + n)
    w = stream[int(offset) : int(offset) + n]

    w_std = float(np.std(w))
    y_std = float(np.std(y))
    if w_std <= 1e-12 or y_std <= 1e-12:
        raise ValueError("Degenerate zero-variance sequence cannot support affine RNG matching.")

    w_c = w - float(np.mean(w))
    y_c = y - float(np.mean(y))
    b_ols = float(np.dot(w_c, y_c) / np.dot(w_c, w_c))
    a_ols = float(np.mean(y) - b_ols * np.mean(w))
    r_val = float(np.dot(w_c, y_c) / (math.sqrt(float(np.dot(w_c, w_c))) * math.sqrt(float(np.dot(y_c, y_c)))))

    if abs(b_ols) <= 1e-12:
        a_fit, b_fit = a_ols, b_ols
    else:
        a_fit, b_fit = _roundest_affine_params(y, w, half_steps, a_ols, b_ols)

    pred = a_fit + b_fit * w
    residuals = y - pred
    ulp_ratios = np.abs(residuals) / half_steps
    max_abs_err = float(np.max(np.abs(residuals)))
    max_ulp_err = float(np.max(ulp_ratios))
    frac_within_half = float(np.mean(ulp_ratios <= max_ulp_tolerance))

    ev_bits, ex_bits = _compute_evidence_bits(
        y,
        residuals,
        half_steps,
        fitted_params=2,
        search_space_size=search_space_size,
    )

    benign = bool(simulation_or_jitter_disclosed or is_jitter_axis)
    matched = (
        abs(b_fit) > 1e-12
        and abs(r_val) >= 0.999
        and max_ulp_err <= max_ulp_tolerance
        and ex_bits >= float(margin_bits)
    )
    verdict_code = "SEEDED_RNG_DATA_GENERATION" if (matched and not benign) else "REPRODUCED_CLEAN"

    rows = [
        {
            "index": i,
            "stream_offset": int(offset) + i,
            "published_token": labels[i],
            "published": float(y[i]),
            "generated": float(pred[i]),
            "abs_diff": float(abs(residuals[i])),
            "half_step_ratio": float(ulp_ratios[i]),
        }
        for i in range(min(n, 25))
    ]
    return {
        "check_type": "seeded_rng_forensics",
        "mode": "affine",
        "feasible": True,
        "verdict_code": verdict_code,
        "matched": bool(matched),
        "benign_disclosure": benign,
        "generator": generator,
        "seed": int(seed),
        "offset": int(offset),
        "n": int(n),
        "affine_a": float(a_fit),
        "affine_b": float(b_fit),
        "roundest_params": {"a": float(a_fit), "b": float(b_fit)},
        "pearson_r": round(r_val, 7),
        "evidence_bits": ev_bits,
        "excess_bits": ex_bits,
        "margin_bits": float(margin_bits),
        "max_abs_error": max_abs_err,
        "max_ulp_error": round(max_ulp_err, 5),
        "fraction_within_half_step": round(frac_within_half, 5),
        "replay_call": _format_replay_call(generator, int(seed), int(offset), n, float(a_fit), float(b_fit)),
        "published_vs_generated": rows,
    }


def _poly_design(x: np.ndarray, degree: int) -> np.ndarray:
    """Centered and scaled Vandermonde matrix [1, x_norm, ..., x_norm^degree]."""
    x = np.asarray(x, dtype=np.float64)
    span = max(float(np.ptp(x)), 1.0)
    xn = (x - float(np.mean(x))) / (0.5 * span)
    return np.column_stack([xn**d for d in range(degree + 1)])


def _fit_trend_window(
    y: np.ndarray,
    x: np.ndarray,
    half_steps: np.ndarray,
    labels: list[str],
    generator: str,
    seed: int,
    offset: int,
    search_space_size: int,
    margin_bits: float,
    max_ulp_tolerance: float,
    simulation_or_jitter_disclosed: bool,
    is_jitter_axis: bool,
) -> dict[str, Any]:
    n = len(y)
    stream = generate_stream(generator, int(seed), int(offset) + n)
    w = stream[int(offset) : int(offset) + n]

    best: dict[str, Any] | None = None
    for degree in (1, 2, 3):
        if n <= degree + 3:
            continue
        b_mat = _poly_design(x, degree)
        design = np.column_stack([b_mat, w])
        coef, *_ = np.linalg.lstsq(design, y, rcond=None)
        pred = design @ coef
        residuals = y - pred
        ulp_ratios = np.abs(residuals) / half_steps
        max_ulp_err = float(np.max(ulp_ratios))
        if 1.05 < max_ulp_err <= 2.5:
            lp_coef = _minimax_linprog_fit(design, y, half_steps)
            if lp_coef is not None:
                lp_pred = design @ lp_coef
                lp_res = y - lp_pred
                lp_ulp = np.abs(lp_res) / half_steps
                if float(np.max(lp_ulp)) < max_ulp_err:
                    coef = lp_coef
                    pred = lp_pred
                    residuals = lp_res
                    ulp_ratios = lp_ulp
                    max_ulp_err = float(np.max(ulp_ratios))
        noise_scale = float(coef[-1])

        # Detrend y with B_mat to measure evidence bits against the non-trend spread.
        c_y, *_ = np.linalg.lstsq(b_mat, y, rcond=None)
        y_det = y - (b_mat @ c_y)
        c_w, *_ = np.linalg.lstsq(b_mat, w, rcond=None)
        w_det = w - (b_mat @ c_w)
        denom = math.sqrt(float(np.dot(y_det, y_det))) * math.sqrt(float(np.dot(w_det, w_det)))
        r_det = float(np.dot(y_det, w_det) / denom) if denom > 1e-12 else 0.0

        max_abs_err = float(np.max(np.abs(residuals)))
        ev_bits, ex_bits = _compute_evidence_bits(
            y_det,
            residuals,
            half_steps,
            fitted_params=degree + 2,
            search_space_size=search_space_size,
        )
        candidate = {
            "degree": degree,
            "noise_scale": round(noise_scale, 8),
            "poly_coefs": [round(float(c), 8) for c in coef[:-1]],
            "r_det": r_det,
            "pred": pred,
            "residuals": residuals,
            "ulp_ratios": ulp_ratios,
            "max_ulp_err": max_ulp_err,
            "max_abs_err": max_abs_err,
            "ev_bits": ev_bits,
            "ex_bits": ex_bits,
        }
        if max_ulp_err <= max_ulp_tolerance and abs(noise_scale) > 1e-12 and abs(r_det) >= 0.999:
            best = candidate
            break
        if best is None or candidate["max_ulp_err"] < best["max_ulp_err"]:
            best = candidate

    if best is None:
        raise ValueError("Trend-plus-noise check requires more points than fitted polynomial parameters.")

    benign = bool(simulation_or_jitter_disclosed or is_jitter_axis)
    matched = (
        abs(best["noise_scale"]) > 1e-12
        and abs(best["r_det"]) >= 0.999
        and best["max_ulp_err"] <= max_ulp_tolerance
        and best["ex_bits"] >= float(margin_bits)
    )
    verdict_code = "SEEDED_RNG_DATA_GENERATION" if (matched and not benign) else "REPRODUCED_CLEAN"
    rows = [
        {
            "index": i,
            "stream_offset": int(offset) + i,
            "published_token": labels[i],
            "published": float(y[i]),
            "generated": float(best["pred"][i]),
            "abs_diff": float(abs(best["residuals"][i])),
            "half_step_ratio": float(best["ulp_ratios"][i]),
        }
        for i in range(min(n, 25))
    ]
    return {
        "check_type": "seeded_rng_forensics",
        "mode": "trend",
        "feasible": True,
        "verdict_code": verdict_code,
        "matched": bool(matched),
        "benign_disclosure": benign,
        "generator": generator,
        "seed": int(seed),
        "offset": int(offset),
        "n": int(n),
        "trend_degree": int(best["degree"]),
        "affine_a": float(best["poly_coefs"][0]),
        "affine_b": float(best["noise_scale"]),
        "poly_coefs": best["poly_coefs"],
        "pearson_r": round(float(best["r_det"]), 7),
        "evidence_bits": best["ev_bits"],
        "excess_bits": best["ex_bits"],
        "margin_bits": float(margin_bits),
        "max_abs_error": best["max_abs_err"],
        "max_ulp_error": round(best["max_ulp_err"], 5),
        "fraction_within_half_step": round(float(np.mean(best["ulp_ratios"] <= max_ulp_tolerance)), 5),
        "replay_call": (
            f"x_norm=(x-mean(x))/(0.5*ptp(x)); trend=poly(deg={best['degree']}, coefs={best['poly_coefs']}); "
            + _format_replay_call(generator, int(seed), int(offset), n, 0.0, float(best["noise_scale"]))
        ),
        "published_vs_generated": rows,
    }


def _quantize_ratio_angle(num: float, den: float, buckets: int = 512) -> int:
    ang = math.atan2(num, den)  # in [-pi, pi]
    frac = (ang + math.pi) / (2.0 * math.pi)
    q = int(math.floor(frac * buckets))
    return max(0, min(buckets - 1, q))


@lru_cache(maxsize=1)
def _build_shortlist_index() -> tuple[dict[tuple[int, int], list[tuple[int, int]]], list[tuple[str, int, np.ndarray]]]:
    """Build an in-memory 4-point affine-invariant angle-pair index over shortlist streams."""
    streams: list[tuple[str, int, np.ndarray]] = []
    for gen in SHORTLIST_GENERATORS:
        for seed in SHORTLIST_SEEDS:
            arr = generate_stream(gen, seed, SHORTLIST_STREAM_LENGTH)
            streams.append((gen, seed, arr))

    buckets: dict[tuple[int, int], list[tuple[int, int]]] = defaultdict(list)
    for s_idx, (_, _, arr) in enumerate(streams):
        d = np.diff(arr)
        for offset in range(SHORTLIST_STREAM_LENGTH - 3):
            d0, d1, d2 = float(d[offset]), float(d[offset + 1]), float(d[offset + 2])
            if abs(d0) < 1e-9 or abs(d1) < 1e-9:
                continue
            q1 = _quantize_ratio_angle(d1, d0)
            q2 = _quantize_ratio_angle(d2, d1)
            buckets[(q1, q2)].append((s_idx, offset))
    return dict(buckets), streams


def _find_clean_quad_pos(y: np.ndarray, half_steps: np.ndarray) -> int | None:
    """Return the first index i with well-separated consecutive differences for fingerprinting."""
    d = np.diff(y)
    min_d = np.maximum(half_steps[:-1], half_steps[1:]) * 12.0 + 1e-6
    for i in range(len(y) - 3):
        if abs(d[i]) >= min_d[i] and abs(d[i + 1]) >= min_d[i + 1]:
            return i
    return None


def _correlation_scan_streams(
    y: np.ndarray,
    candidate_streams: list[tuple[str, int, np.ndarray]],
    top_k: int = 8,
    min_abs_r: float = 0.995,
) -> list[tuple[int, int, float]]:
    """Vectorized sliding Pearson correlation against a list of streams."""
    n = len(y)
    y_c = y - float(np.mean(y))
    y_norm = float(np.linalg.norm(y_c))
    if y_norm <= 1e-12:
        return []
    y_u = y_c / y_norm

    hits: list[tuple[float, int, int]] = []
    for s_idx, (_, _, arr) in enumerate(candidate_streams):
        if len(arr) < n:
            continue
        win = np.lib.stride_tricks.sliding_window_view(arr, n)
        means = win.mean(axis=1, keepdims=True)
        centered = win - means
        norms = np.linalg.norm(centered, axis=1)
        valid = norms > 1e-12
        corrs = np.zeros(len(win), dtype=np.float64)
        corrs[valid] = (centered[valid] @ y_u) / norms[valid]
        abs_corrs = np.abs(corrs)
        best_off = int(np.argmax(abs_corrs))
        best_r = float(abs_corrs[best_off])
        if best_r >= min_abs_r:
            hits.append((best_r, s_idx, best_off))
    hits.sort(reverse=True)
    return [(s_idx, off, r) for r, s_idx, off in hits[:top_k]]


def scan_sequences_for_seeded_rng(
    sequences: list[dict[str, Any]],
    *,
    margin_bits: float = 12.0,
    max_ulp_tolerance: float = 1.05,
    include_coarse_correlation: bool = True,
) -> list[dict[str, Any]]:
    """Screen extracted numeric sequences against the shortlist PRNG streams on CPU."""
    index_buckets, streams = _build_shortlist_index()
    search_space = len(streams) * SHORTLIST_STREAM_LENGTH
    findings: list[dict[str, Any]] = []

    for seq in sequences:
        raw_vals = list(seq.get("values") or [])
        if len(raw_vals) < 8:
            continue
        try:
            y, half_steps, labels = _parse_observed_values(
                raw_vals,
                decimals=seq.get("decimals"),
                tolerance=seq.get("tolerance"),
            )
        except Exception:
            continue
        if len(np.unique(np.round(y, 12))) < 5 or float(np.std(y)) <= 1e-12:
            continue

        n = len(y)
        candidates: list[tuple[int, int]] = []
        seen_cand: set[tuple[int, int]] = set()
        quad_pos = _find_clean_quad_pos(y, half_steps)
        if quad_pos is not None:
            d0 = float(y[quad_pos + 1] - y[quad_pos])
            d1 = float(y[quad_pos + 2] - y[quad_pos + 1])
            d2 = float(y[quad_pos + 3] - y[quad_pos + 2])
            q1 = _quantize_ratio_angle(d1, d0)
            q2 = _quantize_ratio_angle(d2, d1)
            # Check exact bucket first, then 3x3 neighborhood.
            offsets_order = [(0, 0)] + [(dq1, dq2) for dq1 in (-1, 0, 1) for dq2 in (-1, 0, 1) if (dq1, dq2) != (0, 0)]
            for dq1, dq2 in offsets_order:
                key = ((q1 + dq1) % 512, (q2 + dq2) % 512)
                for s_idx, off in index_buckets.get(key, ()):
                    start_off = off - quad_pos
                    if 0 <= start_off and start_off + n <= SHORTLIST_STREAM_LENGTH:
                        pair = (s_idx, start_off)
                        if pair not in seen_cand:
                            seen_cand.add(pair)
                            candidates.append(pair)

        def _eval_candidates(cands: list[tuple[int, int]]) -> dict[str, Any] | None:
            best_local: dict[str, Any] | None = None
            for s_idx, start_off in cands:
                gen, seed, arr = streams[s_idx]
                w = arr[start_off : start_off + n]
                if abs(float(np.corrcoef(w, y)[0, 1])) < 0.99:
                    continue
                try:
                    res = _fit_affine_window(
                        y,
                        half_steps,
                        labels,
                        generator=gen,
                        seed=seed,
                        offset=start_off,
                        search_space_size=search_space,
                        margin_bits=margin_bits,
                        max_ulp_tolerance=max_ulp_tolerance,
                        simulation_or_jitter_disclosed=False,
                        is_jitter_axis=bool(seq.get("is_jitter_axis", False)),
                    )
                except Exception:
                    continue
                if res["matched"] and (best_local is None or res["excess_bits"] > best_local["excess_bits"]):
                    best_local = res
            return best_local

        best_res = _eval_candidates(candidates[:256])

        # Fallback to vectorized sliding correlation when fingerprint buckets did not yield an affine hit.
        if best_res is None and include_coarse_correlation:
            corr_cands = [
                (s_idx, start_off)
                for s_idx, start_off, _ in _correlation_scan_streams(y, streams, top_k=8, min_abs_r=0.995)
            ]
            best_res = _eval_candidates(corr_cands)

        # If affine didn't hit and covariate is present (or index trend requested), run trend scan.
        if best_res is None and (seq.get("covariate") is not None or seq.get("check_trend")):
            cov = seq.get("covariate")
            x = np.asarray(cov, dtype=np.float64) if cov is not None else np.arange(n, dtype=np.float64)
            if len(x) == n and n >= 10:
                b_mat = _poly_design(x, 3)
                c_y, *_ = np.linalg.lstsq(b_mat, y, rcond=None)
                y_det = y - (b_mat @ c_y)
                if float(np.std(y_det)) > 1e-12:
                    for s_idx, start_off, _ in _correlation_scan_streams(y_det, streams, top_k=6, min_abs_r=0.92):
                        gen, seed, _ = streams[s_idx]
                        try:
                            res_t = _fit_trend_window(
                                y,
                                x,
                                half_steps,
                                labels,
                                generator=gen,
                                seed=seed,
                                offset=start_off,
                                search_space_size=search_space,
                                margin_bits=margin_bits,
                                max_ulp_tolerance=max_ulp_tolerance,
                                simulation_or_jitter_disclosed=False,
                                is_jitter_axis=bool(seq.get("is_jitter_axis", False)),
                            )
                        except Exception:
                            continue
                        if res_t["matched"] and (best_res is None or res_t["excess_bits"] > best_res["excess_bits"]):
                            best_res = res_t

        if best_res is not None:
            best_res["sequence_label"] = str(seq.get("label") or "")
            best_res["source_kind"] = str(seq.get("source_kind") or "")
            best_res["is_jitter_axis"] = bool(seq.get("is_jitter_axis", False))
            findings.append(best_res)

    findings.sort(key=lambda r: r.get("excess_bits", 0.0), reverse=True)
    return findings


def scan_vector_axes_with_jitter_pivot(
    panel_axes: list[dict[str, Any]],
    *,
    pivot_search_length: int = 8192,
    margin_bits: float = 10.0,
    max_ulp_tolerance: float = 1.05,
) -> dict[str, Any]:
    """Scan plot axes; if a jitter axis hits a PRNG seed, pivot that seed onto sibling data axes."""
    jitter_axes = [ax for ax in panel_axes if ax.get("is_jitter_axis")]
    data_axes = [ax for ax in panel_axes if not ax.get("is_jitter_axis")]

    # Step 1: check jitter axes first via explicit hints or shortlist scan.
    jitter_hits: list[dict[str, Any]] = []
    discovered_pairs: list[tuple[str, int]] = []
    for jax in jitter_axes:
        if jax.get("known_generator") and jax.get("known_seed") is not None:
            cand_gen = str(jax["known_generator"])
            cand_seed = int(jax["known_seed"])
            y, hs, labels = _parse_observed_values(
                list(jax.get("values") or []),
                decimals=jax.get("decimals"),
                tolerance=jax.get("tolerance"),
            )
            arr = generate_stream(cand_gen, cand_seed, pivot_search_length)
            corr_hits = _correlation_scan_streams(y, [(cand_gen, cand_seed, arr)], top_k=2, min_abs_r=0.995)
            for _, off, _ in corr_hits:
                res = _fit_affine_window(
                    y,
                    hs,
                    labels,
                    generator=cand_gen,
                    seed=cand_seed,
                    offset=off,
                    search_space_size=pivot_search_length,
                    margin_bits=margin_bits,
                    max_ulp_tolerance=max_ulp_tolerance,
                    simulation_or_jitter_disclosed=False,
                    is_jitter_axis=True,
                )
                if res["matched"]:
                    res["sequence_label"] = str(jax.get("label") or "")
                    res["tier"] = 3
                    jitter_hits.append(res)
                    discovered_pairs.append((cand_gen, cand_seed))
        else:
            for hit in scan_sequences_for_seeded_rng([jax], margin_bits=margin_bits, max_ulp_tolerance=max_ulp_tolerance):
                hit["tier"] = 3
                jitter_hits.append(hit)
                discovered_pairs.append((hit["generator"], int(hit["seed"])))

    # Expand related family streams for any discovered seed (e.g. jitter used uniform -> data uses normal)
    family_map = {
        "numpy_legacy": ("numpy_legacy:normal", "numpy_legacy:uniform", "numpy_legacy:normal_ws1", "numpy_legacy:uniform_ws1"),
        "numpy_pcg64": ("numpy_pcg64:normal", "numpy_pcg64:uniform"),
        "numpy_mt19937": ("numpy_mt19937:normal", "numpy_mt19937:uniform"),
        "python_random": ("python_random:random", "python_random:gauss", "python_random:normalvariate"),
        "stata_mt64": ("stata_mt64:uniform", "stata_mt64:invnormal"),
        "stata_kiss32": ("stata_kiss32:uniform", "stata_kiss32:invnormal"),
    }
    pivot_streams: list[tuple[str, int, np.ndarray]] = []
    seen_gs: set[tuple[str, int]] = set()
    for gen, seed in discovered_pairs:
        fam = gen.split(":", 1)[0]
        for fg in family_map.get(fam, (gen,)):
            if (fg, seed) not in seen_gs:
                seen_gs.add((fg, seed))
                pivot_streams.append((fg, seed, generate_stream(fg, seed, pivot_search_length)))

    data_hits: list[dict[str, Any]] = []
    # First search data axes using pivoted streams (smaller seed space & deeper offset range)
    for dax in data_axes:
        try:
            y, hs, labels = _parse_observed_values(
                list(dax.get("values") or []),
                decimals=dax.get("decimals"),
                tolerance=dax.get("tolerance"),
            )
        except Exception:
            continue
        if len(y) < 8:
            continue
        found_pivot = False
        if pivot_streams:
            for s_idx, off, _ in _correlation_scan_streams(y, pivot_streams, top_k=3, min_abs_r=0.996):
                gen, seed, _ = pivot_streams[s_idx]
                try:
                    res = _fit_affine_window(
                        y,
                        hs,
                        labels,
                        generator=gen,
                        seed=seed,
                        offset=off,
                        search_space_size=len(pivot_streams) * pivot_search_length,
                        margin_bits=margin_bits,
                        max_ulp_tolerance=max_ulp_tolerance,
                        simulation_or_jitter_disclosed=False,
                        is_jitter_axis=False,
                    )
                except Exception:
                    continue
                if res["matched"]:
                    res["sequence_label"] = str(dax.get("label") or "")
                    res["pivoted_from_jitter"] = True
                    res["tier"] = 1 if len(y) >= 20 and res["excess_bits"] >= 30.0 else 2
                    data_hits.append(res)
                    found_pivot = True
                    break
        if not found_pivot:
            for hit in scan_sequences_for_seeded_rng([dax], margin_bits=margin_bits, max_ulp_tolerance=max_ulp_tolerance):
                hit["pivoted_from_jitter"] = False
                hit["tier"] = 1 if len(y) >= 20 and hit["excess_bits"] >= 30.0 else 2
                data_hits.append(hit)

    return {
        "jitter_hits_tier3": jitter_hits,
        "data_hits": data_hits,
        "discovered_seeds": [{"generator": g, "seed": s} for g, s in discovered_pairs],
    }


def _extract_cell_pair(cell_text: str) -> tuple[str | None, str | None]:
    """Extract leading number token and optional secondary number after ± or '('."""
    s = " ".join(fix_mojibake_math(cell_text).split())
    if not s or CENSORED_OR_RANGE_RE.search(s):
        return None, None

    primary: str | None = None
    secondary: str | None = None

    m_pm = re.match(
        r"^\s*([+-]?(?:\d{1,3}(?:,\d{3})+|\d+)(?:\.\d+)?)\s*±\s*([+-]?(?:\d{1,3}(?:,\d{3})+|\d+)(?:\.\d+)?)",
        s,
    )
    if m_pm:
        return m_pm.group(1), m_pm.group(2)

    m_paren = re.match(
        r"^\s*([+-]?(?:\d{1,3}(?:,\d{3})+|\d+)(?:\.\d+)?)\s*\(\s*([+-]?(?:\d{1,3}(?:,\d{3})+|\d+)(?:\.\d+)?)\s*%?\s*\)",
        s,
    )
    if m_paren:
        return m_paren.group(1), m_paren.group(2)

    m_lead = re.match(r"^\s*([+-]?(?:\d{1,3}(?:,\d{3})+|\d+)(?:\.\d+)?)(?:\s|$)", s)
    if m_lead:
        primary = m_lead.group(1)
    return primary, secondary


def _expand_xhtml_table(table_el: etree._Element) -> list[list[str]]:
    """Expand an HTML/XHTML table element respecting rowspan and colspan."""
    grid: dict[tuple[int, int], str] = {}
    max_r = 0
    max_c = 0
    r_idx = 0
    for tr in table_el.xpath(".//*[local-name()='tr']"):
        c_idx = 0
        for cell in tr:
            tag = etree.QName(cell).localname.lower() if isinstance(cell.tag, str) else ""
            if tag not in ("td", "th"):
                continue
            while (r_idx, c_idx) in grid:
                c_idx += 1
            try:
                rs = max(1, int(cell.get("rowspan") or 1))
            except ValueError:
                rs = 1
            try:
                cs = max(1, int(cell.get("colspan") or 1))
            except ValueError:
                cs = 1
            txt = " ".join("".join(cell.itertext()).split())
            for dr in range(rs):
                for dc in range(cs):
                    grid[(r_idx + dr, c_idx + dc)] = txt
                    max_r = max(max_r, r_idx + dr + 1)
                    max_c = max(max_c, c_idx + dc + 1)
            c_idx += cs
        r_idx += 1

    rows: list[list[str]] = []
    for r in range(max_r):
        rows.append([grid.get((r, c), "") for c in range(max_c)])
    return rows


def extract_jats_numeric_sequences(xml_bytes: bytes) -> dict[str, Any]:
    """Extract numeric sequences (primary and dual ±/( ) columns) and simulation disclosure flag."""
    parser = etree.XMLParser(resolve_entities=False, no_network=True, recover=True)
    root = etree.fromstring(xml_bytes, parser=parser)
    if root is None:
        return {"simulation_context_detected": False, "sequences": []}

    full_txt = fix_mojibake_math(" ".join("".join(root.itertext()).split()))
    sim_detected = bool(SIMULATION_DISCLOSURE_RE.search(full_txt))

    sequences: list[dict[str, Any]] = []
    for t_idx, twrap in enumerate(root.xpath(".//*[local-name()='table-wrap']"), 1):
        label_el = twrap.xpath("./*[local-name()='label']")
        t_label = " ".join("".join(label_el[0].itertext()).split()) if label_el else f"Table {t_idx}"
        cap_txt = fix_mojibake_math(
            " ".join(" ".join(c.itertext()) for c in twrap.xpath("./*[local-name()='caption']"))
        )
        t_sim = sim_detected and bool(SIMULATION_DISCLOSURE_RE.search(cap_txt))

        for sub_idx, tbl in enumerate(twrap.xpath(".//*[local-name()='table']"), 1):
            grid = _expand_xhtml_table(tbl)
            if len(grid) < 8:
                continue
            ncols = max(len(r) for r in grid)
            # Determine body start after any leading all-header rows
            body_rows = grid[1:] if len(grid) > 8 else grid
            for c_idx in range(ncols):
                prim: list[str] = []
                sec: list[str] = []
                nonempty = 0
                for row in body_rows:
                    cell_txt = row[c_idx] if c_idx < len(row) else ""
                    if cell_txt.strip():
                        nonempty += 1
                    p_tok, s_tok = _extract_cell_pair(cell_txt)
                    if p_tok is not None:
                        prim.append(p_tok)
                    if s_tok is not None:
                        sec.append(s_tok)
                if len(prim) >= 8 and len(set(prim)) >= 5 and len(prim) * 2 > max(nonempty, 1):
                    sequences.append(
                        {
                            "label": f"{t_label}.sub{sub_idx}.col{c_idx + 1}.primary",
                            "source_kind": "jats_xml",
                            "values": prim,
                            "table_sim_disclosed": t_sim,
                        }
                    )
                if len(sec) >= 8 and len(set(sec)) >= 5 and len(sec) * 2 > max(nonempty, 1):
                    sequences.append(
                        {
                            "label": f"{t_label}.sub{sub_idx}.col{c_idx + 1}.secondary",
                            "source_kind": "jats_xml",
                            "values": sec,
                            "table_sim_disclosed": t_sim,
                        }
                    )

    return {
        "simulation_context_detected": sim_detected,
        "sequences": sequences,
    }


def scan_jats_and_supplements_for_seeded_rng(
    xml_bytes: bytes,
    *,
    supplement_tables: list[dict[str, Any]] | None = None,
    margin_bits: float = 12.0,
) -> dict[str, Any]:
    """Run shortlist seeded-PRNG screening on JATS XML tables and optional supplementary tables."""
    extracted = extract_jats_numeric_sequences(xml_bytes)
    sequences = list(extracted["sequences"])

    for sup in supplement_tables or []:
        rows = sup.get("rows") or []
        fname = str(sup.get("filename") or "supplement")
        if len(rows) < 8:
            continue
        ncols = max(len(r) for r in rows)
        for c_idx in range(ncols):
            col_vals: list[str] = []
            for r in rows[1:]:
                if c_idx >= len(r):
                    continue
                tok = fix_mojibake_math(str(r[c_idx])).strip()
                if NUM_TOKEN_RE.match(tok):
                    col_vals.append(tok)
            if len(col_vals) >= 8:
                sequences.append(
                    {
                        "label": f"{fname}:col{c_idx + 1}",
                        "source_kind": "supplement_table",
                        "values": col_vals,
                        "table_sim_disclosed": False,
                    }
                )

    hits = scan_sequences_for_seeded_rng(sequences, margin_bits=margin_bits)
    return {
        "sequences_scanned": len(sequences),
        "simulation_context_detected": bool(extracted["simulation_context_detected"]),
        "total_flagged": len(hits),
        "hits": hits[:12],
    }


def verify_seeded_rng_forensics(mode: str = "affine", **kwargs: Any) -> dict[str, Any]:
    """Deterministic Gate-B entry point for verifying seeded-PRNG matches in published data."""
    m = str(mode or "affine").strip().lower()
    raw_vals = list(kwargs.get("values") or [])
    if not raw_vals:
        return {
            "check_type": "seeded_rng_forensics",
            "mode": m,
            "feasible": False,
            "verdict_code": "REPRODUCED_CLEAN",
            "reason": "empty_values",
        }

    decimals = kwargs.get("decimals")
    tolerance = kwargs.get("tolerance")
    margin_bits = float(kwargs.get("margin_bits", 10.0))
    max_ulp_tol = float(kwargs.get("max_ulp_tolerance", 1.05))
    sim_disclosed = bool(kwargs.get("simulation_or_jitter_disclosed", False))
    jitter_axis = bool(kwargs.get("is_jitter_axis", False))

    y, half_steps, labels = _parse_observed_values(raw_vals, decimals=decimals, tolerance=tolerance)
    n = len(y)

    if m == "affine":
        if n < 6:
            raise ValueError(f"affine verification requires at least 6 points, got {n}")
        generator = str(kwargs.get("generator") or "")
        seed = int(kwargs["seed"])
        offset = int(kwargs.get("offset", 0))
        search_space = int(kwargs.get("search_space_size", len(SHORTLIST_GENERATORS) * len(SHORTLIST_SEEDS) * SHORTLIST_STREAM_LENGTH))
        return _fit_affine_window(
            y,
            half_steps,
            labels,
            generator=generator,
            seed=seed,
            offset=offset,
            search_space_size=search_space,
            margin_bits=margin_bits,
            max_ulp_tolerance=max_ulp_tol,
            simulation_or_jitter_disclosed=sim_disclosed,
            is_jitter_axis=jitter_axis,
        )

    if m == "trend":
        if n < 10:
            raise ValueError(f"trend verification requires at least 10 points, got {n}")
        generator = str(kwargs.get("generator") or "")
        seed = int(kwargs["seed"])
        offset = int(kwargs.get("offset", 0))
        cov = kwargs.get("covariate")
        x = np.asarray(cov, dtype=np.float64) if cov is not None else np.arange(n, dtype=np.float64)
        if len(x) != n:
            raise ValueError(f"covariate length {len(x)} does not match values length {n}")
        search_space = int(kwargs.get("search_space_size", len(SHORTLIST_GENERATORS) * len(SHORTLIST_SEEDS) * SHORTLIST_STREAM_LENGTH))
        return _fit_trend_window(
            y,
            x,
            half_steps,
            labels,
            generator=generator,
            seed=seed,
            offset=offset,
            search_space_size=search_space,
            margin_bits=margin_bits,
            max_ulp_tolerance=max_ulp_tol,
            simulation_or_jitter_disclosed=sim_disclosed,
            is_jitter_axis=jitter_axis,
        )

    if m == "scan_and_verify":
        seq_entry: dict[str, Any] = {
            "label": str(kwargs.get("label") or "input_sequence"),
            "values": raw_vals,
            "decimals": decimals,
            "tolerance": tolerance,
            "covariate": kwargs.get("covariate"),
            "check_trend": kwargs.get("covariate") is not None or bool(kwargs.get("check_trend", False)),
            "is_jitter_axis": jitter_axis,
        }
        hits = scan_sequences_for_seeded_rng([seq_entry], margin_bits=margin_bits, max_ulp_tolerance=max_ulp_tol)
        if not hits:
            return {
                "check_type": "seeded_rng_forensics",
                "mode": "scan_and_verify",
                "feasible": True,
                "verdict_code": "REPRODUCED_CLEAN",
                "matched": False,
                "benign_disclosure": bool(sim_disclosed or jitter_axis),
                "n": int(n),
            }
        top = dict(hits[0])
        top["requested_mode"] = "scan_and_verify"
        if sim_disclosed or jitter_axis:
            top["verdict_code"] = "REPRODUCED_CLEAN"
            top["benign_disclosure"] = True
        return top

    raise ValueError(f"Unsupported seeded_rng_forensics mode {mode!r}")

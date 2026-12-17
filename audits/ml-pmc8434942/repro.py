import json
import math
import os
from pathlib import Path
import numpy as np
from PIL import Image
from scipy import ndimage, stats


def _find_cache_dir() -> Path:
    env_dir = os.environ.get("AUDIT_CACHE_DIR")
    if env_dir and Path(env_dir).is_dir():
        return Path(env_dir)
    here = Path(__file__).resolve()
    cand = here.parents[2] / ".desk" / "cache" / "ml-pmc8434942"
    if cand.is_dir():
        return cand
    return Path.cwd()


def _resolve_cached(cdir: Path, names: list[str]) -> Path:
    search_dirs = [cdir, Path.cwd()]
    fallback = Path(__file__).resolve().parents[2] / ".desk" / "cache" / "ml-pmc8434942"
    if fallback not in search_dirs:
        search_dirs.append(fallback)
    for d in search_dirs:
        if not d.is_dir():
            continue
        for n in names:
            p = d / n
            if p.is_file():
                return p
        # Also match _verified_<source_id>* if staged by verify_audit
        for p in d.iterdir():
            if not p.is_file():
                continue
            for n in names:
                stem = Path(n).stem.removeprefix("blob_")
                if p.name == n or stem in p.name:
                    return p
    raise FileNotFoundError(f"None of {names} found in {search_dirs}")


def _cluster_1d(vals: list[int]) -> list[float]:
    groups: list[list[int]] = []
    for v in vals:
        if not groups or v > groups[-1][-1] + 4:
            groups.append([v])
        else:
            groups[-1].append(v)
    return [float(np.mean(g)) for g in groups]


def analyze_fig5(img_path: Path) -> dict:
    img = np.array(Image.open(img_path).convert("RGB"))
    H, W, _ = img.shape
    dark = (img[:, :, 0] < 90) & (img[:, :, 1] < 90) & (img[:, :, 2] < 90)

    x_spine = 200 + int(np.argmax(dark[1200:1835, 200:220].sum(axis=0)))
    y_spine = 1750 + int(np.argmax(dark[1750:1860, 205:980].sum(axis=1)))

    v_rows = np.where(dark[1150 : y_spine + 5, x_spine])[0] + 1150
    ytick_rows = [y for y in range(1180, y_spine + 3) if img[y, x_spine + 3 : x_spine + 9].mean() < 160]
    xtick_cols = [x for x in range(x_spine - 1, 980) if img[y_spine - 8 : y_spine - 2, x].mean() < 160]
    yticks = _cluster_1d(ytick_rows)
    xticks = _cluster_1d(xtick_cols)

    y_slope, y_int, *_ = stats.linregress(yticks, [20.0, 15.0, 10.0, 5.0, 0.0])
    x_slope, x_int, *_ = stats.linregress(xticks, [0.7, 0.8, 0.9, 1.0, 1.1])

    # Extract Panel b scatter components (exclude legend box x > xticks[3]+40)
    y0, y1 = int(yticks[0]) - 20, int(y_spine) - 3
    x0, x1 = int(x_spine) + 3, int(xticks[3]) + 40
    roi = img[y0:y1, x0:x1].astype(float)
    lbl, ncomp = ndimage.label((roi.max(axis=2) - roi.min(axis=2)) > 30)

    dots = []
    for cid in range(1, ncomp + 1):
        subm = lbl == cid
        ys, xs = np.where(subm)
        if len(xs) < 60:
            continue
        rgb = roi[ys, xs].mean(axis=0).astype(int).tolist()
        if len(xs) <= 1500:
            cy = float(ys.mean()) + y0
            cx = float(xs.mean()) + x0
            dots.append({"auc": round(float(x_slope * cx + x_int), 4), "updrs": int(round(float(y_slope * cy + y_int))), "rgb": rgb})
        else:
            # Split touching scatter discs via EDT peaks
            dist = ndimage.distance_transform_edt(subm)
            dmax = ndimage.maximum_filter(dist, size=15)
            peaks = np.argwhere((dist == dmax) & (dist > 8))
            for py, px in peaks:
                cx, cy = float(px + x0), float(py + y0)
                patch = roi[max(0, py - 4) : py + 5, max(0, px - 4) : px + 5]
                prgb = patch.mean(axis=(0, 1)).astype(int).tolist()
                dots.append({"auc": round(float(x_slope * cx + x_int), 4), "updrs": int(round(float(y_slope * cy + y_int))), "rgb": prgb})

    # Recompute exact n=10 OLS, N=5 patient-level OLS, CR1 cluster-robust OLS, leave-one-patient-out
    x = np.array([d["auc"] for d in dots], dtype=float)
    y = np.array([d["updrs"] for d in dots], dtype=float)
    ols10 = stats.linregress(x, y)
    r2_10 = float(ols10.rvalue ** 2)
    adj_r2_10 = 1.0 - (1.0 - r2_10) * 9.0 / 8.0

    # Assign 5 patients by RGB hue clusters (purple=RCS01, green=RCS02, pink=RCS03, blue=RCS04, orange=RCS05)
    def pat_label(rgb):
        r, g, b = rgb
        if b > 195 and r > 150:
            return "RCS01"
        if g > 165:
            return "RCS02"
        if r > 180 and g < 130 and b < 140:
            return "RCS03"
        if b > 175 and r < 155:
            return "RCS04"
        return "RCS05"

    clusters = {}
    for d in dots:
        clusters.setdefault(pat_label(d["rgb"]), []).append(d)

    px = np.array([np.mean([d["auc"] for d in clusters[k]]) for k in sorted(clusters)], dtype=float)
    py = np.array([np.mean([d["updrs"] for d in clusters[k]]) for k in sorted(clusters)], dtype=float)
    ols5 = stats.linregress(px, py)

    # CR1 cluster-robust SE with G=5 clusters
    X = np.column_stack([np.ones(len(x)), x])
    beta = np.linalg.lstsq(X, y, rcond=None)[0]
    resid = y - X @ beta
    XtX_inv = np.linalg.inv(X.T @ X)
    meat = np.zeros((2, 2))
    pat_list = [pat_label(d["rgb"]) for d in dots]
    for pat in sorted(clusters):
        idx = [i for i, p in enumerate(pat_list) if p == pat]
        u = X[idx].T @ resid[idx]
        meat += np.outer(u, u)
    scale = (5.0 / 4.0) * (9.0 / 8.0)
    v_cr1 = scale * (XtX_inv @ meat @ XtX_inv)
    se_cr1 = float(math.sqrt(v_cr1[1, 1]))
    t_cr1 = float(beta[1] / se_cr1)
    p_cr1_two = float(2.0 * stats.t.sf(abs(t_cr1), df=4))

    # Drop RCS01 sensitivity
    keep_idx = [i for i, p in enumerate(pat_list) if p != "RCS01"]
    ols_no_rcs01 = stats.linregress(x[keep_idx], y[keep_idx])

    # Count distinct RGB clusters in Panel b legend vs Panel a legend
    leg_b = img[int(yticks[0]) - 10 : 1550, 840 : W - 10].astype(float)
    lbl_b, n_lb = ndimage.label((leg_b.max(axis=2) - leg_b.min(axis=2)) > 30)
    leg_b_rgbs = []
    for cid in range(1, n_lb + 1):
        ys, xs = np.where(lbl_b == cid)
        if len(xs) > 40:
            leg_b_rgbs.append(leg_b[ys, xs].mean(axis=0).astype(int).tolist())
    # Deduplicate RGB triplets within Euclidean distance 20
    uniq_b = []
    for rgb in leg_b_rgbs:
        if not any(np.linalg.norm(np.array(rgb) - np.array(u)) < 20.0 for u in uniq_b):
            uniq_b.append(rgb)

    leg_a = img[80:350, 750 : W - 10].astype(float)
    lbl_a, n_la = ndimage.label((leg_a.max(axis=2) - leg_a.min(axis=2)) > 30)
    leg_a_rgbs = []
    for cid in range(1, n_la + 1):
        ys, xs = np.where(lbl_a == cid)
        if len(xs) > 20:
            leg_a_rgbs.append(leg_a[ys, xs].mean(axis=0).astype(int).tolist())
    uniq_a = []
    for rgb in leg_a_rgbs:
        if not any(np.linalg.norm(np.array(rgb) - np.array(u)) < 20.0 for u in uniq_a):
            uniq_a.append(rgb)

    return {
        "n_plotted_dots": len(dots),
        "n_patient_clusters": len(clusters),
        "ols_n10_r": round(float(ols10.rvalue), 4),
        "ols_n10_r2": round(r2_10, 4),
        "ols_n10_adj_r2": round(adj_r2_10, 4),
        "fig5b_ols_n10_p_two": round(float(ols10.pvalue), 4),
        "fig5b_ols_n10_p_one": round(float(ols10.pvalue / 2.0), 4),
        "ols_n5_patient_p_two": round(float(ols5.pvalue), 4),
        "cr1_cluster_t": round(t_cr1, 4),
        "cr1_cluster_p_two": round(p_cr1_two, 4),
        "drop_rcs01_r": round(float(ols_no_rcs01.rvalue), 4),
        "drop_rcs01_p_two": round(float(ols_no_rcs01.pvalue), 4),
        "panel_a_legend_colors": len(uniq_a),
        "panel_b_legend_colors": len(uniq_b),
    }


def main() -> None:
    cdir = _find_cache_dir()
    fig5_path = _resolve_cached(cdir, ["blob_fig5_s3_jpg.jpg", "_verified_fig5_s3_jpg.img", "figs/nihms-1684406-f0005.jpg"])
    res5 = analyze_fig5(fig5_path)

    # DSP resolution and sample-to-ms verification (at fs = 250 Hz)
    fs = 250.0
    welch_samples_to_ms = 1000.0 * (250.0 / fs)
    coh_samples_to_ms = 1000.0 * (256.0 / fs)
    literal_256ms_samples = fs * 0.256
    literal_256ms_df = fs / literal_256ms_samples

    # Table 1 UPDRS improvement check: RCS01..RCS05
    t1_off = [49, 45, 61, 41, 44]
    t1_pct = [90, 51, 73, 65, 75]

    out = {
        **res5,
        "dsp_fs_hz": fs,
        "welch_250_samples_ms": welch_samples_to_ms,
        "mscohere_256_samples_ms": coh_samples_to_ms,
        "literal_256ms_samples": literal_256ms_samples,
        "literal_256ms_df_hz": round(literal_256ms_df, 4),
        "table1_n": len(t1_off),
        "table1_min_pct_improve": min(t1_pct),
    }

    # Check pinned repo trees if present
    for key, fnames in [
        ("rcsatHome_blobs", ["blob_gh_tree_rcsathome.bin", "_verified_gh_tree_rcsathome.bin", "blob_gh_tree_rcsathome"]),
        ("analysis_rcs_blobs", ["blob_gh_tree_analysis_a8ff.bin", "_verified_gh_tree_analysis_a8ff.bin", "blob_gh_tree_analysis_a8ff"]),
    ]:
        try:
            tp = _resolve_cached(cdir, fnames)
            obj = json.loads(tp.read_text(encoding="utf-8"))
            blobs = [e["path"] for e in obj.get("tree", []) if e.get("type") == "blob"]
            ml_hits = [b for b in blobs if any(k in b.lower() for k in ("auc", "fitcdiscr", "cvpart", "crossval", "gee", "updrs"))]
            out[key] = len(blobs)
            out[f"{key}_ml_hits"] = len(ml_hits)
        except FileNotFoundError:
            pass

    print(json.dumps({"declared_methods_run": out}, indent=2))


if __name__ == "__main__":
    main()

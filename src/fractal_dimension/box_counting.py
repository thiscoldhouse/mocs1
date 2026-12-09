"""Box-counting fractal dimension for 2D point sets and grids.

Usage:
    sizes, counts = box_counts(points, sizes, width, height)
    D, (lo, hi) = fit_dimension(sizes, counts, fit_min, fit_max)
    plot_box_counting(sizes, counts, D, (lo, hi), title)

`points` is an (n, 2) array of (x, y). For a boolean grid, convert the True cells
to points with `grid_to_points` first, so both models go through the same code.
"""

import numpy as np
import matplotlib.pyplot as plt


def grid_to_points(mask):
    """Centres of the True cells of a 2D boolean array, as (x, y) = (column, row)."""
    rows, cols = np.nonzero(mask)
    return np.column_stack([cols + 0.5, rows + 0.5])


def count_boxes(points, eps, offset=(0.0, 0.0)):
    """Number of eps x eps boxes containing at least one point, for a grid shifted by `offset`."""
    idx = np.floor((points + np.asarray(offset)) / eps).astype(np.int64)
    idx -= idx.min(axis=0)
    # one integer per box (much faster than np.unique(..., axis=0))
    keys = idx[:, 0] * (idx[:, 1].max() + 1) + idx[:, 1]
    return len(np.unique(keys))


def box_counts(points, sizes, n_offsets=10, seed=0):
    """Box counts N(eps) for each size in `sizes`.

    For each size the grid is laid down `n_offsets` times at random offsets and the
    smallest count is kept, which reduces the dependence on where the grid happens
    to sit relative to the points.
    """
    points = np.asarray(points, dtype=float)
    rng = np.random.default_rng(seed)
    sizes = np.asarray(sizes, dtype=float)
    counts = np.empty(len(sizes))
    for k, eps in enumerate(sizes):
        offsets = [(0.0, 0.0)] + [tuple(rng.uniform(0, eps, 2)) for _ in range(n_offsets - 1)]
        counts[k] = min(count_boxes(points, eps, o) for o in offsets)
    return sizes, counts


def fit_dimension(sizes, counts, fit_min, fit_max):
    """Slope of log N(eps) against log(1/eps), using only fit_min <= eps <= fit_max."""
    sizes, counts = np.asarray(sizes), np.asarray(counts)
    use = (sizes >= fit_min) & (sizes <= fit_max)
    if use.sum() < 2:
        raise ValueError("need at least two box sizes inside the fit range")
    slope, _ = np.polyfit(np.log(1 / sizes[use]), np.log(counts[use]), 1)
    return slope, (fit_min, fit_max)


def local_slopes(sizes, counts):
    """Slope between each pair of neighbouring box sizes. A flat stretch is the scaling range."""
    x, y = np.log(1 / np.asarray(sizes)), np.log(np.asarray(counts))
    mids = np.sqrt(np.asarray(sizes)[:-1] * np.asarray(sizes)[1:])
    return mids, np.diff(y) / np.diff(x)


def plot_box_counting(sizes, counts, D, fit_range, title=""):
    """Left: log-log box counts with the fitted line. Right: local slopes."""
    sizes, counts = np.asarray(sizes), np.asarray(counts)
    lo, hi = fit_range
    use = (sizes >= lo) & (sizes <= hi)

    fig, (a, b) = plt.subplots(1, 2, figsize=(10, 4))

    a.loglog(1 / sizes, counts, "o", color="0.6", label="all box sizes")
    a.loglog(1 / sizes[use], counts[use], "o", color="C0", label="used in fit")
    x = np.log(1 / sizes[use])
    c = np.polyfit(x, np.log(counts[use]), 1)
    a.loglog(1 / sizes[use], np.exp(np.polyval(c, x)), "-", color="C1", label=f"slope D = {D:.2f}")
    a.set_xlabel("1 / box size")
    a.set_ylabel("occupied boxes N")
    a.set_title(title)
    a.legend()

    mids, s = local_slopes(sizes, counts)
    b.semilogx(mids, s, "o-", color="C0")
    b.axhline(D, color="C1", ls="--", label=f"D = {D:.2f}")
    b.axvspan(lo, hi, color="C0", alpha=0.1, label="fit range")
    b.set_xlabel("box size")
    b.set_ylabel("local slope")
    b.set_ylim(0, 2.2)
    b.set_title("look for a flat stretch")
    b.legend()

    plt.tight_layout()
    plt.show()


def reference_dimensions(n, width, height, sizes, fit_min, fit_max, seed=0):
    """D for uniform random points (should be ~2) and points on a line (should be ~1),
    with the same number of points, domain and fit range. A check that the method works."""
    rng = np.random.default_rng(seed)
    uniform = rng.uniform([0, 0], [width, height], size=(n, 2))
    line = np.column_stack([rng.uniform(0, width, n), np.full(n, height / 2)])
    out = {}
    for name, pts in [("uniform (expect 2)", uniform), ("line (expect 1)", line)]:
        s, c = box_counts(pts, sizes, seed=seed)
        out[name] = fit_dimension(s, c, fit_min, fit_max)[0]
    return out

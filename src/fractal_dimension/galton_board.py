# %% [markdown]
# # Galton-board mud
#
# Mud drops slide down a car panel like balls on a Galton board. The surface has bumps (**pegs**). When a drop hits a peg, or mud that has already stuck, it either **sticks** there or gets knocked **diagonally left or right** and keeps sliding. Stuck drops become **mud**, which later drops treat like pegs. Drops that reach the bottom edge **drain off**.
#
# Grid convention: row 0 is the top of the panel, row `H-1` is the bottom. The grid wraps left–right.

# %%
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap

# %% [markdown]
# ## Parameters

# %%
H, W = 200, 200          # grid height and width (cells)

n_drops = 60000           # how many mud drops to release
peg_layout = "regular"    # "random" (rough paint) or "regular" (staggered, like a real Galton board)
p_peg = 0.01             # random layout: chance a cell is a peg
peg_spacing = 10         # regular layout: distance between pegs

stick_rule = "under"     # "any": stick on hitting pegs/mud from above; "side" / "under": see below

# used when stick_rule == "any"
p_stick_peg = 0.2        # chance a drop sticks when it hits a peg
p_stick_mud = 0.2        # chance a drop sticks when it hits stuck mud

# used when stick_rule is "side" or "under"
p_stick_contact = 0.2    # chance to stick per touching peg/mud cell, each step

p_left = 0.5             # chance a deflected drop tries left first (0.5 = no bias)
release = "anywhere"     # "top": drops enter along the top row; "anywhere": drops land at a random spot (spray)

seed = 0
n_snapshots = 6          # how many intermediate grids to keep

# cell states
EMPTY, PEG, MUD = 0, 1, 2


# %% [markdown]
# ## Surface (pegs)

# %%
def make_pegs(rng):
    grid = np.zeros((H, W), dtype=np.int8)
    if peg_layout == "random":
        grid[rng.random((H, W)) < p_peg] = PEG
    elif peg_layout == "regular":
        for k, row in enumerate(range(peg_spacing, H, peg_spacing)):
            offset = (peg_spacing // 2) * (k % 2)  # stagger every other peg row
            grid[row, offset::peg_spacing] = PEG
    else:
        raise ValueError(f"unknown peg_layout: {peg_layout}")
    grid[0, :] = EMPTY      # keep the release row clear
    return grid


# %%
def release_point(rng):
    x = rng.integers(W)
    y = 0 if release == "top" else rng.integers(H - 1)
    return x, y


# %% [markdown]
# ## Dropping one particle
#
# Each step the drop looks at the cell directly below it:
#
# * **empty**: move down
# * **peg or mud**: stick with probability `p_stick_peg` / `p_stick_mud`; otherwise try a diagonal (left first with probability `p_left`), then the other diagonal; if both are blocked, it is trapped and sticks
# * **bottom row**: drain off
#
# Returns `"stuck"`, `"drained"` or `"blocked"` (the release cell was already full of mud or a peg).

# %%
def drop_particle(grid, rng):
    x, y = release_point(rng)
    if grid[y, x] != EMPTY:
        return "blocked"

    while True:
        if y == H - 1:
            return "drained"

        below = grid[y + 1, x]
        if below == EMPTY:
            y += 1
            continue

        p_stick = p_stick_peg if below == PEG else p_stick_mud
        if rng.random() < p_stick:
            grid[y, x] = MUD
            return "stuck"

        first = -1 if rng.random() < p_left else 1
        for dx in (first, -first):
            nx = (x + dx) % W
            if grid[y + 1, nx] == EMPTY:
                x, y = nx, y + 1
                break
        else:
            grid[y, x] = MUD   # both diagonals blocked: trapped
            return "stuck"


# %% [markdown]
# ### Contact-sticking rules
#
# With the rule above, a drop landing on top of mud can stick there, so mud piles straight up into columns (ballistic deposition). In the contact rules, a drop **never sticks on top** of anything. It only sticks when pegs or mud touch it from a particular direction, which happens as it slides past an obstacle:
#
# * `stick_rule = "side"`: stick to pegs/mud directly **left or right**
# * `stick_rule = "under"`: stick to pegs/mud **diagonally above** (the drop has just slid off an edge and hangs under it)
#
# Each step, for each occupied contact cell, the drop sticks with probability `p_stick_contact`. Otherwise it moves down if it can, then tries the diagonals (left first with probability `p_left`). If both diagonals are blocked it is trapped and sticks.

# %%
CONTACTS = {
    "side":  [(0, -1), (0, 1)],     # (dy, dx): left, right
    "under": [(-1, -1), (-1, 1)],   # diagonally above-left, above-right
}


def drop_particle_contact(grid, rng):
    contacts = CONTACTS[stick_rule]
    x, y = release_point(rng)
    if grid[y, x] != EMPTY:
        return "blocked"

    while True:
        if y == H - 1:
            return "drained"

        # stick to pegs or mud touching the drop from the contact directions
        n_contact = sum(
            grid[y + dy, (x + dx) % W] != EMPTY
            for dy, dx in contacts
            if 0 <= y + dy < H
        )
        if n_contact and rng.random() < 1 - (1 - p_stick_contact) ** n_contact:
            grid[y, x] = MUD
            return "stuck"

        if grid[y + 1, x] == EMPTY:
            y += 1
            continue

        first = -1 if rng.random() < p_left else 1
        for dx in (first, -first):
            nx = (x + dx) % W
            if grid[y + 1, nx] == EMPTY:
                x, y = nx, y + 1
                break
        else:
            grid[y, x] = MUD   # both diagonals blocked: trapped
            return "stuck"


# %% [markdown]
# ## Run

# %%
def run():
    rng = np.random.default_rng(seed)
    grid = make_pegs(rng)
    drop = drop_particle if stick_rule == "any" else drop_particle_contact

    counts = {"stuck": 0, "drained": 0, "blocked": 0}
    snap_at = set(np.linspace(0, n_drops, n_snapshots + 1, dtype=int)[1:])
    snapshots = []

    for k in range(1, n_drops + 1):
        counts[drop(grid, rng)] += 1
        if k in snap_at:
            snapshots.append((k, grid.copy()))

    return grid, counts, snapshots


grid, counts, snapshots = run()
print(counts)
print(f"fraction stuck: {counts['stuck'] / n_drops:.3f}, drained: {counts['drained'] / n_drops:.3f}")

# %% [markdown]
# ## Plots

# %%
cmap = ListedColormap(["white", "0.6", "saddlebrown"])  # empty, peg, mud


def show(ax, g, title):
    ax.imshow(g, cmap=cmap, vmin=0, vmax=2, interpolation="nearest")
    ax.set_title(title, fontsize=9)
    ax.set_xticks([])
    ax.set_yticks([])


fig, ax = plt.subplots(figsize=(6, 6))
rule_label = (f"p_stick = {p_stick_peg}/{p_stick_mud}" if stick_rule == "any"
              else f"p_stick_contact = {p_stick_contact}")
show(ax, grid, f"{stick_rule} rule, {peg_layout} pegs, {rule_label}, {n_drops} drops")
plt.show()

fig, axes = plt.subplots(1, len(snapshots), figsize=(3 * len(snapshots), 3))
for ax, (k, g) in zip(axes, snapshots):
    show(ax, g, f"after {k} drops")
plt.tight_layout()
plt.show()

# %% [markdown]
# ## Mud only (for box counting)
#
# A boolean array of stuck mud, without the pegs. This is the pattern to measure.

# %%
mud = grid == MUD
print(f"mud cells: {mud.sum()} ({mud.mean():.3%} of the panel)")

# %% [markdown]
# ## Fractal dimension (box counting)
#
# Uses `box_counting.py` in this folder. Cover the pattern with square boxes of side $\varepsilon$, count the boxes $N(\varepsilon)$ that contain any mud, and fit the slope of $\log N$ against $\log(1/\varepsilon)$. Only fit box sizes in the flat stretch of the right-hand plot: below about 4 cells the count just reflects individual mud cells and the checkerboard texture, and near the panel size every box is full.
#
# The reference values run the same method on uniform random points (should give about 2) and points on a line (about 1), with the same number of points and fit range.

# %%
from box_counting import box_counts, fit_dimension, plot_box_counting, grid_to_points, reference_dimensions

# box sizes (cells) that divide the 200 x 200 panel exactly
fd_sizes = np.array([1, 2, 4, 5, 8, 10, 20, 25, 40, 50, 100, 200])
fd_min, fd_max = 4, 50   # fit range; below ~4 cells the diagonal checkerboard texture dominates

mud_points = grid_to_points(grid == MUD)
s, c = box_counts(mud_points, fd_sizes)
D, fit_range = fit_dimension(s, c, fd_min, fd_max)
print(f"fractal dimension of the mud: D = {D:.3f}  ({(grid == MUD).mean():.1%} of the panel is mud)")
print("reference:", {k: round(float(v), 3) for k, v in reference_dimensions(len(mud_points), W, H, fd_sizes, fd_min, fd_max).items()})
plot_box_counting(s, c, D, fit_range, f"Galton mud, {n_drops} drops")

# how D changes as more drops land
for k, g in snapshots:
    s, c = box_counts(grid_to_points(g == MUD), fd_sizes)
    print(f"after {k:6d} drops: {(g == MUD).mean():6.1%} mud, D = {fit_dimension(s, c, fd_min, fd_max)[0]:.3f}")

# %%

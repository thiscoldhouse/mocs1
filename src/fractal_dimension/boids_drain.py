# %% [markdown]
# # Thin film falls: drain-off version
#
# Same model as `final_project.ipynb`, except the bottom edge is no longer sticky. Boids that reach $y \le 0$ drain off the panel and are removed from the simulation, so there is no pile-up at the bottom.
#
# Changes from the original:
#
# * `pos`, `base_speed` and `hydration` shrink each step to the boids still on the panel
# * `landed` and `surface_dehyd` are removed (nothing stays on the surface)
# * the direction noise uses `len(pos)` instead of `N`
# * `drained` records how many boids leave each step

# %%
import numpy as np
import scipy as sp
from scipy import sparse
from scipy.spatial import cKDTree
import matplotlib.pyplot as plt

from matplotlib.animation import FuncAnimation
from IPython.display import HTML

from matplotlib.colors import ListedColormap
from functools import partial
import imageio_ffmpeg
import matplotlib.pyplot as plt
plt.rcParams["animation.ffmpeg_path"] = imageio_ffmpeg.get_ffmpeg_exe()

# %%
L = 32.0  # size of the world

# spatial density of boids
density = 10
N = int(density * L**2)  # number of boids

r0 = 0.3  # influence distance
deltat = 1.0  # timestep of integration
v0 = 0.3  # speed in deltat time units

# duration of simulation
duration = 100

# experimental params
angle_noise = 0.1  # per-step noise in direction of travel
speed_noise = 0.05  # std of initial per-agent speed variation (fraction of v0)
slow_strength = 1  # strength of slowing due to neighbors
dehyd_rate = 0.01  # hydration lost per unit time (everyone)


# initial conditions
pos = np.random.uniform(0, L, size=(N, 2))
orient = np.ones((N)) * -np.pi / 2
base_speed = v0 * np.clip(
    1 + speed_noise * np.random.randn(N), 0.1, None
)  # fixed per agent
hydration = np.ones(N)  # 1 = wet, 0 = dry
drained = []  # number of boids that drained off the bottom, per step

# sets up the plot with initial conditions
fig, ax = plt.subplots(figsize=(6, 6), dpi=300)
qv = ax.scatter(
    pos[:, 0],
    pos[:, 1],
    c=hydration,
    clim=[-np.pi, np.pi],
    cmap="viridis",
    vmin=0,
    vmax=1,
    s=5,
)
ax.set_xlim(0, L)
ax.set_ylim(-1, L)
ax.set_aspect("equal")
plt.close()

r_sep = 0.1  # boids closer than this repel
sep_strength = 0.6  # how strongly they steer apart


def separation_force(pos, tree):
    pairs = tree.query_pairs(r_sep, output_type="ndarray")
    i, j = pairs[:, 0], pairs[:, 1]

    d = pos[i] - pos[j]
    d[:, 0] -= L * np.round(d[:, 0] / L)
    dist = np.linalg.norm(d, axis=1) + 1e-9

    # magnitude grows as agents get closer (0 at r_sep, 1 at contact)
    mag = 1 - dist / r_sep
    push = (d / dist[:, None]) * mag[:, None]

    force = np.zeros_like(pos)
    np.add.at(force, i, push)  # i is pushed away from j
    np.add.at(force, j, -push)  # j is pushed away from i
    return force


w_front = 0.5  # weight for neighbors directly below (ahead)
w_back = 2.3  # weight for neighbors directly above (behind)


def weighted_neighbors(pos, tree, r0, w_front, w_back):
    pairs = tree.query_pairs(r0, output_type="ndarray")
    i, j = pairs[:, 0], pairs[:, 1]

    d = pos[j] - pos[i]
    d[:, 0] -= L * np.round(d[:, 0] / L)
    dist = np.linalg.norm(d, axis=1) + 1e-9

    front = -d[:, 1] / dist  # cos of angle between (0, -1) and d

    w_ij = w_back + (w_front - w_back) * (front + 1) / 2  # weight of j as seen by i
    w_ji = w_back + (w_front - w_back) * (1 - front) / 2  # weight of i as seen by j

    n_w = np.zeros(len(pos))
    np.add.at(n_w, i, w_ij)
    np.add.at(n_w, j, w_ji)
    return n_w


# the model itself
def animate(i):

    global pos, hydration, base_speed

    if len(pos) == 0:  # every boid has drained off
        return (qv,)

    # cKDTree is a class that looks up nearest neighbors with different definitions
    tree = cKDTree(pos, boxsize=[L, 2 * L])
    # get number of neighbors
    n_neigh = weighted_neighbors(pos, tree, r0, w_front, w_back)

    # dry off a bit
    hydration -= deltat * dehyd_rate
    hydration = np.clip(hydration, 0, 1)

    # slowed by drying and crowding
    speed = base_speed / (1 + slow_strength * n_neigh) * hydration

    # add noise to direction
    theta = -np.pi / 2 + angle_noise * np.random.uniform(-np.pi, np.pi, size=len(pos))
    cos = np.cos(theta)
    sin = np.sin(theta)

    # set position using velocity
    vel = np.column_stack([speed * cos, speed * sin])
    vel += sep_strength * separation_force(pos, tree)
    pos += deltat * vel

    # periodic in x, drain off the bottom
    pos[:, 0] %= L
    pos[:, 1] = np.minimum(pos[:, 1], L)
    keep = pos[:, 1] > 0
    drained.append(int((~keep).sum()))
    pos, base_speed, hydration = pos[keep], base_speed[keep], hydration[keep]

    # update quiver plot
    qv.set_offsets(pos)
    qv.set_array(hydration)
    return (qv,)


anim = FuncAnimation(
    fig, animate, np.arange(1, duration / deltat), interval=100 * deltat, blit=True
)
HTML(anim.to_html5_video())



# %%
filename = "boids_drain"

anim.save(f"A4_{filename}.gif", dpi=90, fps=5)

fig.savefig(f"A4_{filename}_last_frame.png")

# %%
print(f"started with {N} boids, {len(pos)} still on the panel")
print(f"drained off: {sum(drained)} ({sum(drained) / N:.1%})")

plt.figure(figsize=(5, 3))
plt.plot(np.cumsum(drained))
plt.xlabel("step")
plt.ylabel("boids drained (cumulative)")
plt.show()

# %% [markdown]
# ## Fractal dimension (box counting)
#
# Uses `box_counting.py` in this folder. Cover the pattern with square boxes of side $\varepsilon$, count the boxes $N(\varepsilon)$ that contain any boid, and fit the slope of $\log N$ against $\log(1/\varepsilon)$. Only fit box sizes in the flat stretch of the right-hand plot: below about 1 unit the count just reflects individual boids, and near the panel size every box is full.
#
# The reference values run the same method on uniform random points (should give about 2) and points on a line (about 1), with the same number of points and fit range.

# %%
from box_counting import box_counts, fit_dimension, plot_box_counting, reference_dimensions

# box sizes that divide the L x L panel exactly: 32, 16, ..., 0.0625
fd_sizes = L / 2 ** np.arange(0, 10)
fd_min, fd_max = 1, 16   # fit range; below ~1 the count just reflects the spacing between boids (~0.3)

# pos holds only the boids still on the panel (drained ones were removed)
s, c = box_counts(pos, fd_sizes)
D, fit_range = fit_dimension(s, c, fd_min, fd_max)
print(f"fractal dimension of the remaining boids: D = {D:.3f}  ({len(pos)} boids)")
print("reference:", {k: round(float(v), 3) for k, v in reference_dimensions(len(pos), L, L, fd_sizes, fd_min, fd_max).items()})
plot_box_counting(s, c, D, fit_range, f"boids after {duration} steps")

"""
Thin film falls:
    * Agents
    * mechanism interpretation: Drying and suspension limits
    * slow down as they clump

This model is intended to simulate the process of a uniform film of sediment suspended in water falling, rapidly depositing the sediment on the surface, and drying using an agent-based model. 
The initial condition will be a uniform "film" of agents representing mud particles under the influence of gravity and thus with noisy velocity downwards (though not uniformly so). Agents which are surrounded by a large number of other agents will move more slowly than agents on their own (i.e., that are carried more by the water). Agents' hydration will also be tracked proportional to time since the start of the simulation. Dehydration will also cause the agents to slow and eventually come to a stop as they spend more time on the surface to mimic drying. This should provide a mechanism for clumping together. Experiments will include varying the noisiness of the initial agent velocities and direction of travel, altering the speed of dehydration, and alternating the strength of the neighbourhood-slowing mechanism. 
"""

import numpy as np
import scipy as sp
from scipy import sparse
from scipy.spatial import cKDTree
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
from IPython.display import HTML


L = 32.0  # size of the world
density = 10  # spatial density of boids
N = int(density * L**2)  # number of boids
deltat = 1.0  # timestep of integration
duration = 100  # duration of simulation
v0 = 0.3  # speed in deltat time units

# experimental params
r0 = 0.3  # influence distance
angle_noise = 0.1  # per-step noise in direction of travel
speed_noise = 0.05  # std of initial per-agent speed variation (fraction of v0)
slow_strength = 1  # strength of slowing due to neighbours
dehyd_rate = 0.01  # hydration lost per unit time (everyone)

# Differential stickiness by the position of the neighbours
w_front = 0.5  # weight for neighbours directly below (ahead)
w_back = 2.3  # weight for neighbours directly above (behind)

r_sep = 0.1  # boids closer than this repel
sep_strength = 0.1  # how strongly they steer apart

# initial conditions
pos = np.random.uniform(0, L, size=(N, 2))
orient = np.ones((N)) * -np.pi / 2
base_speed = v0 * np.clip(
    1 + speed_noise * np.random.randn(N), 0.1, None
)  # fixed per agent
hydration = np.ones(N)  # 1 = wet, 0 = dry
drained = np.zeros((int(duration / deltat)))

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
    s=1,
)
ax.set_xlim(0, L)
ax.set_ylim(-1, L)
ax.set_aspect("equal")
plt.close()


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


def weighted_neighbours(pos, tree, r0, w_front, w_back):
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
    global pos, hydration, base_speed #, drained

    if len(pos) == 0: # every boid has drained off
        return (qv,)

    # cKDTree is a class that looks up nearest neighbours with different definitions
    tree = cKDTree(pos, boxsize=[L, 2 * L])
    # get number of neighbours
    n_neigh = weighted_neighbours(pos, tree, r0, w_front, w_back)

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
    drained[int(i)] = int((~keep).sum())
    pos, base_speed, hydration = pos[keep], base_speed[keep], hydration[keep] 

    # update scatter plot
    qv.set_offsets(pos)
    qv.set_array(hydration)
    return (qv,)


def main():
    anim = FuncAnimation(
        fig, animate, np.arange(1, duration / deltat), interval=100 * deltat, blit=True
    )

    anim.save(f"output/A4_thin_film_falls.gif", dpi=90, fps=5)
    fig.savefig("output/A4_last_frame.png")

    print(f"started with {N} boids, {len(pos)} still on the panel")
    print(f"drained off: {drained.sum()} ({drained.sum() / N:.1%})")

    plt.figure(figsize=(5, 3))
    plt.plot(np.cumsum(drained))
    plt.xlabel("step")
    plt.ylabel("boids drained (cumulative)")
    plt.savefig("output/A4_cum_boids_drained.png")

if __name__ == '__main__':
    main()

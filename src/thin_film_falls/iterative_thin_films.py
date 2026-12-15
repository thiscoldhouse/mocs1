import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import ArtistAnimation, PillowWriter
from thin_film_falls import separation_force, weighted_neighbours
from scipy.spatial import cKDTree

iterations = 5
saves_per_run = 10    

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

total_iterations = 5 # the number of times the simulation
                     # generates new boids, once all old
                     # boids are static or drained


def create_scatter(pos, hydration, ax):
    ax.set_xlim(0, L)
    ax.set_ylim(-1, L)
    ax.set_aspect("equal")
    return ax.scatter(
        pos[:, 0],
        pos[:, 1],
        c=hydration,
        clim=[-np.pi, np.pi],
        cmap="viridis",
        vmin=0,
        vmax=1,
        s=.1,
    )

def new_boids():
    pos = np.random.uniform(0, L, size=(N, 2))
    base_speed = v0 * np.clip(
        1 + speed_noise * np.random.randn(N), 0.1, None
    )  # fixed per agent
    hydration = np.ones(N)  # 1 = wet, 0 = dry
    #drained = np.zeros((int(duration / deltat)))

    return pos, hydration, base_speed
    

def animate(pos, hydration, base_speed):
    tape = []
    i = 0
    while True:
        if len(pos) == 0: # every boid has drained off
            print('Boids drained')
            break

        # cKDTree is a class that looks up nearest neighbours with different definitions
        tree = cKDTree(pos)#, boxsize=[L, 2 * L])
        # get number of neighbours
        n_neigh = weighted_neighbours(pos, tree, r0, w_front, w_back)

        # dry off a bit
        hydration -= deltat * dehyd_rate 
        hydration = np.clip(hydration, 0, 1)

        # slowed by drying and crowding
        speed = base_speed / (1 + slow_strength * n_neigh) * hydration

        if np.all(speed < 0.05):
            print('Boids no longer moving')
            break

        # add noise to direction
        theta = -np.pi / 2 + angle_noise * np.random.uniform(-np.pi, np.pi, size=len(pos))
        cos = np.cos(theta)
        sin = np.sin(theta)

        # set position using velocity
        velx = speed[0] * cos
        vely = speed[0] * sin
        vel = np.stack((velx, vely), axis=1)
        sep_forces = separation_force(pos, tree)

        vel += sep_strength * sep_forces
        pos += deltat * vel

        # periodic in x, drain off the bottom
        pos[:, 0] %= L
        pos[:, 1] = np.minimum(pos[:, 1], L)
        tape.append((pos.copy(), hydration.copy()))
        # keep = pos[:, 1] > 0
        # #drained[int(i)] = int((~keep).sum())
        # pos, base_speed, hydration = pos[keep], base_speed[keep], hydration[keep] 

        # # update scatter plot
        # qv.set_offsets(pos)
        # qv.set_array(hydration)
        i += 1
    print(f'Exiting at {i} steps')
    return pos, hydration, base_speed, tape


def main():
    pos, hydration, base_speed = None, None, None
    tape = []
    for _ in range(iterations):
        print('Beginning new splatter iteration')
        new_pos, new_hydration, new_basespeed = new_boids()
        if pos is None:
            pos = new_pos
            hydration = new_hydration
            base_speed = new_basespeed
            tape.append(
                (pos.copy(), hydration.copy())
            )
        else:
            pos = np.concat((pos, new_pos))
            hydration = np.concat((hydration, new_hydration))
            base_speed = np.concat((base_speed, new_basespeed))
            
        pos, hydration, base_speed, this_tape = animate(
            pos, hydration, base_speed
        )
        print(f'This wave lasted {len(this_tape)} iterations')
        interval = int(len(this_tape)/saves_per_run)
        tape.extend([
            this_tape[i * saves_per_run]
            if len(this_tape) > i * saves_per_run
            else this_tape[-1]
            for i in range(saves_per_run)
        ])

    fig, ax = plt.subplots()
    artists = []

    for pos, hydration in tape:
        scatter = create_scatter(pos, hydration, ax)
        artists.append([scatter])

    interval = 100        
    ani = ArtistAnimation(
        fig,
        artists,
        interval=interval,
        blit=True,
        repeat=True
    )

    ani.save(
        "output/iterative/animation.gif",
        writer=PillowWriter(fps=1000 / interval)
    )
    plt.close(fig)


if __name__ == '__main__':
    main()

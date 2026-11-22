import os
import numpy as np
import plotly.express as px
import random
import matplotlib.pyplot as plt
import time

time = int(time.time())
width = 10
height = width
percolation_density = .01
steps = 10
save_interval = int(steps/10)


def visualize(world, run_name='', steps=''):
    fig, ax = plt.subplots(figsize=(10, 10))
    ax.imshow(world, cmap="binary", interpolation="none")
    ax.set_title(
        f'Run:{run_name} | p_density: {percolation_density} | step: {steps}',
        fontsize=16
    )
    ax.set_xlabel('')
    ax.set_ylabel('')
    ax.axis('off')
    run_name = str(run_name)
    if not os.path.exists(f'output/{run_name}'):
        os.makedirs(f'output/{run_name}')

    fig.savefig(f'output/{run_name}/{steps}.png', bbox_inches="tight")
    plt.close(fig)


def percolation(world, p):
    for i in range(world.shape[0]):
        for j in range(world.shape[1]):
            world[i,j] = int(random.random() < p)
    return world


def run_rule(world, added_world):    
    cell_can_stick = np.roll(world, 1, axis=0)  # has above
    cell_can_stick = (
        cell_can_stick |  # immediately above
        np.roll(cell_can_stick, -1, axis=1) |  # caddycorner
        np.roll(cell_can_stick, 1, axis=1) |   # caddycorner
        np.roll(world, 1, axis=1) |  # next to        
        np.roll(world, -1, axis=1)   # next to
    )
    new_added_world = added_world & cell_can_stick
    world = world | new_added_world
    return world


def run():
    world = percolation(
        np.zeros(
            (width, height), dtype=int
        ),
        percolation_density
    )
    tape = []
    for i in range(steps):
        if i % save_interval == 0:
            print(f'On step {i} of {steps}. Saving and visualizing')
            tape.append((
                world, i
            ))
            visualize(world, time, i)
        world = run_rule(
            world,
            percolation(
                np.zeros(
                    (width, height), dtype=int
                ),
                percolation_density)
            )        
    tape.append((world, steps-1))
    return tape


if __name__ == '__main__':
    run()

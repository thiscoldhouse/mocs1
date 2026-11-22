import os
import numpy as np
import plotly.express as px
import random
import matplotlib.pyplot as plt
import time
import pickle

import sys
from pathlib import Path
sys.path.append(str(Path(__file__).resolve().parent.parent))

from util import make_gif


time = int(time.time())
width = 10000
height = 2000
percolation_density = .001
steps = 1000
save_interval = int(steps/20)


def visualize(world, run_name='', steps=''):
    fig, ax = plt.subplots(figsize=(10, 10))
    ax.imshow(world, cmap="binary", interpolation="none")
    ax.set_title(
        f'Run:{run_name} | p_density: {percolation_density} | step: {steps} | size: {width}x{height}',
        fontsize=12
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
    print('================')
    print('================')    
    print(f'Run name: {time}')
    print(f'width: {width} | height: {height} | p_density : {percolation_density} | steps: {steps} | save interval: {save_interval}')
    print('================')
    print('================')    
    world = percolation(
        np.zeros(
            (height, width), dtype=int
        ),
        percolation_density
    )
    tape = []
    try:
        for i in range(steps):
            if i % save_interval == 0:
                print(f'On step {i} of {steps}. Saving and visualizing')
                tape.append((
                    world, i
                ))
                visualize(world, time, i+1)
            world = run_rule(
                world,
                percolation(
                    np.zeros(
                        (height, width), dtype=int
                    ),
                    percolation_density)
                )
    except Exception as e:
        print('WARNING: Calculation stopped with error:')
        print(type(e))
        print(e)
        
    tape.append((world, steps-1))
    visualize(world, time, steps)
    make_gif(f'output/{time}')
    with open(f'output/data/{time}.pickle', 'wb') as f:
        f.write(pickle.dumps(tape))
    return tape


if __name__ == '__main__':
    run()

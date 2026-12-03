from percolation import percolation, visualize
import numpy as np
import time
import pickle
from pathlib import Path
import sys
sys.path.append(str(Path(__file__).resolve().parent.parent))
from util import make_gif


time = int(time.time())  # for labeling
width = 200
height = 200
percolation_density = .008
steps = 500
save_interval = int(steps/20)


def run_rule(world, added_world):
    for n in range(height):
        has_below = np.roll(world, -1, axis=0)  # has below
        cell_can_stick = (
            has_below |  # immediately below
            np.roll(has_below, -1, axis=1) |  # caddycorner below
            np.roll(has_below, 1, axis=1)  |  #  caddycorner below
            np.roll(world, 1, axis=1) |  # next to 
            np.roll(world, -1, axis=1)   # next to
        )    
        new_added_world = added_world & cell_can_stick
        added_world = added_world - new_added_world
        world = world | new_added_world
        added_world = np.roll(added_world, -1, axis=0)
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
                print(f'On step {i} of {steps}.')
                tape.append((
                    world, i
                ))
                fname = visualize(
                    world,
                    f'sliding | {time} | p_density {percolation_density} | size: {width}x{height}',
                    i
                )
                print(f'Saved file: {fname}')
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

import os
import numpy as np
import plotly.express as px
import random
import matplotlib.pyplot as plt


def visualize(world, run_name='', steps=''):
    fig, ax = plt.subplots(figsize=(10, 10))
    ax.imshow(world, cmap="binary", interpolation="none")
    ax.set_title(
        f'Run:{run_name} | step: {steps}',
        fontsize=12
    )
    ax.set_xlabel('')
    ax.set_ylabel('')
    ax.axis('off')
    folder_name = str(run_name).replace(' | ', ';').replace(' ', '-').replace(':', '')
    if not os.path.exists(f'output/{folder_name}'):
        os.makedirs(f'output/{folder_name}')

    fig.savefig(f'output/{folder_name}/{steps}.png', bbox_inches="tight")
    plt.close(fig)
    return f'output/{folder_name}/{steps}.png'


def percolation(world, p):
    for i in range(world.shape[0]):
        for j in range(world.shape[1]):
            world[i,j] = int(random.random() < p)
    return world



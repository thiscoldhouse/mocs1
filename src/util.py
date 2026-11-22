import argparse
from PIL import Image
from pathlib import Path


def make_gif(folder, dest='animation', duration=100):
    folder = Path(folder)
    files = sorted(
        folder.glob("*.png"),
        key=lambda f: f.stat().st_ctime
    )
    if not files:
        raise Exception(f'No pngs found in {folder}')

    frames = [
        Image.open(f).convert('RGBA') for f in files
    ]
    output = folder / 'percolation.gif'
    frames[0].save(
        output,
        save_all=True,
        append_images=frames[1:],
        duration=duration,
        loop=0,
        disposal=2
    )

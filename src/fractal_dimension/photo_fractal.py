# %% [markdown]
# # Fractal dimension of real mud
#
# Box counting on the car door mud photo , with the same code (`box_counting.py`) used for the Galton board and the boids, so the numbers are comparable.
#
# Steps:
#
# 1. crop a square of the panel (removes the seam, middle right)
# 2. find the mud: dried mud is pale and grey, the paint is saturated orange. Lighting varies across the photo, so a pixel counts as mud if it is much **less saturated than its surroundings**, not below one global cutoff
# 3. box-count the mud and look at the **local slope** at each box size

# %%
import numpy as np
import matplotlib.pyplot as plt
from PIL import Image
from scipy import ndimage as ndi

from box_counting import box_counts, fit_dimension, local_slopes, plot_box_counting, grid_to_points, reference_dimensions

# %% [markdown]
# ## Parameters

# %%
photo_path = "car_photo.jpg"

# crop: (top, left) corner and side length in pixels. Keep it square and on the panel.
crop_top, crop_left, crop_size = 100, 650, 1300

blur_sigma = 1        # light smoothing of the saturation before comparing
background_px = 41    # window for the local background saturation (wider than a mud line)
threshold = 20        # a pixel is mud if it is this much less saturated than its background (0-255 scale)

line_range = (5, 20)  # box sizes (px) for the small-scale "line" dimension

# %% [markdown]
# ## Crop

# %%
photo = Image.open(photo_path).convert("RGB")
crop = np.asarray(photo)[crop_top:crop_top + crop_size, crop_left:crop_left + crop_size]

fig, (a, b) = plt.subplots(1, 2, figsize=(11, 5))
a.imshow(photo)
a.add_patch(plt.Rectangle((crop_left, crop_top), crop_size, crop_size, fill=False, ec="cyan", lw=2))
a.set_title("photo and crop")
b.imshow(crop)
b.set_title(f"crop ({crop_size} x {crop_size} px)")
for ax in (a, b):
    ax.axis("off")
plt.tight_layout()
plt.show()

# %% [markdown]
# ## Find the mud

# %%
# how much less saturated each pixel is than its surroundings (slow step, done once)
saturation = np.asarray(Image.fromarray(crop).convert("HSV"))[..., 1].astype(float)
saturation = ndi.gaussian_filter(saturation, blur_sigma)
background = ndi.median_filter(saturation, size=background_px)
contrast = background - saturation


def mud_mask(threshold):
    return ndi.binary_opening(contrast > threshold)   # opening drops single-pixel speckle


mud = mud_mask(threshold)
print(f"{mud.mean():.1%} of the crop is mud")
fig, axes = plt.subplots(1, 1, figsize=(6, 6))
axes.imshow(mud, cmap="gray_r")
axes.set_title("mud mask (black = mud)")


plt.show()

# %% [markdown]
# ## Box counting
#
# Box sizes are the divisors of the crop size, so every box fits the crop exactly.

# %%
sizes = np.array([d for d in range(1, crop_size + 1) if crop_size % d == 0])
s, c = box_counts(grid_to_points(mud), sizes, n_offsets=5)

mids, slopes = local_slopes(s, c)
for m, sl in zip(mids, slopes):
    print(f"box size {m:7.1f} px ({m / crop_size:6.2%} of width): local slope {sl:.2f}")

# %%
# small-scale (line) dimension
D_line, _ = fit_dimension(s, c, *line_range)

# crossover: the smallest box size above the line range where the local slope reaches 1.9
above = (mids > line_range[1]) & (slopes >= 1.9)
crossover = mids[above][0] if above.any() else np.nan

print(f"small-scale dimension ({line_range[0]}-{line_range[1]} px): D = {D_line:.2f}")
print(f"crossover to space-filling: ~{crossover:.0f} px = {crossover / crop_size:.1%} of the crop width")
print("reference:", {k: round(float(v), 3) for k, v in reference_dimensions(int(mud.sum()), crop_size, crop_size, sizes, *line_range).items()})

plot_box_counting(s, c, D_line, line_range, "car photo")

# %% [markdown]
# ## How sensitive is this to the mud threshold?
#
# A higher threshold keeps only the clearest mud lines.
#

# %%
for t in [15, 20, 25, 30]:
    m = mud_mask(t)
    s_t, c_t = box_counts(grid_to_points(m), sizes, n_offsets=5)
    mids_t, slopes_t = local_slopes(s_t, c_t)
    above_t = (mids_t > line_range[1]) & (slopes_t >= 1.9)
    cross_t = mids_t[above_t][0] / crop_size if above_t.any() else np.nan
    print(f"threshold {t}: {m.mean():5.1%} mud, small-scale D = {fit_dimension(s_t, c_t, *line_range)[0]:.2f}, crossover = {cross_t:.1%} of width")

# %% [markdown]
#

"""Recreate the fixed-density Jeans-mass scaling plot used in the report.

The plot shows M_J / M_J(200 K) = (T / 200 K)^(3/2) over 100--1000 K.
It is an analytic scaling at fixed density, not a comparison between the
actual densities or Jeans masses of minihaloes and atomic-cooling haloes.
The plotting setup is adapted from the available jeans_mass_temperature.py script.
"""

import numpy as np
import matplotlib.pyplot as plt

# Temperature range and reference point [K].
temperature = np.linspace(100, 1000, 500)
reference_temperature = 200.0
normalized_jeans_mass = (temperature / reference_temperature) ** 1.5

fig, ax = plt.subplots(figsize=(12, 8.5))

ax.plot(temperature, normalized_jeans_mass, color="black", linewidth=3.0)

# Reference point and guide lines at 200 K.
ax.axvline(reference_temperature, color="black", linestyle="--", linewidth=1.8)
ax.axhline(1, color="black", linestyle=":", linewidth=2.1)
ax.scatter([reference_temperature], [1], color="black", s=85, zorder=3)

ax.set_title("Temperature dependence of the Jeans mass", fontsize=24, pad=14)
ax.set_xlabel("Gas temperature, T [K]", fontsize=22, labelpad=10)
ax.set_ylabel(
    r"Normalized Jeans mass, $M_J/M_J(200\,\mathrm{K})$",
    fontsize=22,
    labelpad=12,
)

ax.set_xlim(100, 1000)
ax.set_ylim(0, 11.7)
ax.set_xticks(np.arange(100, 1001, 100))
ax.set_yticks(np.arange(0, 12, 2))
ax.tick_params(axis="both", direction="in", labelsize=18)
for spine in ax.spines.values():
    spine.set_color("black")
ax.grid(False)

fig.tight_layout()
fig.savefig("figures/jeans_scaling.png", dpi=170, bbox_inches="tight", facecolor="white")
plt.close(fig)

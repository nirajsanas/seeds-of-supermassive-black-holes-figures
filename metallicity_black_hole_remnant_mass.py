"""Plot the maximum black-hole remnant masses reported by Mapelli (2016).

This is an author-generated summary of the reported maxima for the simulated
cluster samples, not a reproduction or digitisation of a figure in the paper.
The values refer to final black-hole remnants, not the more massive principal
stellar collision products before collapse.

Source: Mapelli, M. (2016), MNRAS, 459, 3432-3446.
https://doi.org/10.1093/mnras/stw869
"""

import numpy as np
import matplotlib.pyplot as plt

metallicities = [
    "Solar\n$Z/Z_\\odot = 1$",
    "Subsolar\n$Z/Z_\\odot = 0.1$",
    "Low\n$Z/Z_\\odot = 0.01$",
]
remnant_masses = [30, 254, 212]
value_labels = [
    r"$\lesssim 30\,M_\odot$",
    r"$254\,M_\odot$",
    r"$212\,M_\odot$",
]

fig, ax = plt.subplots(figsize=(12, 7.5))
bars = ax.bar(
    metallicities,
    remnant_masses,
    width=0.56,
    edgecolor="black",
    linewidth=1.2,
)

for bar, label in zip(bars, value_labels):
    ax.annotate(
        label,
        xy=(bar.get_x() + bar.get_width() / 2, bar.get_height()),
        xytext=(0, 7),
        textcoords="offset points",
        ha="center",
        va="bottom",
        fontsize=16,
    )

ax.set_title(
    "Maximum black-hole remnant mass of the principal collision product",
    fontsize=20,
    pad=12,
)
ax.set_ylabel(r"Maximum black-hole remnant mass ($M_\odot$)", fontsize=20)
ax.set_xlabel("Cluster metallicity", fontsize=18, labelpad=8)

ax.set_ylim(0, 300)
ax.set_yticks(np.arange(0, 301, 50))
ax.grid(axis="y", linestyle=":", linewidth=0.8, alpha=0.7)
ax.set_axisbelow(True)
ax.tick_params(axis="both", direction="out", labelsize=16)

fig.tight_layout()
fig.savefig("figures/mapelli2016_remnants.png", dpi=170, bbox_inches="tight", facecolor="white")
plt.close(fig)

"""Recreate the idealized Eddington-limited black-hole growth plot.

Reconstructed from the equation, assumptions and figure caption in the
seminar report. It assumes continuous accretion with fixed radiative
efficiency (epsilon = 0.1) and Eddington ratio (lambda_Edd = 1), represented
by a Salpeter e-folding time of 50 Myr.

The growth model is M(t) = M_seed * exp(t / t_Sal).
Source for the classical accretion timescale: Salpeter (1964), ApJ, 140,
796-800. https://doi.org/10.1086/147973
"""

import numpy as np
import matplotlib.pyplot as plt

salpeter_time = 50.0  # Myr
final_mass = 1e9      # Solar masses
seed_masses = [1e2, 1e5]
labels = [r"Light seed: $10^2\,M_\odot$", r"Heavy seed: $10^5\,M_\odot$"]

# Time needed for each seed to reach the same target mass.
reaching_times = [salpeter_time * np.log(final_mass / mass) for mass in seed_masses]
time = np.linspace(0, 900, 500)

fig, ax = plt.subplots(figsize=(7.2, 3.8))

for seed_mass, label in zip(seed_masses, labels):
    mass = seed_mass * np.exp(time / salpeter_time)
    ax.plot(time, np.log10(mass), linewidth=2.5, label=label)

# Target mass and the corresponding times for the two seed masses.
ax.axhline(np.log10(final_mass), color="0.35", linestyle="--", linewidth=1.3)
for reaching_time in reaching_times:
    ax.axvline(reaching_time, color="0.35", linestyle=":", linewidth=1.2)

ax.text(12, 9.15, r"$10^9\,M_\odot$", fontsize=10)
ax.set_title("Idealized continuous Eddington-limited growth")
ax.set_xlabel("Time since seed formation (Myr)")
ax.set_ylabel(r"$\log_{10}(M_\bullet/M_\odot)$")
ax.set_xlim(0, 900)
ax.set_ylim(1.5, 9.4)
ax.set_yticks(np.arange(2, 10, 1))
ax.grid(True, alpha=0.2)
ax.legend(loc="lower right", frameon=False, fontsize=9)
fig.tight_layout()

fig.savefig("figures/eddington_growth.png", dpi=240, facecolor="white")
plt.close(fig)

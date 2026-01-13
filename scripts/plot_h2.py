import os
import matplotlib.pyplot as plt

from vqe_molecules.hamiltonian import MoleculeSpec
from vqe_molecules.vqe_run import run_vqe

OUTDIR = "results"
os.makedirs(OUTDIR, exist_ok=True)

h2 = MoleculeSpec(
    name="H2",
    geometry=[("H", (0.0, 0.0, 0.0)), ("H", (0.0, 0.0, 0.735))],
    basis="sto3g",
)

res_jw = run_vqe(h2, mapping="jw", reps=2, maxiter=200, seed=42)
res_bk = run_vqe(h2, mapping="bk", reps=2, maxiter=200, seed=42)

# --- Plot 1: energies bar chart ---

import matplotlib.pyplot as plt

labels = ["JW", "BK"]
delta_mha = [
    res_jw.delta * 1000.0,
    res_bk.delta * 1000.0
]

plt.figure()
plt.scatter(labels, 
            delta_mha, 
            s=80)
plt.axhline(0.0, linestyle="--", linewidth=1, label="HF")
plt.ylabel("ΔE = E(VQE) − E(HF) [mHa]")
plt.title("H₂ correlation energy captured by VQE")
plt.legend()
plt.tight_layout()
plt.savefig(os.path.join(OUTDIR, "h2_delta_energy.png"), dpi=300)
plt.close()

# With wiskers 
labels = ["JW", "BK"]
vqe_energies = [res_jw.vqe_energy, res_bk.vqe_energy]
hf_energy = res_jw.hf_energy

plt.figure()
plt.scatter(labels, vqe_energies, s=80, label="VQE")
plt.errorbar(
    labels,
    vqe_energies,
    yerr=[abs(res_jw.vqe_energy - hf_energy),
          abs(res_bk.vqe_energy - hf_energy)],
    fmt="none",
    capsize=6,
)

plt.axhline(hf_energy, linestyle="--", label="HF")
plt.ylabel("Energy (Hartree)")
plt.title("H₂ energies: VQE vs HF")
plt.legend()
plt.tight_layout()
plt.savefig(os.path.join(OUTDIR, "h2_point_whisker.png"), dpi=300)
plt.close()



# --- Plot 2: convergence curves ---
plt.figure()
plt.plot(res_jw.energy_trace, label="JW")
plt.plot(res_bk.energy_trace, label="BK")
plt.axhline(res_jw.hf_energy, linestyle="--", label="HF")
plt.xlabel("Iteration")
plt.ylabel("Energy (Hartree)")
plt.title("VQE convergence (H2)")
plt.legend()
plt.tight_layout()
plt.savefig(os.path.join(OUTDIR, "h2_convergence.png"), dpi=300)
plt.close()

print("Saved:", os.path.join(OUTDIR, "h2_energies.png"))
print("Saved:", os.path.join(OUTDIR, "h2_convergence.png"))

import csv
import os

csv_path = os.path.join(OUTDIR, "h2_results.csv")

with open(csv_path, "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow([
        "molecule",
        "mapping",
        "hf_energy_ha",
        "vqe_energy_ha",
        "delta_ha",
        "delta_mha"
    ])
    for res in [res_jw, res_bk]:
        writer.writerow([
            res.molecule,
            res.mapping,
            res.hf_energy,
            res.vqe_energy,
            res.delta,
            res.delta * 1000.0
        ])

print("Saved:", csv_path)


from vqe_molecules.hamiltonian import MoleculeSpec
from vqe_molecules.vqe_run import run_vqe

# H2 at ~0.735 Å (common demo geometry)
h2 = MoleculeSpec(
    name="H2",
    geometry=[
        ("H", (0.0, 0.0, 0.0)),
        ("H", (0.0, 0.0, 0.735)),
    ],
    basis="sto3g",
)

for mapping in ["jw", "bk"]:
    res = run_vqe(h2, mapping=mapping, reps=2, maxiter=200, seed=42)
    print(res)

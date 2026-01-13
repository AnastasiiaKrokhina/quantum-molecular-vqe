from vqe_molecules.hamiltonian import MoleculeSpec
from vqe_molecules.vqe_run import run_vqe

# Simple LiH geometry (bond length ~1.6 Å for demos)
lih = MoleculeSpec(
    name="LiH",
    geometry=[
        ("Li", (0.0, 0.0, 0.0)),
        ("H", (0.0, 0.0, 1.6)),
    ],
    basis="sto3g",
)

for mapping in ["jw", "bk"]:
    res = run_vqe(lih, mapping=mapping, reps=2, maxiter=300, seed=42)
    print(res)

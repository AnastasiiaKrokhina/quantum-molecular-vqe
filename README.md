# Quantum Algorithms for Molecular Electronic Structure (VQE)

VQE implementation for small molecules (H₂, LiH) in **Qiskit**:
- Molecular Hamiltonian construction via **Qiskit Nature + PySCF**
- Fermion-to-qubit mappings: **Jordan–Wigner** and **Bravyi–Kitaev**
- Benchmarking VQE energies against **Hartree–Fock (HF)** reference

## Quick start

### 1) Install
```bash

# i run it on my windows laptop

wsl --install
wsl.exe -d Ubuntu
# ...

git clone # add link

python -m venv .venv
source .venv/bin/activate
pip install -U pip
pip install -e .
```
### 2) Run
```python
python scripts/run_h2.py

python scripts/run_h2.py
# VQEResult(molecule='H2', mapping='jw', ansatz='TwoLocal(reps=2)', optimizer='SLSQP(maxiter=200)', vqe_energy=-1.137302479465208, hf_energy=-1.116998996754004, delta=-0.02030348271120408)
# VQEResult(molecule='H2', mapping='bk', ansatz='TwoLocal(reps=2)', optimizer='SLSQP(maxiter=200)', vqe_energy=-1.1372748911954855, hf_energy=-1.116998996754004, delta=-0.02027589444148159)
python scripts/plot_h2.py

python scripts/run_lih.py
```

## My results

<details>
<summary><strong>Raw numerical results (CSV)</strong></summary>

| Molecule | Mapping | HF energy (Ha) | VQE energy (Ha) | ΔE (Ha) | ΔE (mHa) |
|---------|---------|---------------|---------------|--------|----------|
| H₂ | JW | -1.116999 | -1.137306 | -0.020307 | -20.307 |
| H₂ | BK | -1.116999 | -1.137306 | -0.020307 | -20.307 |


</details> 

![VQE convergence for H₂](results/h2_convergence.png)

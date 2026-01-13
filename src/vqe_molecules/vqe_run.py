from __future__ import annotations

from dataclasses import dataclass
from typing import Literal, Optional

import numpy as np

from qiskit_aer import Aer
from qiskit.primitives import StatevectorEstimator as Estimator
from qiskit_algorithms.minimum_eigensolvers import VQE
from qiskit_algorithms.optimizers import SLSQP
from qiskit.circuit.library import TwoLocal

from qiskit_nature.second_q.algorithms import GroundStateEigensolver
from qiskit_algorithms import NumPyMinimumEigensolver
from qiskit_nature.second_q.drivers import PySCFDriver
from qiskit_nature.second_q.formats.molecule_info import MoleculeInfo


from .hamiltonian import MoleculeSpec, build_problem, qubit_hamiltonian, Mapping


@dataclass
class VQEResult:
    molecule: str
    mapping: str
    ansatz: str
    optimizer: str
    vqe_energy: float
    hf_energy: float
    delta: float
    energy_trace: List[float]

def compute_reference_hf_energy(spec) -> float:
    symbols = [atom for atom, _ in spec.geometry]
    coords  = [xyz for _, xyz in spec.geometry]

    mol = MoleculeInfo(
        symbols=symbols,
        coords=coords,
        charge=getattr(spec, "charge", 0),
        multiplicity=getattr(spec, "multiplicity", 1),
    )

    driver = PySCFDriver.from_molecule(mol, basis=spec.basis)
    problem = driver.run()

    # HF reference = nuclear repulsion + electronic energy at HF
    # In Qiskit Nature this is typically accessible via the "reference_energy".
    e = problem.reference_energy
    return float(e)



def run_vqe(
    spec: MoleculeSpec,
    mapping: Mapping = "jw",
    reps: int = 2,
    maxiter: int = 200,
    seed: int = 42,
) -> VQEResult:
    np.random.seed(seed)

    energy_trace = []

    def callback(eval_count, parameters, mean, std):
        energy_trace.append(float(mean))


    problem = build_problem(spec)
    qubit_op, converter = qubit_hamiltonian(problem, mapping=mapping)

    backend = Aer.get_backend("aer_simulator_statevector")

    # Modern Qiskit uses primitives; Estimator is fine for statevector simulator
    estimator = Estimator()

    ansatz = TwoLocal(
        qubit_op.num_qubits,
        rotation_blocks=["ry", "rz"],
        entanglement_blocks="cx",
        entanglement="full",
        reps=reps,
    )

    optimizer = SLSQP(maxiter=maxiter)

    vqe = VQE(estimator=estimator, 
              ansatz=ansatz, 
              optimizer=optimizer,
              initial_point=None,
              callback=callback,)

    # Wrap into GroundStateEigensolver for consistent interpretation
    gss = GroundStateEigensolver(converter, vqe)
    result = gss.solve(problem)

    vqe_energy = float(result.total_energies[0].real)
    hf_energy = compute_reference_hf_energy(spec)
    return VQEResult(
        molecule=spec.name,
        mapping=mapping,
        ansatz=f"TwoLocal(reps={reps})",
        optimizer=f"SLSQP(maxiter={maxiter})",
        vqe_energy=vqe_energy,
        hf_energy=hf_energy,
        delta=vqe_energy - hf_energy,
        energy_trace=energy_trace
    )

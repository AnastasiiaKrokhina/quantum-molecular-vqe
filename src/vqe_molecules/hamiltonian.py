from __future__ import annotations

from dataclasses import dataclass
from typing import Literal, Tuple

from qiskit_nature.second_q.drivers import PySCFDriver
from qiskit_nature.second_q.formats.molecule_info import MoleculeInfo
from qiskit_nature.second_q.mappers import JordanWignerMapper, BravyiKitaevMapper
from qiskit_nature.second_q.problems import ElectronicStructureProblem
from qiskit_nature.second_q.drivers import PySCFDriver
from qiskit_nature.second_q.formats.molecule_info import MoleculeInfo


Mapping = Literal["jw", "bk"]


@dataclass(frozen=True)
class MoleculeSpec:
    name: str
    geometry: list[Tuple[str, Tuple[float, float, float]]]
    charge: int = 0
    multiplicity: int = 1
    basis: str = "sto3g"

def build_problem(spec):
    # spec.geometry = [("H",(0,0,0)), ("H",(0,0,0.735)), ...]
    symbols = [atom for atom, _ in spec.geometry]
    coords  = [xyz for _, xyz in spec.geometry]

    mol = MoleculeInfo(
        symbols=symbols,
        coords=coords,
        charge=getattr(spec, "charge", 0),
        multiplicity=getattr(spec, "multiplicity", 1),
    )

    driver = PySCFDriver.from_molecule(mol, basis=spec.basis)

    # New API: this already returns the problem
    problem = driver.run()
    return problem


def qubit_hamiltonian(problem: ElectronicStructureProblem, mapping: Mapping):
    second_q_op = problem.hamiltonian.second_q_op()

    if mapping == "jw":
        mapper = JordanWignerMapper()
    elif mapping == "bk":
        mapper = BravyiKitaevMapper()
    else:
        raise ValueError("mapping must be 'jw' or 'bk'")

    # Map SecondQuantizedOp -> qubit operator
    qubit_op = mapper.map(second_q_op)

    # If your later code expects a SparsePauliOp, convert (safe for most VQE code):
    try:
        qubit_op = qubit_op.primitive  # often a SparsePauliOp inside a PauliSumOp-like wrapper
    except Exception:
        pass

    return qubit_op, mapper


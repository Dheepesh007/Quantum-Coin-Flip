"""Quantum circuit construction, simulator initialization, and visualization helpers."""

from __future__ import annotations

from typing import Any

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import qiskit
import qiskit_aer
from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator


class QuantumSimulationError(RuntimeError):
    """Raised when Qiskit circuit construction or AerSimulator execution fails."""


def get_simulator() -> AerSimulator:
    """Initialize and return a Qiskit AerSimulator instance."""
    try:
        return AerSimulator()
    except Exception as exc:
        raise QuantumSimulationError(
            f"Failed to initialize Qiskit AerSimulator: {exc}"
        ) from exc


def get_backend_info() -> dict[str, Any]:
    """Return metadata about the active Qiskit AerSimulator backend."""
    try:
        simulator = get_simulator()
        return {
            "status": "Online",
            "backend_name": simulator.name,
            "qiskit_version": getattr(qiskit, "__version__", "unknown"),
            "aer_version": getattr(qiskit_aer, "__version__", "unknown"),
            "is_hardware": False,
            "description": "Local Qiskit AerSimulator (classical simulation of quantum circuits)",
        }
    except Exception as exc:
        return {
            "status": f"Error: {exc}",
            "backend_name": "unavailable",
            "qiskit_version": getattr(qiskit, "__version__", "unknown"),
            "aer_version": getattr(qiskit_aer, "__version__", "unknown"),
            "is_hardware": False,
            "description": "Simulator initialization failed.",
        }


def build_coin_flip_circuit() -> QuantumCircuit:
    """Construct a 1-qubit, 1-classical-bit Hadamard coin flip circuit."""
    qc = QuantumCircuit(1, 1, name="quantum_coin_flip")
    # Put qubit 0 from |0⟩ into equal superposition: H|0⟩ = (|0⟩ + |1⟩) / √2
    qc.h(0)
    # Collapse superposition via projective measurement into classical bit 0
    qc.measure(0, 0)
    return qc


def build_multi_qubit_circuit(num_qubits: int) -> QuantumCircuit:
    """Construct an n-qubit Hadamard superposition circuit with full measurement."""
    if not isinstance(num_qubits, int) or num_qubits < 1 or num_qubits > 24:
        raise ValueError("num_qubits must be an integer between 1 and 24.")

    qc = QuantumCircuit(num_qubits, num_qubits, name=f"quantum_rng_{num_qubits}q")
    for q in range(num_qubits):
        # Apply Hadamard gate to each qubit independently
        qc.h(q)
    qc.measure(range(num_qubits), range(num_qubits))
    return qc


def build_dice_circuit() -> QuantumCircuit:
    """Construct a 3-qubit Hadamard circuit for quantum dice rejection sampling."""
    qc = QuantumCircuit(3, 3, name="quantum_dice_3q")
    # 3 qubits in superposition span 2^3 = 8 basis states (|000⟩ through |111⟩)
    for q in range(3):
        qc.h(q)
    qc.measure([0, 1, 2], [0, 1, 2])
    return qc


def run_circuit(
    qc: QuantumCircuit,
    shots: int = 1,
    memory: bool = False,
) -> dict[str, Any]:
    """Transpile and execute a QuantumCircuit on Qiskit AerSimulator."""
    if not isinstance(shots, int) or shots < 1:
        raise ValueError("shots must be a positive integer.")

    try:
        simulator = get_simulator()
        compiled = transpile(qc, simulator)
        job = simulator.run(compiled, shots=shots, memory=memory)
        result = job.result()
        counts = result.get_counts(compiled)
        if not counts:
            raise QuantumSimulationError("Simulator returned empty measurement counts.")

        output: dict[str, Any] = {
            "counts": dict(counts),
            "shots": shots,
            "backend_name": simulator.name,
        }
        if memory:
            output["memory"] = list(result.get_memory(compiled))
        return output
    except QuantumSimulationError:
        raise
    except Exception as exc:
        raise QuantumSimulationError(
            f"Circuit execution failed on AerSimulator: {exc}"
        ) from exc


def get_circuit_metadata(qc: QuantumCircuit) -> dict[str, Any]:
    """Extract structural metadata and gate counts from a QuantumCircuit."""
    ops = {str(k): int(v) for k, v in qc.count_ops().items()}
    gate_names = [
        inst.operation.name
        for inst in qc.data
        if inst.operation.name not in ("measure", "barrier")
    ]
    return {
        "name": qc.name,
        "num_qubits": qc.num_qubits,
        "num_clbits": qc.num_clbits,
        "depth": qc.depth(),
        "size": qc.size(),
        "count_ops": ops,
        "gate_names": sorted(set(gate_names)),
        "measurement_count": ops.get("measure", 0),
    }


def circuit_to_text(qc: QuantumCircuit) -> str:
    """Return an ASCII/Unicode text diagram of the Qiskit circuit."""
    return str(qc.draw(output="text"))


def circuit_to_figure(qc: QuantumCircuit) -> plt.Figure:
    """Render a Qiskit circuit diagram as a dark-themed Matplotlib Figure."""
    style = {
        "backgroundcolor": "#0B1120",
        "textcolor": "#E2E8F0",
        "linecolor": "#64748B",
        "creglinecolor": "#38BDF8",
        "gatetextcolor": "#F8FAFC",
        "gatefacecolor": "#6D28D9",
        "barrierfacecolor": "#334155",
        "displaycolor": {
            "h": ("#7C3AED", "#FFFFFF"),
            "measure": ("#0284C7", "#FFFFFF"),
        },
    }
    try:
        fig = qc.draw(output="mpl", style=style)
        fig.patch.set_facecolor("#0B1120")
        return fig
    except Exception:
        # Fallback to default mpl style if custom style keys differ across Qiskit versions
        fig = qc.draw(output="mpl")
        return fig

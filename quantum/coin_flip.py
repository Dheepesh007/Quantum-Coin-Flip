"""Quantum Coin Flip module using a 1-qubit Hadamard circuit on Qiskit AerSimulator."""

from __future__ import annotations

import time
from typing import Any

from quantum.circuit_builder import build_coin_flip_circuit, run_circuit


def flip_quantum_coin() -> dict[str, Any]:
    """
    Execute a single-qubit Hadamard coin flip on Qiskit AerSimulator.

    Measurement mapping:
        '0' -> HEADS
        '1' -> TAILS
    """
    start = time.perf_counter()
    qc = build_coin_flip_circuit()
    sim_result = run_circuit(qc, shots=1, memory=True)
    elapsed_ms = (time.perf_counter() - start) * 1000.0

    memory = sim_result.get("memory", [])
    counts = sim_result["counts"]
    measured_bit = memory[0] if memory else next(iter(counts.keys()))
    label = "HEADS" if measured_bit == "0" else "TAILS"

    return {
        "bit": measured_bit,
        "label": label,
        "counts": counts,
        "shots": 1,
        "num_qubits": 1,
        "backend_name": sim_result["backend_name"],
        "execution_time_ms": round(elapsed_ms, 3),
        "circuit": qc,
    }

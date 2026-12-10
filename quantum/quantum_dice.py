"""Quantum Dice module using a 3-qubit Hadamard circuit and rejection sampling."""

from __future__ import annotations

import time
from typing import Any

from quantum.circuit_builder import QuantumSimulationError, build_dice_circuit, run_circuit


def roll_quantum_dice(max_attempts: int = 100) -> dict[str, Any]:
    """
    Roll a fair 6-sided quantum die using 3 qubits and rejection sampling.

    Three qubits in superposition yield 8 equiprobable outcomes (000..111 -> 0..7).
    Outcomes 1..6 are accepted; 0 (000) and 7 (111) are rejected and the circuit
    is re-executed to avoid modulo bias.
    """
    if not isinstance(max_attempts, int) or max_attempts < 1:
        raise ValueError("max_attempts must be a positive integer.")

    qc = build_dice_circuit()
    attempt_history: list[dict[str, Any]] = []
    aggregated_counts: dict[str, int] = {}
    backend_name = "aer_simulator"

    start = time.perf_counter()
    for attempt_idx in range(1, max_attempts + 1):
        sim_result = run_circuit(qc, shots=1, memory=True)
        backend_name = sim_result["backend_name"]
        memory = sim_result.get("memory", [])
        bitstring = memory[0] if memory else next(iter(sim_result["counts"].keys()))
        value = int(bitstring, 2)

        aggregated_counts[bitstring] = aggregated_counts.get(bitstring, 0) + 1
        accepted = 1 <= value <= 6
        attempt_history.append(
            {
                "attempt": attempt_idx,
                "bitstring": bitstring,
                "decimal": value,
                "accepted": accepted,
            }
        )

        if accepted:
            elapsed_ms = (time.perf_counter() - start) * 1000.0
            return {
                "dice_value": value,
                "bitstring": bitstring,
                "attempts": attempt_idx,
                "rejected_attempts": attempt_idx - 1,
                "attempt_history": attempt_history,
                "counts": aggregated_counts,
                "num_qubits": 3,
                "shots": attempt_idx,
                "backend_name": backend_name,
                "execution_time_ms": round(elapsed_ms, 3),
                "circuit": qc,
            }

    raise QuantumSimulationError(
        f"Quantum dice rejection sampling did not yield 1-6 within {max_attempts} attempts."
    )

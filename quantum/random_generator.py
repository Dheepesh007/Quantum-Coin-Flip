"""Batch Quantum Random Bit Generator using multi-qubit Hadamard circuits."""

from __future__ import annotations

import math
import time
from typing import Any

from quantum.circuit_builder import build_multi_qubit_circuit, run_circuit

MAX_BATCH_BITS = 10000
DEFAULT_BATCH_QUBITS = 8


def generate_quantum_random_bits(
    num_bits: int,
    num_qubits: int | None = None,
) -> dict[str, Any]:
    """
    Generate `num_bits` quantum random bits using a multi-qubit Hadamard circuit.

    Uses individual shot memory from AerSimulator to preserve the exact
    chronological bitstream rather than reconstructing from aggregated counts.
    """
    if not isinstance(num_bits, int) or num_bits < 1 or num_bits > MAX_BATCH_BITS:
        raise ValueError(
            f"num_bits must be an integer between 1 and {MAX_BATCH_BITS}."
        )

    if num_qubits is None:
        # Use up to 8 qubits (or fewer when requesting < 8 bits) for multi-qubit sampling
        num_qubits = min(num_bits, DEFAULT_BATCH_QUBITS)
    elif not isinstance(num_qubits, int) or num_qubits < 1 or num_qubits > 16:
        raise ValueError("num_qubits must be an integer between 1 and 16.")

    shots = math.ceil(num_bits / num_qubits)

    start = time.perf_counter()
    qc = build_multi_qubit_circuit(num_qubits)
    sim_result = run_circuit(qc, shots=shots, memory=True)
    elapsed_ms = (time.perf_counter() - start) * 1000.0

    # Concatenate chronological shot memory and trim to exact requested length
    shot_memory: list[str] = sim_result["memory"]
    raw_bitstream = "".join(shot_memory)
    bitstream = raw_bitstream[:num_bits]

    zeros = bitstream.count("0")
    ones = bitstream.count("1")
    total = len(bitstream)

    return {
        "bitstream": bitstream,
        "bits": [int(b) for b in bitstream],
        "total_bits": total,
        "zeros": zeros,
        "ones": ones,
        "zero_percentage": round((zeros / total) * 100.0, 2) if total else 0.0,
        "one_percentage": round((ones / total) * 100.0, 2) if total else 0.0,
        "bit_counts": {"0": zeros, "1": ones},
        "circuit_counts": sim_result["counts"],
        "num_qubits": num_qubits,
        "shots": shots,
        "backend_name": sim_result["backend_name"],
        "execution_time_ms": round(elapsed_ms, 3),
        "circuit": qc,
    }

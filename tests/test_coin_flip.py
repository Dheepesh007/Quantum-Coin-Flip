"""Automated tests for Quantum Coin Flip circuit and execution."""

from __future__ import annotations

from quantum.circuit_builder import build_coin_flip_circuit, get_circuit_metadata
from quantum.coin_flip import flip_quantum_coin


def test_coin_flip_circuit_structure() -> None:
    """Verify 1-qubit, 1-classical-bit circuit with Hadamard and measurement."""
    qc = build_coin_flip_circuit()
    meta = get_circuit_metadata(qc)

    assert meta["num_qubits"] == 1
    assert meta["num_clbits"] == 1
    assert meta["count_ops"].get("h") == 1
    assert meta["count_ops"].get("measure") == 1
    assert "h" in meta["gate_names"]


def test_flip_quantum_coin_execution() -> None:
    """Verify AerSimulator executes the coin flip and returns valid outcome."""
    result = flip_quantum_coin()

    assert result["bit"] in ("0", "1")
    expected_label = "HEADS" if result["bit"] == "0" else "TAILS"
    assert result["label"] == expected_label
    assert result["shots"] == 1
    assert result["num_qubits"] == 1
    assert sum(result["counts"].values()) == 1
    assert result["backend_name"] == "aer_simulator"

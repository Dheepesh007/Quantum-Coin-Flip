"""Automated tests for Quantum Dice rejection sampling."""

from __future__ import annotations

from quantum.circuit_builder import build_dice_circuit, get_circuit_metadata
from quantum.quantum_dice import roll_quantum_dice


def test_dice_circuit_structure() -> None:
    """Verify 3-qubit Hadamard circuit for quantum dice."""
    qc = build_dice_circuit()
    meta = get_circuit_metadata(qc)

    assert meta["num_qubits"] == 3
    assert meta["num_clbits"] == 3
    assert meta["count_ops"].get("h") == 3
    assert meta["count_ops"].get("measure") == 3


def test_dice_rejection_sampling_range() -> None:
    """Verify repeated quantum dice rolls always yield 1..6 and track attempts."""
    for _ in range(20):
        result = roll_quantum_dice()
        assert 1 <= result["dice_value"] <= 6
        assert result["attempts"] >= 1
        assert len(result["attempt_history"]) == result["attempts"]
        assert result["attempt_history"][-1]["accepted"] is True
        assert result["attempt_history"][-1]["decimal"] == result["dice_value"]
        for rejected in result["attempt_history"][:-1]:
            assert rejected["accepted"] is False
            assert rejected["decimal"] in (0, 7)

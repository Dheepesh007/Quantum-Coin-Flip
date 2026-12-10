"""Automated tests for Batch Quantum Random Bit Generator."""

from __future__ import annotations

import pytest

from quantum.circuit_builder import build_multi_qubit_circuit, get_circuit_metadata
from quantum.random_generator import generate_quantum_random_bits


def test_multi_qubit_circuit_construction() -> None:
    """Verify multi-qubit circuit applies Hadamard and measure to every qubit."""
    qc = build_multi_qubit_circuit(5)
    meta = get_circuit_metadata(qc)

    assert meta["num_qubits"] == 5
    assert meta["num_clbits"] == 5
    assert meta["count_ops"].get("h") == 5
    assert meta["count_ops"].get("measure") == 5


@pytest.mark.parametrize("num_bits", [10, 50, 100])
def test_batch_random_bit_generation_lengths(num_bits: int) -> None:
    """Verify generated bitstring length and zero/one count totals."""
    result = generate_quantum_random_bits(num_bits=num_bits)

    assert result["total_bits"] == num_bits
    assert len(result["bitstream"]) == num_bits
    assert set(result["bitstream"]).issubset({"0", "1"})
    assert result["zeros"] + result["ones"] == num_bits
    assert result["bit_counts"]["0"] == result["zeros"]
    assert result["bit_counts"]["1"] == result["ones"]
    assert result["backend_name"] == "aer_simulator"


def test_batch_random_statistical_tolerance() -> None:
    """Verify 500 quantum random bits fall within reasonable binomial tolerance."""
    result = generate_quantum_random_bits(num_bits=500, num_qubits=8)
    zero_pct = result["zero_percentage"]
    one_pct = result["one_percentage"]

    assert 35.0 <= zero_pct <= 65.0
    assert 35.0 <= one_pct <= 65.0
    assert abs((zero_pct + one_pct) - 100.0) < 0.05


def test_batch_random_invalid_inputs() -> None:
    """Verify invalid bit counts and qubit counts raise ValueError."""
    with pytest.raises(ValueError):
        generate_quantum_random_bits(0)
    with pytest.raises(ValueError):
        generate_quantum_random_bits(20000)
    with pytest.raises(ValueError):
        generate_quantum_random_bits(10, num_qubits=0)

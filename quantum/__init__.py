"""Quantum computing modules powered by Qiskit and Qiskit Aer."""

from quantum.circuit_builder import (
    QuantumSimulationError,
    build_coin_flip_circuit,
    build_dice_circuit,
    build_multi_qubit_circuit,
    circuit_to_figure,
    circuit_to_text,
    get_backend_info,
    get_circuit_metadata,
    get_simulator,
)
from quantum.coin_flip import flip_quantum_coin
from quantum.quantum_dice import roll_quantum_dice
from quantum.random_generator import generate_quantum_random_bits

__all__ = [
    "QuantumSimulationError",
    "build_coin_flip_circuit",
    "build_dice_circuit",
    "build_multi_qubit_circuit",
    "circuit_to_figure",
    "circuit_to_text",
    "flip_quantum_coin",
    "generate_quantum_random_bits",
    "get_backend_info",
    "get_circuit_metadata",
    "get_simulator",
    "roll_quantum_dice",
]

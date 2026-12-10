"""About Quantum Computing — beginner-friendly educational reference."""

from __future__ import annotations

import pandas as pd
import streamlit as st

from database.history import ExperimentHistoryDB
from pages.ui_components import render_page_header


def render(_db: ExperimentHistoryDB) -> None:
    """Render the About Quantum Computing educational page."""
    render_page_header(
        "About Quantum Computing",
        "A beginner-friendly guide to the quantum principles powering QUANTUM LAB.",
    )

    sections = [
        (
            "1. What is Quantum Computing?",
            "Quantum computing uses the laws of quantum mechanics—such as superposition, "
            "interference, and entanglement—to process information. Instead of manipulating "
            "deterministic voltage levels like classical processors, quantum computers "
            "evolve quantum states using unitary logic gates.",
        ),
        (
            "2. What is a Qubit?",
            "A qubit (quantum bit) is the fundamental unit of quantum information. "
            "While a classical bit is strictly 0 or 1, a qubit can exist in a linear "
            "combination (superposition) of the basis states |0⟩ and |1⟩ until measured.",
        ),
    ]

    for title, body in sections:
        st.markdown(
            f"""
            <div class="ql-card">
                <div class="ql-section-title">{title}</div>
                <p style="color:#CBD5E1; margin:0;">{body}</p>
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.markdown('<div class="ql-section-title">3. Classical Bits vs Quantum Bits</div>', unsafe_allow_html=True)
    comp_df = pd.DataFrame(
        [
            {
                "Property": "Allowed State",
                "Classical Bit": "Either 0 or 1",
                "Quantum Bit (Qubit)": "Superposition α|0⟩ + β|1⟩",
            },
            {
                "Property": "Representation",
                "Classical Bit": "Deterministic scalar (0 or 1)",
                "Quantum Bit (Qubit)": "2D complex state vector (Bloch sphere)",
            },
            {
                "Property": "Reading / Measurement",
                "Classical Bit": "Non-destructive read",
                "Quantum Bit (Qubit)": "Probabilistic collapse to |0⟩ or |1⟩",
            },
            {
                "Property": "N-Bit State Space",
                "Classical Bit": "One of 2^N states at a time",
                "Quantum Bit (Qubit)": "2^N complex amplitudes simultaneously",
            },
        ]
    )
    st.dataframe(comp_df, use_container_width=True, hide_index=True)

    st.markdown(
        """
        <div class="ql-card">
            <div class="ql-section-title">4. Quantum Superposition</div>
            <p style="color:#CBD5E1;">
                A general single-qubit state is written in Dirac (bra-ket) notation as:
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.latex(r"|\psi\rangle = \alpha|0\rangle + \beta|1\rangle, \quad |\alpha|^2 + |\beta|^2 = 1")

    st.markdown(
        """
        <div class="ql-card">
            <div class="ql-section-title">5. Hadamard Gate (H)</div>
            <p style="color:#CBD5E1;">
                The Hadamard gate transforms a definite basis state <code>|0⟩</code> into an
                equal superposition of <code>|0⟩</code> and <code>|1⟩</code>. It is the core
                operation behind the Quantum Coin Flip and Quantum Random Bit Generator.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.latex(r"H|0\rangle = \frac{|0\rangle + |1\rangle}{\sqrt{2}}")

    more_sections = [
        (
            "6. Quantum Measurement",
            "Measurement extracts a classical bit (0 or 1) from a qubit. According to the "
            "Born rule, the probability of observing 0 is |α|² and the probability of "
            "observing 1 is |β|². For H|0⟩, both probabilities equal (1/√2)² = 0.50 (50%).",
        ),
        (
            "7. Measurement Collapse",
            "Before measurement, the qubit is in a coherent superposition. The act of "
            "measurement irreversibly collapses the state into whichever classical basis "
            "state (|0⟩ or |1⟩) was observed.",
        ),
        (
            "8. Quantum Circuits",
            "A quantum circuit is a sequence of quantum gates, wires (qubits), and "
            "measurement operations arranged in time from left to right. In Qiskit, "
            "QuantumCircuit(n, m) creates n qubits and m classical bits.",
        ),
        (
            "9. Quantum Simulator vs Real Quantum Hardware",
            "A local simulator (such as Qiskit AerSimulator) computes quantum state "
            "evolution mathematically on a classical CPU and samples outcomes using "
            "classical pseudorandom number generators. Real quantum hardware (QPUs) "
            "physically manipulates superconducting qubits or trapped ions, where "
            "measurement outcomes arise from genuine quantum-mechanical indeterminacy "
            "(alongside physical hardware noise).",
        ),
    ]

    for title, body in more_sections:
        st.markdown(
            f"""
            <div class="ql-card">
                <div class="ql-section-title">{title}</div>
                <p style="color:#CBD5E1; margin:0;">{body}</p>
            </div>
            """,
            unsafe_allow_html=True,
        )

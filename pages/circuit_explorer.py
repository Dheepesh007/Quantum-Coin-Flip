"""Quantum Circuit Explorer page — interactive step-by-step Qiskit circuit inspection."""

from __future__ import annotations

import matplotlib.pyplot as plt
import streamlit as st
from qiskit import QuantumCircuit

from database.history import ExperimentHistoryDB
from pages.ui_components import render_metric_card, render_page_header
from quantum.circuit_builder import circuit_to_figure, circuit_to_text, get_circuit_metadata


def _build_stage_circuit(stage: str, num_qubits: int = 1) -> QuantumCircuit:
    qc = QuantumCircuit(num_qubits, num_qubits, name=f"explorer_{stage}")
    if stage in ("hadamard", "measurement"):
        for q in range(num_qubits):
            qc.h(q)
    if stage == "measurement":
        qc.measure(range(num_qubits), range(num_qubits))
    return qc


def render(_db: ExperimentHistoryDB) -> None:
    """Render the Quantum Circuit Explorer page."""
    render_page_header(
        "Quantum Circuit Explorer",
        "Inspect each stage of a Qiskit quantum circuit from |0⟩ initialization to Hadamard superposition and measurement.",
    )

    c_stage, c_qubits = st.columns([1.4, 1.0])
    with c_stage:
        stage_label = st.radio(
            "Select Circuit Construction Stage",
            options=[
                "1. Initial State |0⟩",
                "2. Hadamard Gate (H)",
                "3. Quantum Measurement",
            ],
            horizontal=True,
        )
    with c_qubits:
        num_qubits = int(st.slider("Number of Qubits", min_value=1, max_value=4, value=1))

    stage_map = {
        "1. Initial State |0⟩": "init",
        "2. Hadamard Gate (H)": "hadamard",
        "3. Quantum Measurement": "measurement",
    }
    stage_key = stage_map[stage_label]
    qc = _build_stage_circuit(stage_key, num_qubits=num_qubits)
    meta = get_circuit_metadata(qc)

    # Metadata cards
    m1, m2, m3, m4 = st.columns(4)
    with m1:
        render_metric_card("Qubits", meta["num_qubits"], "Quantum register")
    with m2:
        render_metric_card("Classical Bits", meta["num_clbits"], "Measurement register")
    with m3:
        render_metric_card("Circuit Depth", meta["depth"], "Sequential layers")
    with m4:
        gates_str = ", ".join(meta["gate_names"]) if meta["gate_names"] else "None"
        render_metric_card("Quantum Gates", gates_str, f"Measures: {meta['measurement_count']}")

    left_col, right_col = st.columns([1.15, 1.0])
    with left_col:
        st.markdown('<div class="ql-section-title">Qiskit Circuit Diagram</div>', unsafe_allow_html=True)
        try:
            fig = circuit_to_figure(qc)
            st.pyplot(fig, use_container_width=True)
            plt.close(fig)
        except Exception:
            st.code(circuit_to_text(qc), language="text")

        with st.expander("View ASCII Circuit Representation"):
            st.code(circuit_to_text(qc), language="text")

    with right_col:
        st.markdown('<div class="ql-section-title">Stage-by-Stage Explanation</div>', unsafe_allow_html=True)
        if stage_key == "init":
            st.markdown(
                """
                <div class="ql-card">
                    <h4 style="margin-top:0; color:#38BDF8;">Before H: Qubit is in |0⟩</h4>
                    <p style="color:#CBD5E1;">
                        Every qubit in Qiskit is initialized to the ground state <code>|0⟩</code>.
                        There is no superposition yet: measuring right now would yield <code>0</code>
                        with 100% certainty.
                    </p>
                </div>
                """,
                unsafe_allow_html=True,
            )
            st.latex(r"|\psi_0\rangle = |0\rangle = \begin{bmatrix} 1 \\ 0 \end{bmatrix}")
        elif stage_key == "hadamard":
            st.markdown(
                """
                <div class="ql-card">
                    <h4 style="margin-top:0; color:#A855F7;">After H: Qubit enters equal superposition</h4>
                    <p style="color:#CBD5E1;">
                        The <strong>Hadamard gate (H)</strong> rotates the state vector so that
                        <code>|0⟩</code> and <code>|1⟩</code> have equal probability amplitudes
                        (<code>1/√2</code> each).
                    </p>
                </div>
                """,
                unsafe_allow_html=True,
            )
            st.latex(
                r"H = \frac{1}{\sqrt{2}}\begin{bmatrix} 1 & 1 \\ 1 & -1 \end{bmatrix}, \quad "
                r"H|0\rangle = \frac{|0\rangle + |1\rangle}{\sqrt{2}}"
            )
        else:
            st.markdown(
                """
                <div class="ql-card">
                    <h4 style="margin-top:0; color:#22C55E;">After Measurement: Qubit produces 0 or 1</h4>
                    <p style="color:#CBD5E1;">
                        The <code>measure</code> operation projects each qubit onto the computational
                        basis <code>{|0⟩, |1⟩}</code> and records the classical bit result
                        <code>0</code> or <code>1</code> with 50% theoretical probability each.
                    </p>
                </div>
                """,
                unsafe_allow_html=True,
            )
            st.latex(r"P(0) = \left|\frac{1}{\sqrt{2}}\right|^2 = 0.50, \quad P(1) = \left|\frac{1}{\sqrt{2}}\right|^2 = 0.50")

        st.markdown('<div class="ql-section-title">Operation Breakdown</div>', unsafe_allow_html=True)
        st.json(meta["count_ops"])

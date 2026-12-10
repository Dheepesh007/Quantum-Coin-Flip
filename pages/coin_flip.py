"""Quantum Coin Flip page — 1-qubit Hadamard superposition & measurement."""

from __future__ import annotations

import matplotlib.pyplot as plt
import streamlit as st

from database.history import DatabaseError, ExperimentHistoryDB
from pages.ui_components import (
    render_metric_card,
    render_page_header,
    render_simulator_notice,
)
from quantum.circuit_builder import (
    QuantumSimulationError,
    build_coin_flip_circuit,
    circuit_to_figure,
    circuit_to_text,
)
from quantum.coin_flip import flip_quantum_coin


def render(db: ExperimentHistoryDB) -> None:
    """Render the interactive Quantum Coin Flip module."""
    render_page_header(
        "Quantum Coin Flip",
        "Flip a virtual coin powered by a 1-qubit Qiskit Hadamard circuit on AerSimulator.",
    )

    if "coin_flip_result" not in st.session_state:
        st.session_state["coin_flip_result"] = None
    if "coin_flip_counter" not in st.session_state:
        st.session_state["coin_flip_counter"] = 0

    left_col, right_col = st.columns([1.05, 1.2])

    with left_col:
        st.markdown('<div class="ql-card">', unsafe_allow_html=True)
        flip_clicked = st.button(
            "🪙 FLIP QUANTUM COIN",
            type="primary",
            use_container_width=True,
            key="flip_coin_btn",
        )
        if flip_clicked:
            try:
                result = flip_quantum_coin()
                st.session_state["coin_flip_result"] = result
                st.session_state["coin_flip_counter"] += 1

                bit = result["bit"]
                zeros = 1 if bit == "0" else 0
                ones = 1 if bit == "1" else 0
                try:
                    db.record_experiment(
                        experiment_type="Coin Flip",
                        num_qubits=1,
                        shots=1,
                        counts=result["counts"],
                        result_summary=f"{result['label']} ({bit})",
                        backend_name=result["backend_name"],
                        zeros_count=zeros,
                        ones_count=ones,
                        details={"bit": bit, "label": result["label"]},
                    )
                except DatabaseError as db_exc:
                    st.warning(f"Flip succeeded, but could not save to history: {db_exc}")
            except QuantumSimulationError as exc:
                st.error(f"Quantum circuit execution error: {exc}")

        res = st.session_state["coin_flip_result"]
        if res is None:
            st.markdown(
                """
                <div class="ql-coin-stage">
                    <div class="ql-coin ql-coin-idle">
                        <div class="ql-coin-bit">|ψ⟩</div>
                        <div class="ql-coin-label">READY</div>
                    </div>
                    <p style="color:#94A3B8; margin-top:0.85rem; font-size:0.9rem;">
                        Click <strong>FLIP QUANTUM COIN</strong> to execute a 1-qubit Hadamard circuit.
                    </p>
                </div>
                """,
                unsafe_allow_html=True,
            )
        else:
            coin_cls = "ql-coin-heads" if res["bit"] == "0" else "ql-coin-tails"
            flip_id = st.session_state["coin_flip_counter"]
            st.markdown(
                f"""
                <div class="ql-coin-stage" id="flip-{flip_id}">
                    <div class="ql-coin {coin_cls}">
                        <div class="ql-coin-bit">{res['bit']}</div>
                        <div class="ql-coin-label">{res['label']}</div>
                    </div>
                    <p style="color:#CBD5E1; margin-top:0.85rem; font-size:0.92rem;">
                        Measurement collapsed <code>|ψ⟩</code> to <strong>|{res['bit']}⟩ ({res['label']})</strong>
                    </p>
                </div>
                """,
                unsafe_allow_html=True,
            )
        st.markdown("</div>", unsafe_allow_html=True)

        if res is not None:
            m1, m2, m3 = st.columns(3)
            with m1:
                render_metric_card("Outcome", res["label"], f"Measured bit: {res['bit']}")
            with m2:
                render_metric_card("Theoretical P", "50% / 50%", "P(0)=0.5, P(1)=0.5")
            with m3:
                render_metric_card(
                    "Execution",
                    f"{res['execution_time_ms']} ms",
                    f"Backend: {res['backend_name']}",
                )
            st.caption(f"Raw Qiskit Counts: `{res['counts']}` | Shots: `{res['shots']}` | Qubits: `{res['num_qubits']}`")

    with right_col:
        st.markdown('<div class="ql-section-title">Quantum Circuit Diagram</div>', unsafe_allow_html=True)
        qc = res["circuit"] if res is not None else build_coin_flip_circuit()
        try:
            fig = circuit_to_figure(qc)
            st.pyplot(fig, use_container_width=True)
            plt.close(fig)
        except Exception:
            st.code(circuit_to_text(qc), language="text")

        st.markdown('<div class="ql-section-title">Mathematical Explanation</div>', unsafe_allow_html=True)
        st.markdown(
            """
            <div class="ql-card">
                <p style="color:#CBD5E1; margin-bottom:0.5rem;">
                    1. The qubit starts in the computational basis state <code>|0⟩</code>.<br>
                    2. Applying the <strong>Hadamard gate (H)</strong> creates an equal superposition:
                </p>
            </div>
            """,
            unsafe_allow_html=True,
        )
        st.latex(r"|\psi\rangle = H|0\rangle = \frac{|0\rangle + |1\rangle}{\sqrt{2}}")
        st.markdown(
            """
            <div class="ql-card">
                <p style="color:#CBD5E1; margin:0;">
                    Measurement probabilities are given by the Born rule:
                    <code>P(0) = |1/√2|² = 0.50</code> (HEADS) and
                    <code>P(1) = |1/√2|² = 0.50</code> (TAILS).
                    Upon measurement, the superposition collapses irreversibly into either
                    <code>|0⟩</code> or <code>|1⟩</code>.
                </p>
            </div>
            """,
            unsafe_allow_html=True,
        )

    render_simulator_notice()

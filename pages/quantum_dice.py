"""Quantum Dice page — 3-qubit Hadamard circuit with rejection sampling."""

from __future__ import annotations

import matplotlib.pyplot as plt
import pandas as pd
import streamlit as st

from analysis.visualization import create_dice_frequency_chart
from database.history import DatabaseError, ExperimentHistoryDB
from pages.ui_components import (
    render_metric_card,
    render_page_header,
    render_simulator_notice,
)
from quantum.circuit_builder import (
    QuantumSimulationError,
    build_dice_circuit,
    circuit_to_figure,
    circuit_to_text,
)
from quantum.quantum_dice import roll_quantum_dice

DICE_FACES = {
    1: "⚀",
    2: "⚁",
    3: "⚂",
    4: "⚃",
    5: "⚄",
    6: "⚅",
}


def render(db: ExperimentHistoryDB) -> None:
    """Render the Quantum Dice module."""
    render_page_header(
        "Quantum Dice",
        "Fair 6-sided quantum dice powered by 3 qubits in superposition and unbiased rejection sampling.",
    )

    if "dice_rolls" not in st.session_state:
        st.session_state["dice_rolls"] = []
    if "last_dice_result" not in st.session_state:
        st.session_state["last_dice_result"] = None

    left_col, right_col = st.columns([1.05, 1.15])

    with left_col:
        if st.button("🎲 ROLL QUANTUM DICE", type="primary", use_container_width=True):
            try:
                result = roll_quantum_dice()
                st.session_state["last_dice_result"] = result
                st.session_state["dice_rolls"].insert(
                    0,
                    {
                        "Roll #": len(st.session_state["dice_rolls"]) + 1,
                        "Dice Value": result["dice_value"],
                        "Bitstring": result["bitstring"],
                        "Attempts": result["attempts"],
                    },
                )
                try:
                    db.record_experiment(
                        experiment_type="Quantum Dice",
                        num_qubits=3,
                        shots=result["attempts"],
                        counts=result["counts"],
                        result_summary=(
                            f"Dice: {result['dice_value']} "
                            f"(bitstring {result['bitstring']}, attempts: {result['attempts']})"
                        ),
                        backend_name=result["backend_name"],
                        zeros_count=0,
                        ones_count=0,
                        details={
                            "dice_value": result["dice_value"],
                            "attempts": result["attempts"],
                            "attempt_history": result["attempt_history"],
                        },
                    )
                except DatabaseError as db_exc:
                    st.warning(f"Dice rolled, but could not save to history: {db_exc}")
            except QuantumSimulationError as exc:
                st.error(f"Quantum dice error: {exc}")

        res = st.session_state["last_dice_result"]
        if res is None:
            st.markdown(
                """
                <div class="ql-card" style="text-align:center; padding:2rem 1rem;">
                    <div style="font-size:4rem; line-height:1;">🎲</div>
                    <p style="color:#94A3B8; margin-top:0.75rem;">
                        Click <strong>ROLL QUANTUM DICE</strong> to sample a 3-qubit superposition.
                    </p>
                </div>
                """,
                unsafe_allow_html=True,
            )
        else:
            face_icon = DICE_FACES.get(res["dice_value"], "🎲")
            st.markdown(
                f"""
                <div class="ql-card" style="text-align:center; padding:1.4rem 1rem;">
                    <div style="font-size:4.4rem; line-height:1;">{face_icon}</div>
                    <div style="font-size:1.9rem; font-weight:800; color:#F8FAFC; margin-top:0.35rem;">
                        Dice Result: {res['dice_value']}
                    </div>
                    <div style="color:#38BDF8; font-size:0.92rem; margin-top:0.25rem;">
                        Measured Bitstring: <code>{res['bitstring']}</code> (decimal {res['dice_value']})
                    </div>
                </div>
                """,
                unsafe_allow_html=True,
            )

            m1, m2, m3 = st.columns(3)
            with m1:
                render_metric_card("Dice Value", res["dice_value"], "Accepted (1–6)")
            with m2:
                render_metric_card("Attempts", res["attempts"], f"{res['rejected_attempts']} rejected")
            with m3:
                render_metric_card("Latency", f"{res['execution_time_ms']} ms", res["backend_name"])

            if res["rejected_attempts"] > 0:
                rejected_list = [
                    f"{a['bitstring']} ({a['decimal']})"
                    for a in res["attempt_history"]
                    if not a["accepted"]
                ]
                st.caption(f"Rejected out-of-range states (0 or 7): {', '.join(rejected_list)}")

        # Explanation of 3 qubits & rejection sampling
        st.markdown(
            """
            <div class="ql-card">
                <div class="ql-section-title">Why 3 Qubits &amp; Rejection Sampling?</div>
                <p style="color:#CBD5E1; font-size:0.9rem; margin:0;">
                    Three qubits in equal superposition represent <code>2³ = 8</code> equiprobable
                    binary states: <code>000 (0)</code> through <code>111 (7)</code>.
                    Using simple modulo (<code>value % 6 + 1</code>) would map two states to 1 and 2,
                    creating bias. Instead, <strong>rejection sampling</strong> accepts only
                    <code>1–6</code> and re-runs the circuit whenever <code>000 (0)</code> or
                    <code>111 (7)</code> is observed, preserving exact <code>1/6</code> uniformity.
                </p>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with right_col:
        st.markdown('<div class="ql-section-title">3-Qubit Dice Circuit</div>', unsafe_allow_html=True)
        qc = res["circuit"] if res is not None else build_dice_circuit()
        try:
            fig_qc = circuit_to_figure(qc)
            st.pyplot(fig_qc, use_container_width=True)
            plt.close(fig_qc)
        except Exception:
            st.code(circuit_to_text(qc), language="text")

        rolls = st.session_state["dice_rolls"]
        if rolls:
            roll_counts = {i: 0 for i in range(1, 7)}
            for r in rolls:
                val = r["Dice Value"]
                roll_counts[val] = roll_counts.get(val, 0) + 1
            fig_freq = create_dice_frequency_chart(roll_counts)
            st.plotly_chart(fig_freq, use_container_width=True)

            st.markdown('<div class="ql-section-title">Previous Dice Rolls (Session)</div>', unsafe_allow_html=True)
            st.dataframe(pd.DataFrame(rolls[:10]), use_container_width=True, hide_index=True)

    render_simulator_notice()

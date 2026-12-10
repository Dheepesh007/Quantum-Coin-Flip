"""Overview Dashboard page for QUANTUM LAB."""

from __future__ import annotations

import pandas as pd
import streamlit as st

from analysis.visualization import create_zero_one_bar_chart, create_zero_one_pie_chart
from database.history import DatabaseError, ExperimentHistoryDB
from pages.ui_components import (
    render_metric_card,
    render_page_header,
    render_simulator_notice,
)
from quantum.circuit_builder import get_backend_info


def render(db: ExperimentHistoryDB) -> None:
    """Render the Overview Dashboard."""
    render_page_header(
        "QUANTUM LAB",
        "Explore Randomness Through Quantum Computing — Qiskit AerSimulator Research Dashboard",
    )

    backend = get_backend_info()
    try:
        stats = db.get_aggregate_stats()
        recent = db.list_experiments(limit=6)
    except DatabaseError as exc:
        st.error(f"Unable to load experiment statistics: {exc}")
        return

    # Top status & project description row
    col_desc, col_status = st.columns([1.7, 1.0])
    with col_desc:
        st.markdown(
            """
            <div class="ql-card">
                <div class="ql-section-title">Quantum Random Bit Generator</div>
                <p style="color:#CBD5E1; margin-bottom:0.5rem;">
                    This application demonstrates how quantum circuits generate binary outcomes
                    using <strong>superposition</strong> and <strong>projective measurement</strong>.
                    Each qubit is initialized in <code>|0⟩</code>, transformed by a Hadamard gate
                    (<code>H</code>) into an equal superposition <code>(|0⟩ + |1⟩) / √2</code>,
                    and measured to yield <code>0</code> or <code>1</code> with 50% theoretical probability.
                </p>
                <span class="ql-badge">Powered by Qiskit</span>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with col_status:
        status_color = "#22C55E" if backend["status"] == "Online" else "#EF4444"
        st.markdown(
            f"""
            <div class="ql-card">
                <div class="ql-section-title">Simulator & Backend Status</div>
                <div style="font-size:0.9rem; color:#CBD5E1; line-height:1.7;">
                    <div><strong>Status:</strong> <span style="color:{status_color};">● {backend['status']}</span></div>
                    <div><strong>Backend:</strong> <code>{backend['backend_name']}</code></div>
                    <div><strong>Qiskit:</strong> <code>v{backend['qiskit_version']}</code> &nbsp;|&nbsp; <strong>Aer:</strong> <code>v{backend['aer_version']}</code></div>
                    <div><strong>Execution Mode:</strong> Local Quantum Circuit Simulator</div>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    # 5 Statistics Cards (actual DB data only)
    c1, c2, c3, c4, c5 = st.columns(5)
    with c1:
        render_metric_card("Total Experiments", stats["total_experiments"], "Recorded runs")
    with c2:
        render_metric_card("Total Qubits Used", stats["total_qubits_used"], "Cumulative qubits")
    with c3:
        render_metric_card("Total Measurements", stats["total_measurements"], "Observed bit outcomes")
    with c4:
        render_metric_card("Overall Zero %", f"{stats['zero_percentage']}%", f"{stats['total_zeros']} zeros")
    with c5:
        render_metric_card("Overall One %", f"{stats['one_percentage']}%", f"{stats['total_ones']} ones")

    # Quick Navigation
    st.markdown('<div class="ql-section-title">Quick Navigation</div>', unsafe_allow_html=True)
    nav_cols = st.columns(4)
    quick_targets = [
        ("🪙 Quantum Coin Flip", "Quantum Coin Flip"),
        ("🔢 Batch Random Generator", "Batch Random Generator"),
        ("🎲 Quantum Dice", "Quantum Dice"),
        ("📊 Statistical Analysis", "Statistical Analysis"),
    ]
    for col, (label, target) in zip(nav_cols, quick_targets):
        with col:
            if st.button(label, use_container_width=True, key=f"nav_{target}"):
                st.session_state["current_page"] = target
                st.rerun()

    st.markdown("")

    # Distribution + Recent History
    total_bits = stats["total_zeros"] + stats["total_ones"]
    if stats["total_experiments"] == 0:
        st.info(
            "No quantum experiments have been recorded yet. Run a **Quantum Coin Flip**, "
            "**Batch Random Generator**, or **Quantum Dice** experiment to populate live "
            "statistics and visualizations."
        )
    else:
        chart_col, hist_col = st.columns([1.05, 1.25])
        with chart_col:
            if total_bits > 0:
                fig_pie = create_zero_one_pie_chart(
                    stats["total_zeros"],
                    stats["total_ones"],
                    title="Cumulative 0 vs 1 Distribution",
                )
                st.plotly_chart(fig_pie, use_container_width=True)
            else:
                fig_bar = create_zero_one_bar_chart(0, 0, title="Cumulative 0 vs 1 Distribution")
                st.plotly_chart(fig_bar, use_container_width=True)

        with hist_col:
            st.markdown('<div class="ql-section-title">Recent Experiments</div>', unsafe_allow_html=True)
            df_recent = pd.DataFrame(
                [
                    {
                        "ID": exp["id"],
                        "Type": exp["experiment_type"],
                        "Qubits": exp["num_qubits"],
                        "Shots": exp["shots"],
                        "Result": exp["result_summary"],
                        "Time": exp["created_at"],
                    }
                    for exp in recent
                ]
            )
            st.dataframe(df_recent, use_container_width=True, hide_index=True)

    render_simulator_notice()

"""Experiment History page — view, inspect, delete, and export SQLite experiment logs."""

from __future__ import annotations

from pathlib import Path

import pandas as pd
import streamlit as st

from database.history import DatabaseError, ExperimentHistoryDB
from pages.ui_components import render_page_header, render_simulator_notice

REPORTS_CSV_PATH = Path(__file__).resolve().parent.parent / "reports" / "experiment_results.csv"


def render(db: ExperimentHistoryDB) -> None:
    """Render the Experiment History page."""
    render_page_header(
        "Experiment History",
        "Inspect, manage, and export recorded Qiskit AerSimulator experiments.",
    )

    try:
        experiments = db.list_experiments()
    except DatabaseError as exc:
        st.error(f"Database error: {exc}")
        return

    if not experiments:
        st.info(
            "No experiments have been recorded yet. Run a Coin Flip, Batch Generator, "
            "or Quantum Dice experiment to see real records here."
        )
        render_simulator_notice()
        return

    # Export controls
    try:
        csv_text = db.export_to_csv(output_path=REPORTS_CSV_PATH)
    except DatabaseError as exc:
        st.error(f"Failed to prepare CSV export: {exc}")
        csv_text = ""

    exp_col1, exp_col2 = st.columns([1.2, 2.0])
    with exp_col1:
        st.download_button(
            label="📥 Export History to CSV",
            data=csv_text.encode("utf-8"),
            file_name="experiment_results.csv",
            mime="text/csv",
            use_container_width=True,
        )
    with exp_col2:
        st.caption(f"Synced automatically to `{REPORTS_CSV_PATH.relative_to(REPORTS_CSV_PATH.parent.parent)}`")

    # History Table
    df = pd.DataFrame(
        [
            {
                "ID": exp["id"],
                "Experiment Type": exp["experiment_type"],
                "Date & Time": exp["created_at"],
                "Qubits": exp["num_qubits"],
                "Shots": exp["shots"],
                "Result": exp["result_summary"],
                "Backend": exp["backend_name"],
            }
            for exp in experiments
        ]
    )
    st.dataframe(df, use_container_width=True, hide_index=True)

    st.markdown('<div class="ql-section-title">Inspect or Delete an Experiment</div>', unsafe_allow_html=True)
    id_options = [exp["id"] for exp in experiments]
    selected_id = st.selectbox("Select Experiment ID", options=id_options)

    selected_exp = next((e for e in experiments if e["id"] == selected_id), None)
    if selected_exp is not None:
        detail_col, action_col = st.columns([2.2, 1.0])
        with detail_col:
            st.json(selected_exp)
        with action_col:
            st.markdown(
                f"""
                <div class="ql-card">
                    <strong>Record #{selected_exp['id']}</strong><br>
                    <span style="color:#94A3B8; font-size:0.86rem;">
                        Type: {selected_exp['experiment_type']}<br>
                        Time: {selected_exp['created_at']}<br>
                        Backend: <code>{selected_exp['backend_name']}</code>
                    </span>
                </div>
                """,
                unsafe_allow_html=True,
            )
            if st.button("🗑️ Delete Selected Record", use_container_width=True):
                try:
                    deleted = db.delete_experiment(selected_id)
                    if deleted:
                        st.success(f"Deleted Experiment #{selected_id}.")
                        st.rerun()
                    else:
                        st.warning("Record not found.")
                except DatabaseError as exc:
                    st.error(f"Delete failed: {exc}")

    render_simulator_notice()

"""Batch Random Bit Generator page using multi-qubit Hadamard circuits."""

from __future__ import annotations

import matplotlib.pyplot as plt
import pandas as pd
import streamlit as st

from analysis.visualization import create_zero_one_bar_chart
from database.history import DatabaseError, ExperimentHistoryDB
from pages.ui_components import (
    render_metric_card,
    render_page_header,
    render_simulator_notice,
)
from quantum.circuit_builder import QuantumSimulationError, circuit_to_figure, circuit_to_text
from quantum.random_generator import MAX_BATCH_BITS, generate_quantum_random_bits

PRESET_OPTIONS = [10, 50, 100, 500, 1000]


def render(db: ExperimentHistoryDB) -> None:
    """Render the Batch Quantum Random Bit Generator."""
    render_page_header(
        "Batch Random Generator",
        "Generate quantum random bitstrings using multi-qubit Hadamard circuits and chronological shot memory.",
    )

    if "batch_result" not in st.session_state:
        st.session_state["batch_result"] = None

    with st.container():
        c_mode, c_val, c_qubits = st.columns([1.1, 1.1, 1.0])
        with c_mode:
            preset_choice = st.selectbox(
                "Preset Bit Length",
                options=[str(x) for x in PRESET_OPTIONS] + ["Custom"],
                index=2,
            )
        with c_val:
            if preset_choice == "Custom":
                num_bits = int(
                    st.number_input(
                        f"Custom Bit Count (1 – {MAX_BATCH_BITS})",
                        min_value=1,
                        max_value=MAX_BATCH_BITS,
                        value=250,
                        step=10,
                    )
                )
            else:
                num_bits = int(preset_choice)
                st.text_input("Selected Bit Count", value=f"{num_bits} bits", disabled=True)
        with c_qubits:
            max_q = min(num_bits, 12)
            default_q = min(num_bits, 8)
            num_qubits = int(
                st.slider(
                    "Qubits per Circuit",
                    min_value=1,
                    max_value=max(1, max_q),
                    value=max(1, default_q),
                    help="Number of parallel Hadamard qubits measured per shot.",
                )
            )

        if st.button("⚡ Generate Quantum Random Bits", type="primary", use_container_width=True):
            try:
                result = generate_quantum_random_bits(num_bits=num_bits, num_qubits=num_qubits)
                st.session_state["batch_result"] = result
                try:
                    db.record_experiment(
                        experiment_type="Batch Generator",
                        num_qubits=result["num_qubits"],
                        shots=result["shots"],
                        counts=result["bit_counts"],
                        result_summary=(
                            f"{result['total_bits']} bits "
                            f"({result['zeros']} zeros, {result['ones']} ones)"
                        ),
                        backend_name=result["backend_name"],
                        zeros_count=result["zeros"],
                        ones_count=result["ones"],
                        details={"bitstream_preview": result["bitstream"][:128]},
                    )
                except DatabaseError as db_exc:
                    st.warning(f"Bits generated, but could not save to history: {db_exc}")
            except (ValueError, QuantumSimulationError) as exc:
                st.error(f"Batch generation error: {exc}")

    res = st.session_state["batch_result"]
    if res is None:
        st.info("Select a bit length and click **Generate Quantum Random Bits** to run the multi-qubit circuit.")
        render_simulator_notice()
        return

    # Metrics
    m1, m2, m3, m4, m5 = st.columns(5)
    with m1:
        render_metric_card("Total Measurements", res["total_bits"], f"{res['shots']} shots × {res['num_qubits']}q")
    with m2:
        render_metric_card("Total Zeros (0)", res["zeros"], f"{res['zero_percentage']}%")
    with m3:
        render_metric_card("Total Ones (1)", res["ones"], f"{res['one_percentage']}%")
    with m4:
        render_metric_card("Zero Percentage", f"{res['zero_percentage']}%", "Ideal: 50.0%")
    with m5:
        render_metric_card("One Percentage", f"{res['one_percentage']}%", f"Time: {res['execution_time_ms']} ms")

    # Bitstream display + copy + CSV export
    st.markdown('<div class="ql-section-title">Generated Quantum Binary Sequence</div>', unsafe_allow_html=True)
    st.caption("Use the copy icon in the top-right corner of the code block below to copy the full bitstring.")
    st.code(res["bitstream"], language="text")

    export_df = pd.DataFrame(
        {
            "bit_index": list(range(1, res["total_bits"] + 1)),
            "bit_value": res["bits"],
        }
    )
    csv_bytes = export_df.to_csv(index=False).encode("utf-8")
    dl_col1, dl_col2 = st.columns([1, 2])
    with dl_col1:
        st.download_button(
            label="📥 Export Bitstream to CSV",
            data=csv_bytes,
            file_name=f"quantum_random_bits_{res['total_bits']}.csv",
            mime="text/csv",
            use_container_width=True,
        )

    # Visualization + Circuit
    v_col, c_col = st.columns([1.1, 1.0])
    with v_col:
        fig_bar = create_zero_one_bar_chart(
            res["zeros"], res["ones"], title="Batch Bit Frequency (0 vs 1)"
        )
        st.plotly_chart(fig_bar, use_container_width=True)

    with c_col:
        st.markdown('<div class="ql-section-title">Multi-Qubit Circuit</div>', unsafe_allow_html=True)
        try:
            fig_qc = circuit_to_figure(res["circuit"])
            st.pyplot(fig_qc, use_container_width=True)
            plt.close(fig_qc)
        except Exception:
            st.code(circuit_to_text(res["circuit"]), language="text")

    render_simulator_notice()

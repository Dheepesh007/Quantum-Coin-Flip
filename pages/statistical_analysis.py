"""Statistical Analysis Dashboard for quantum measurement outcomes."""

from __future__ import annotations

import streamlit as st

from analysis.statistics import analyze_bit_counts
from analysis.visualization import (
    create_entropy_gauge,
    create_probability_distribution_chart,
    create_zero_one_bar_chart,
    create_zero_one_pie_chart,
)
from database.history import DatabaseError, ExperimentHistoryDB
from pages.ui_components import (
    render_metric_card,
    render_page_header,
    render_simulator_notice,
)


def render(db: ExperimentHistoryDB) -> None:
    """Render the Statistical Analysis Dashboard."""
    render_page_header(
        "Statistical Analysis",
        "Analyze actual quantum measurement frequencies, probabilities, and Shannon entropy.",
    )

    try:
        experiments = db.list_experiments()
    except DatabaseError as exc:
        st.error(f"Database error: {exc}")
        return

    binary_experiments = [
        exp for exp in experiments if (exp["zeros_count"] + exp["ones_count"]) > 0
    ]

    if not binary_experiments:
        st.info(
            "No binary measurement data is available yet. Run a **Quantum Coin Flip** "
            "or **Batch Random Generator** experiment first to analyze real measurement outcomes."
        )
        render_simulator_notice()
        return

    options = ["All Recorded Binary Experiments (Cumulative)"] + [
        f"Experiment #{exp['id']} — {exp['experiment_type']} ({exp['result_summary']})"
        for exp in binary_experiments
    ]
    selected = st.selectbox("Select Dataset to Analyze", options=options)

    if selected == options[0]:
        zeros = sum(exp["zeros_count"] for exp in binary_experiments)
        ones = sum(exp["ones_count"] for exp in binary_experiments)
    else:
        idx = options.index(selected) - 1
        chosen = binary_experiments[idx]
        zeros = chosen["zeros_count"]
        ones = chosen["ones_count"]

    stats = analyze_bit_counts(zeros, ones)

    # Top metrics
    m1, m2, m3, m4 = st.columns(4)
    with m1:
        render_metric_card("Total Observations", stats["total_observations"], "Measured bits")
    with m2:
        render_metric_card("Zero Frequency", stats["zero_frequency"], f"{stats['zero_percentage']}%")
    with m3:
        render_metric_card("One Frequency", stats["one_frequency"], f"{stats['one_percentage']}%")
    with m4:
        render_metric_card(
            "|0 - 1| Difference",
            stats["frequency_difference"],
            f"Deviation from 50%: {stats['deviation_from_ideal_pct']}%",
        )

    # Shannon Entropy Formula + Gauge
    e_col1, e_col2 = st.columns([1.0, 1.2])
    with e_col1:
        st.plotly_chart(create_entropy_gauge(stats["shannon_entropy"]), use_container_width=True)
    with e_col2:
        st.markdown('<div class="ql-section-title">Shannon Entropy &amp; Statistical Fluctuations</div>', unsafe_allow_html=True)
        st.latex(r"H(X) = -\sum_{x \in \{0, 1\}} P(x)\,\log_2 P(x)")
        st.markdown(
            f"""
            <div class="ql-card">
                <p style="color:#CBD5E1; font-size:0.9rem; margin:0;">
                    <strong>Observed Entropy:</strong> <code>{stats['shannon_entropy']} bits</code>
                    (theoretical maximum for a balanced binary source is <code>1.0000 bit</code>).<br><br>
                    <strong>Note on Finite Samples:</strong> A finite number of measurements
                    rarely produces an exact 50/50 split due to natural binomial sampling
                    fluctuations (standard error scales as <code>1 / √N</code>). Furthermore,
                    a balanced histogram or entropy near 1.0 bit does <em>not</em> by itself
                    prove true physical randomness or statistical independence between bits.
                </p>
            </div>
            """,
            unsafe_allow_html=True,
        )

    # Charts
    c1, c2 = st.columns(2)
    with c1:
        st.plotly_chart(create_zero_one_pie_chart(zeros, ones), use_container_width=True)
    with c2:
        st.plotly_chart(create_zero_one_bar_chart(zeros, ones), use_container_width=True)

    st.plotly_chart(create_probability_distribution_chart(zeros, ones), use_container_width=True)
    render_simulator_notice()

"""QUANTUM LAB — Quantum Coin Flip & Random Bit Generator (Powered by Qiskit)."""

from __future__ import annotations

import streamlit as st

st.set_page_config(
    page_title="QUANTUM LAB | Quantum Random Bit Generator",
    page_icon="⚛️",
    layout="wide",
    initial_sidebar_state="expanded",
)

try:
    from database.history import DatabaseError, ExperimentHistoryDB
    from pages import (
        about,
        batch_generator,
        circuit_explorer,
        coin_flip,
        experiment_history,
        overview,
        quantum_dice,
        statistical_analysis,
    )
    from pages.ui_components import inject_custom_css
    from quantum.circuit_builder import get_backend_info
except ImportError as exc:
    st.error(
        f"Missing required dependency: `{exc}`. "
        "Please install all dependencies via `pip install -r requirements.txt`."
    )
    st.stop()

PAGES = {
    "Overview": ("🏠", overview.render),
    "Quantum Coin Flip": ("🪙", coin_flip.render),
    "Batch Random Generator": ("🔢", batch_generator.render),
    "Quantum Dice": ("🎲", quantum_dice.render),
    "Quantum Circuit Explorer": ("🔬", circuit_explorer.render),
    "Statistical Analysis": ("📊", statistical_analysis.render),
    "Experiment History": ("🗂️", experiment_history.render),
    "About Quantum Computing": ("📘", about.render),
}


def main() -> None:
    """Initialize theme, database, sidebar navigation, and render active page."""
    inject_custom_css()

    if "current_page" not in st.session_state:
        st.session_state["current_page"] = "Overview"

    try:
        db = ExperimentHistoryDB()
    except DatabaseError as exc:
        st.error(f"Critical Database Error: {exc}")
        st.stop()

    backend = get_backend_info()

    with st.sidebar:
        st.markdown(
            """
            <div style="padding: 0.25rem 0 0.85rem 0;">
                <div class="ql-brand-title">QUANTUM LAB</div>
                <div class="ql-brand-sub">Explore Randomness Through Quantum Computing</div>
                <span class="ql-badge">Powered by Qiskit</span>
            </div>
            """,
            unsafe_allow_html=True,
        )
        st.divider()

        page_names = list(PAGES.keys())
        current_idx = page_names.index(st.session_state["current_page"])
        selected_page = st.radio(
            "Navigation",
            options=page_names,
            index=current_idx,
            format_func=lambda name: f"{PAGES[name][0]}  {name}",
            label_visibility="collapsed",
        )
        if selected_page != st.session_state["current_page"]:
            st.session_state["current_page"] = selected_page
            st.rerun()

        st.divider()
        st.markdown(
            f"""
            <div style="font-size:0.78rem; color:#94A3B8; line-height:1.6;">
                <strong>Backend:</strong> <code>{backend['backend_name']}</code><br>
                <strong>Status:</strong> {backend['status']}<br>
                <strong>Qiskit:</strong> v{backend['qiskit_version']}<br>
                <strong>1M1B Virtual Internship</strong><br>
                Project 2: Quantum Coin Flip
            </div>
            """,
            unsafe_allow_html=True,
        )

    _, render_fn = PAGES[st.session_state["current_page"]]
    render_fn(db)


if __name__ == "__main__":
    main()

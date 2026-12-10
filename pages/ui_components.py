"""Shared UI styling, glassmorphism cards, and reusable components for QUANTUM LAB."""

from __future__ import annotations

import streamlit as st


CUSTOM_CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=JetBrains+Mono:wght@400;600&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
}

.stApp {
    background:
        radial-gradient(circle at 12% 10%, rgba(124, 58, 237, 0.16), transparent 36%),
        radial-gradient(circle at 88% 15%, rgba(56, 189, 248, 0.14), transparent 34%),
        linear-gradient(180deg, #050812 0%, #090F21 100%);
    color: #F1F5F9;
}

[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #070B19 0%, #0B1226 100%);
    border-right: 1px solid rgba(148, 163, 184, 0.14);
}

.ql-brand-title {
    font-size: 1.55rem;
    font-weight: 800;
    letter-spacing: 0.08em;
    background: linear-gradient(90deg, #38BDF8 0%, #A855F7 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    margin-bottom: 0.15rem;
}

.ql-brand-sub {
    font-size: 0.82rem;
    color: #94A3B8;
    margin-bottom: 0.65rem;
}

.ql-badge {
    display: inline-block;
    padding: 0.22rem 0.65rem;
    font-size: 0.72rem;
    font-weight: 600;
    letter-spacing: 0.04em;
    color: #E0F2FE;
    background: rgba(56, 189, 248, 0.14);
    border: 1px solid rgba(56, 189, 248, 0.35);
    border-radius: 999px;
}

.ql-card {
    background: rgba(15, 23, 42, 0.62);
    backdrop-filter: blur(12px);
    -webkit-backdrop-filter: blur(12px);
    border: 1px solid rgba(148, 163, 184, 0.16);
    border-radius: 14px;
    padding: 1.15rem 1.25rem;
    margin-bottom: 1rem;
    transition: border-color 0.2s ease, transform 0.2s ease;
}

.ql-card:hover {
    border-color: rgba(139, 92, 246, 0.42);
}

.ql-metric-label {
    font-size: 0.76rem;
    text-transform: uppercase;
    letter-spacing: 0.07em;
    color: #94A3B8;
    margin-bottom: 0.3rem;
}

.ql-metric-value {
    font-size: 1.7rem;
    font-weight: 700;
    color: #F8FAFC;
    line-height: 1.2;
}

.ql-metric-sub {
    font-size: 0.78rem;
    color: #38BDF8;
    margin-top: 0.25rem;
}

.ql-section-title {
    font-size: 1.15rem;
    font-weight: 700;
    color: #F8FAFC;
    margin: 0.25rem 0 0.75rem 0;
}

.ql-page-header {
    padding-bottom: 0.85rem;
    margin-bottom: 1.25rem;
    border-bottom: 1px solid rgba(148, 163, 184, 0.15);
}

.ql-page-header h1 {
    font-size: 2rem;
    font-weight: 800;
    margin: 0;
    background: linear-gradient(90deg, #F8FAFC 0%, #CBD5E1 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}

.ql-page-header p {
    color: #94A3B8;
    margin: 0.35rem 0 0 0;
    font-size: 0.95rem;
}

.ql-mono {
    font-family: 'JetBrains Mono', monospace;
    background: rgba(2, 6, 23, 0.75);
    border: 1px solid rgba(148, 163, 184, 0.16);
    border-radius: 10px;
    padding: 0.85rem 1rem;
    color: #E2E8F0;
    word-break: break-all;
    font-size: 0.88rem;
}

.ql-notice {
    background: rgba(56, 189, 248, 0.08);
    border-left: 3px solid #38BDF8;
    border-radius: 8px;
    padding: 0.75rem 1rem;
    font-size: 0.85rem;
    color: #CBD5E1;
    margin: 0.75rem 0;
}

@keyframes quantumFlip {
    0% { transform: rotateY(0deg) scale(0.92); opacity: 0.7; }
    50% { transform: rotateY(180deg) scale(1.06); opacity: 1; }
    100% { transform: rotateY(360deg) scale(1); opacity: 1; }
}

.ql-coin-stage {
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    padding: 1.2rem 0;
}

.ql-coin {
    width: 156px;
    height: 156px;
    border-radius: 50%;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    font-weight: 800;
    letter-spacing: 0.06em;
    animation: quantumFlip 0.65s cubic-bezier(0.22, 1, 0.36, 1);
    box-shadow: 0 0 32px rgba(124, 58, 237, 0.35), inset 0 0 18px rgba(255, 255, 255, 0.14);
}

.ql-coin-heads {
    background: radial-gradient(circle at 30% 30%, #38BDF8, #1D4ED8 70%, #0F172A 100%);
    border: 3px solid #7DD3FC;
    color: #F8FAFC;
}

.ql-coin-tails {
    background: radial-gradient(circle at 30% 30%, #A855F7, #6D28D9 70%, #0F172A 100%);
    border: 3px solid #D8B4FE;
    color: #F8FAFC;
}

.ql-coin-idle {
    background: radial-gradient(circle at 30% 30%, #334155, #1E293B 75%, #0F172A 100%);
    border: 3px dashed rgba(148, 163, 184, 0.45);
    color: #CBD5E1;
    animation: none;
}

.ql-coin-bit {
    font-size: 2.4rem;
    line-height: 1;
}

.ql-coin-label {
    font-size: 0.9rem;
    margin-top: 0.3rem;
    opacity: 0.95;
}

.stButton > button {
    border-radius: 10px;
    font-weight: 600;
    transition: all 0.2s ease;
}
</style>
"""


def inject_custom_css() -> None:
    """Inject the QUANTUM LAB dark theme and glassmorphism CSS."""
    st.markdown(CUSTOM_CSS, unsafe_allow_html=True)


def render_page_header(title: str, subtitle: str) -> None:
    """Render a consistent header block at the top of each page."""
    st.markdown(
        f"""
        <div class="ql-page-header">
            <h1>{title}</h1>
            <p>{subtitle}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_metric_card(label: str, value: str | int, subtext: str = "") -> None:
    """Render a glassmorphism metric card."""
    sub_html = f'<div class="ql-metric-sub">{subtext}</div>' if subtext else ""
    st.markdown(
        f"""
        <div class="ql-card">
            <div class="ql-metric-label">{label}</div>
            <div class="ql-metric-value">{value}</div>
            {sub_html}
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_simulator_notice() -> None:
    """Display scientific accuracy disclaimer distinguishing simulator from QPU hardware."""
    st.markdown(
        """
        <div class="ql-notice">
            <strong>Scientific Note:</strong> Results are generated by executing genuine Qiskit
            quantum circuits on the local <code>AerSimulator</code>, which samples measurement
            outcomes using classical pseudorandom methods internally. Unlike physical quantum
            hardware (QPU), a local simulator does not produce true physical quantum entropy.
        </div>
        """,
        unsafe_allow_html=True,
    )

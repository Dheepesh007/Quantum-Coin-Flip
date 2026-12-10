"""Plotly visualizations styled for the QUANTUM LAB dark research dashboard."""

from __future__ import annotations

import plotly.graph_objects as go

COLOR_ZERO = "#38BDF8"   # Electric blue
COLOR_ONE = "#8B5CF6"    # Quantum purple
COLOR_IDEAL = "#94A3B8"  # Slate gray
BG_TRANSPARENT = "rgba(0,0,0,0)"
GRID_COLOR = "rgba(148, 163, 184, 0.14)"
FONT_COLOR = "#E2E8F0"


def _apply_dark_layout(fig: go.Figure, title: str, height: int = 340) -> go.Figure:
    fig.update_layout(
        title=dict(text=title, font=dict(size=15, color=FONT_COLOR), x=0.02),
        paper_bgcolor=BG_TRANSPARENT,
        plot_bgcolor=BG_TRANSPARENT,
        font=dict(color=FONT_COLOR, family="Inter, Segoe UI, sans-serif"),
        height=height,
        margin=dict(l=30, r=20, t=48, b=32),
        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=1.02,
            xanchor="right",
            x=1,
            bgcolor=BG_TRANSPARENT,
        ),
    )
    return fig


def create_zero_one_pie_chart(zeros: int, ones: int, title: str = "0 vs 1 Distribution") -> go.Figure:
    """Create a donut chart comparing 0 and 1 measurement outcomes."""
    fig = go.Figure(
        data=[
            go.Pie(
                labels=["Outcome |0⟩ (0)", "Outcome |1⟩ (1)"],
                values=[zeros, ones],
                hole=0.52,
                marker=dict(colors=[COLOR_ZERO, COLOR_ONE], line=dict(color="#060914", width=2)),
                textinfo="label+percent",
                hovertemplate="%{label}<br>Count: %{value}<br>Share: %{percent}<extra></extra>",
            )
        ]
    )
    return _apply_dark_layout(fig, title)


def create_zero_one_bar_chart(zeros: int, ones: int, title: str = "Measurement Frequency Comparison") -> go.Figure:
    """Create a bar chart comparing observed 0 and 1 counts against the 50/50 expectation."""
    total = zeros + ones
    expected = total / 2.0

    fig = go.Figure()
    fig.add_trace(
        go.Bar(
            x=["State |0⟩", "State |1⟩"],
            y=[zeros, ones],
            marker_color=[COLOR_ZERO, COLOR_ONE],
            text=[zeros, ones],
            textposition="auto",
            name="Observed",
        )
    )
    if total > 0:
        fig.add_hline(
            y=expected,
            line_dash="dash",
            line_color=COLOR_IDEAL,
            annotation_text=f"Expected 50% ({expected:.1f})",
            annotation_position="top right",
        )
    fig.update_yaxes(gridcolor=GRID_COLOR, title="Count")
    fig.update_xaxes(showgrid=False)
    return _apply_dark_layout(fig, title)


def create_probability_distribution_chart(
    zeros: int, ones: int, title: str = "Observed vs Theoretical Probability"
) -> go.Figure:
    """Compare observed probabilities P(0), P(1) with theoretical 0.50."""
    total = zeros + ones
    p0 = (zeros / total) if total else 0.0
    p1 = (ones / total) if total else 0.0

    fig = go.Figure()
    fig.add_trace(
        go.Bar(
            name="Observed P(x)",
            x=["|0⟩", "|1⟩"],
            y=[p0, p1],
            marker_color=[COLOR_ZERO, COLOR_ONE],
            text=[f"{p0:.3f}", f"{p1:.3f}"],
            textposition="auto",
        )
    )
    fig.add_trace(
        go.Bar(
            name="Theoretical H|0⟩ (0.500)",
            x=["|0⟩", "|1⟩"],
            y=[0.5, 0.5],
            marker_color="rgba(148, 163, 184, 0.35)",
            text=["0.500", "0.500"],
            textposition="auto",
        )
    )
    fig.update_layout(barmode="group")
    fig.update_yaxes(range=[0, 1.05], gridcolor=GRID_COLOR, title="Probability")
    fig.update_xaxes(showgrid=False)
    return _apply_dark_layout(fig, title)


def create_entropy_gauge(entropy: float, title: str = "Shannon Entropy H(X)") -> go.Figure:
    """Create a gauge indicator for binary Shannon entropy (0 to 1 bit)."""
    fig = go.Figure(
        go.Indicator(
            mode="gauge+number+delta",
            value=entropy,
            number={"suffix": " bits", "valueformat": ".4f"},
            delta={"reference": 1.0, "valueformat": ".4f"},
            gauge={
                "axis": {"range": [0, 1], "tickcolor": FONT_COLOR},
                "bar": {"color": COLOR_ONE},
                "bgcolor": "rgba(15, 23, 42, 0.7)",
                "borderwidth": 1,
                "bordercolor": "rgba(148, 163, 184, 0.3)",
                "steps": [
                    {"range": [0, 0.5], "color": "rgba(239, 68, 68, 0.18)"},
                    {"range": [0.5, 0.9], "color": "rgba(56, 189, 248, 0.18)"},
                    {"range": [0.9, 1.0], "color": "rgba(139, 92, 246, 0.28)"},
                ],
                "threshold": {
                    "line": {"color": "#22C55E", "width": 3},
                    "thickness": 0.8,
                    "value": 1.0,
                },
            },
        )
    )
    return _apply_dark_layout(fig, title, height=300)


def create_dice_frequency_chart(
    roll_counts: dict[int, int], title: str = "Quantum Dice Roll Frequency (1–6)"
) -> go.Figure:
    """Create a bar chart of dice roll frequencies for faces 1 through 6."""
    faces = [1, 2, 3, 4, 5, 6]
    values = [roll_counts.get(f, 0) for f in faces]
    total = sum(values)
    expected = total / 6.0

    fig = go.Figure(
        data=[
            go.Bar(
                x=[f"Face {f}" for f in faces],
                y=values,
                marker_color=[
                    "#38BDF8",
                    "#6366F1",
                    "#8B5CF6",
                    "#A855F7",
                    "#0EA5E9",
                    "#7C3AED",
                ],
                text=values,
                textposition="auto",
            )
        ]
    )
    if total > 0:
        fig.add_hline(
            y=expected,
            line_dash="dash",
            line_color=COLOR_IDEAL,
            annotation_text=f"Uniform Expected ({expected:.1f})",
            annotation_position="top right",
        )
    fig.update_yaxes(gridcolor=GRID_COLOR, title="Frequency")
    fig.update_xaxes(showgrid=False)
    return _apply_dark_layout(fig, title)

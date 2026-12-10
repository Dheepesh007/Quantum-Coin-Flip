# QUANTUM LAB — Quantum Coin Flip & Random Bit Generator

> **Explore Randomness Through Quantum Computing** · *Powered by Qiskit*

An interactive quantum computing research dashboard developed for the **1M1B Quantum Computing Virtual Internship (Project 2: Quantum Coin Flip / Random Bit Generator)**.

---

## Table of Contents
1. [Project Description](#project-description)
2. [Problem Statement](#problem-statement)
3. [Objectives](#objectives)
4. [Quantum Computing Concepts & Math](#quantum-computing-concepts--math)
5. [System Architecture](#system-architecture)
6. [Technology Stack](#technology-stack)
7. [Installation Instructions](#installation-instructions)
8. [Execution Instructions](#execution-instructions)
9. [Application Features](#application-features)
10. [Testing Instructions](#testing-instructions)
11. [Scientific Disclaimer & Limitations](#scientific-disclaimer--limitations)
12. [Future Scope](#future-scope)
13. [References](#references)

---

## Project Description
**QUANTUM LAB** is a genuine **Qiskit**-based quantum circuit application that demonstrates how a quantum computer generates random binary outcomes using **quantum superposition** and **projective measurement**. Rather than simulating randomness with Python's `random` module, every coin flip, random bitstring, and quantum dice roll constructs and executes a `QuantumCircuit` on Qiskit's `AerSimulator`.

---

## Problem Statement
Classical software relies on deterministic pseudorandom number generators (PRNGs). This project demonstrates the quantum mechanical approach to generating random bits by placing qubits into equal superposition with Hadamard gates and collapsing them via measurement, while providing statistical analysis and educational visualizations.

---

## Objectives
- Construct and execute real 1-qubit and multi-qubit Qiskit circuits on `AerSimulator`.
- Provide an interactive **Quantum Coin Flip** (`0` = HEADS, `1` = TAILS).
- Generate batch quantum random bitstreams (10 to 10,000 bits) using chronological **shot memory** (`result.get_memory()`).
- Implement an unbiased **Quantum Dice** (1–6) using 3 qubits and **rejection sampling** (rejecting `0` and `7`).
- Compute binary frequencies, probabilities, and **Shannon entropy** $H(X)$.
- Persist real experiment history in SQLite with CSV export.

---

## Quantum Computing Concepts & Math

1. **Initialization:** Each qubit begins in the ground state $|0\rangle$.
2. **Hadamard Gate ($H$):** Places the qubit into an equal superposition:
   $$H|0\rangle = \frac{|0\rangle + |1\rangle}{\sqrt{2}}$$
3. **Measurement & Born Rule:** Measuring in the computational basis $\{|0\rangle, |1\rangle\}$ collapses the state to `0` or `1` with probabilities:
   $$P(0) = \left|\frac{1}{\sqrt{2}}\right|^2 = 0.50 \quad (50\%), \qquad P(1) = \left|\frac{1}{\sqrt{2}}\right|^2 = 0.50 \quad (50\%)$$
4. **Shannon Entropy:** Measures information uncertainty in bits:
   $$H(X) = -\sum_{x \in \{0, 1\}} P(x)\,\log_2 P(x)$$
   For a perfectly balanced binary distribution ($P(0) = P(1) = 0.5$), $H(X) = 1.0\text{ bit}$.

---

## System Architecture

```text
Quantum Coin Flip Project/
├── app.py                        # Streamlit entry point & sidebar navigation
├── requirements.txt              # Tested Python dependencies
├── README.md                     # Project documentation
├── .gitignore                    # Git ignore rules
├── .streamlit/config.toml        # Dark theme & navigation config
│
├── quantum/                      # Core Qiskit circuit & execution modules
│   ├── __init__.py
│   ├── circuit_builder.py        # AerSimulator, circuits, mpl/text diagrams
│   ├── coin_flip.py              # 1-qubit Quantum Coin Flip
│   ├── random_generator.py       # Multi-qubit Batch RNG using shot memory
│   └── quantum_dice.py           # 3-qubit Quantum Dice with rejection sampling
│
├── analysis/                     # Statistics & Plotly visualizations
│   ├── __init__.py
│   ├── statistics.py             # Frequency stats & Shannon entropy
│   └── visualization.py          # Pie, bar, probability, entropy gauge charts
│
├── database/                     # SQLite persistence
│   ├── __init__.py
│   └── history.py                # CRUD & CSV export
│
├── pages/                        # 8 Streamlit dashboard pages
│   ├── ui_components.py
│   ├── overview.py
│   ├── coin_flip.py
│   ├── batch_generator.py
│   ├── quantum_dice.py
│   ├── circuit_explorer.py
│   ├── statistical_analysis.py
│   ├── experiment_history.py
│   └── about.py
│
├── tests/                        # Automated pytest suite
│   ├── test_coin_flip.py
│   ├── test_random_generator.py
│   ├── test_dice.py
│   └── test_statistics.py
│
├── presentation_materials/       # Internship presentation content
│   └── presentation_content.md
│
├── assets/                       # Screenshots & static assets
└── reports/                      # Exported CSV experiment reports
```

---

## Technology Stack
- **Quantum Computing:** Qiskit, Qiskit Aer (`AerSimulator`)
- **Backend & Data:** Python 3.10+, NumPy, Pandas, SQLite
- **Frontend & Visualization:** Streamlit, Plotly, Matplotlib
- **Testing:** Pytest

---

## Installation Instructions

```powershell
# 1. Clone the repository
git clone <your-repository-url>
cd "Quantum Coin Flip Project"

# 2. Create and activate a virtual environment
python -m venv .venv
.\.venv\Scripts\Activate.ps1

# 3. Install dependencies
pip install -r requirements.txt
```

---

## Execution Instructions

Run the Streamlit dashboard:

```powershell
streamlit run app.py
```

The application will open in your browser (typically at `http://localhost:8501`).

---

## Application Features
1. **Overview:** Live backend status, cumulative metrics from SQLite, distribution chart, and quick navigation.
2. **Quantum Coin Flip:** Interactive animated coin flip executing a 1-qubit Hadamard circuit per click.
3. **Batch Random Generator:** Presets (10, 50, 100, 500, 1,000) + custom bit counts up to 10,000, using chronological shot memory, copyable output, and CSV export.
4. **Quantum Dice:** 3-qubit circuit with unbiased rejection sampling (1–6), attempt tracking, and frequency chart.
5. **Quantum Circuit Explorer:** Interactive 3-stage walkthrough (`|0⟩` → `H` → `Measurement`) with live Qiskit diagrams and metadata.
6. **Statistical Analysis:** Real dataset frequency analysis, probability comparison, and Shannon entropy gauge.
7. **Experiment History:** SQLite-backed table with record inspection, deletion, and CSV export.
8. **About Quantum Computing:** Beginner-friendly guide covering qubits, superposition, Hadamard gates, collapse, and simulator vs. QPU differences.

---

## Testing Instructions

Run the full automated test suite with `pytest`:

```powershell
.\.venv\Scripts\python.exe -m pytest -v
```

---

## Scientific Disclaimer & Limitations
- **Local Simulator vs. Physical Quantum Hardware:** This project executes genuine Qiskit quantum circuits on `AerSimulator`. Internally, a local classical simulator samples measurement outcomes using classical pseudorandom algorithms. It **does not** generate true physical quantum entropy. Running on real quantum hardware (e.g., IBM Quantum QPUs) is required for physical quantum randomness.
- **Finite Sample Fluctuations:** Finite shot counts naturally deviate from an exact 50/50 split. A balanced histogram or entropy near `1.0` bit does not by itself prove cryptographic randomness or bit independence.

---

## Future Scope
- Integration with **IBM Quantum Runtime** (`qiskit-ibm-runtime`) for execution on real quantum hardware.
- Bloch sphere statevector visualization in the Circuit Explorer.
- NIST SP 800-22 statistical randomness test suite integration for large bitstreams.

---

## References
- [Qiskit Documentation](https://docs.quantum.ibm.com/)
- [Qiskit Aer Documentation](https://qiskit.github.io/qiskit-aer/)
- [Streamlit Documentation](https://docs.streamlit.io/)
- Nielsen, M. A., & Chuang, I. L. *Quantum Computation and Quantum Information*.

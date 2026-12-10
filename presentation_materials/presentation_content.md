# QUANTUM LAB — Project Presentation Materials
**1M1B Quantum Computing Virtual Internship — Project 2: Quantum Coin Flip / Random Bit Generator**

---

## 1. Project Overview
**QUANTUM LAB** is an interactive quantum computing web application built with **Qiskit**, **Qiskit Aer**, and **Streamlit**. It demonstrates how quantum superposition and projective measurement can be used to generate binary random outcomes (`0` and `1`), multi-bit random sequences, and fair 6-sided dice rolls.

- **Application Name:** QUANTUM LAB
- **Subtitle:** Explore Randomness Through Quantum Computing
- **Engine:** Qiskit `AerSimulator` (local quantum circuit simulator)

---

## 2. Problem Statement
Classical software random number generators rely on deterministic mathematical algorithms (pseudorandom number generators, or PRNGs) seeded by classical state. Understanding how quantum mechanics offers a fundamentally different model of randomness—via superposition and measurement collapse—is a foundational concept in quantum computing.

This project addresses the challenge of making quantum randomness tangible, interactive, and mathematically transparent for students and learners through a real Qiskit circuit implementation rather than classical `random` module simulations.

---

## 3. Objectives
1. Construct genuine quantum circuits using Qiskit (`QuantumCircuit`) with Hadamard gates (`H`) and measurement operations.
2. Execute circuits on the modern `Qiskit AerSimulator` backend.
3. Build an interactive Quantum Coin Flip (`0` = HEADS, `1` = TAILS) and a Batch Random Bit Generator using chronological shot memory.
4. Implement an unbiased 3-qubit Quantum Dice module using rejection sampling (accepting `1–6`, rejecting `0` and `7`).
5. Analyze real measurement outcomes using frequency metrics and Shannon entropy $H(X)$.
6. Persist real experiment records in SQLite with CSV export, and clearly distinguish local classical simulation from physical QPU hardware.

---

## 4. Quantum Computing Concepts
- **Qubit:** The basic unit of quantum information, represented as $|\psi\rangle = \alpha|0\rangle + \beta|1\rangle$ where $|\alpha|^2 + |\beta|^2 = 1$.
- **Quantum Superposition:** A qubit's ability to exist in a linear combination of $|0\rangle$ and $|1\rangle$ prior to measurement.
- **Hadamard Gate ($H$):** A single-qubit gate that maps $|0\rangle$ to an equal superposition:
  $$H|0\rangle = \frac{|0\rangle + |1\rangle}{\sqrt{2}}$$
- **Quantum Measurement & Collapse:** Measuring $|\psi\rangle$ in the computational basis projects the state to $|0\rangle$ or $|1\rangle$ with probabilities $P(0) = |\alpha|^2 = 0.50$ and $P(1) = |\beta|^2 = 0.50$.
- **Quantum Circuits:** Sequences of qubit initializations, unitary gates, and classical measurements.

---

## 5. Tools and Technologies
| Layer | Technology |
| :--- | :--- |
| Quantum Framework | Qiskit & Qiskit Aer (`AerSimulator`) |
| Backend Language | Python 3.12 |
| Numerical Computing | NumPy, Pandas |
| Frontend Dashboard | Streamlit |
| Data Visualization | Plotly, Matplotlib |
| Persistence | SQLite (`sqlite3`) |
| Testing | Pytest |

---

## 6. System Architecture
```text
Quantum Coin Flip Project/
├── app.py                   # Streamlit entry point & sidebar navigation
├── quantum/                 # Qiskit circuit builders, Coin Flip, Batch RNG, Dice
├── analysis/                # Shannon entropy, frequency stats, Plotly charts
├── database/                # SQLite experiment history & CSV export
├── pages/                   # 8 interactive dashboard pages
├── tests/                   # Pytest unit & integration tests
├── reports/                 # Exported CSV experiment reports
└── presentation_materials/  # Internship presentation content
```

---

## 7. Methodology
1. **Circuit Construction:** Initialize $n$ qubits in $|0\rangle^{\otimes n}$ and $n$ classical bits.
2. **Superposition:** Apply Hadamard gate $H$ to every qubit.
3. **Measurement:** Measure each qubit into its corresponding classical bit.
4. **Simulation:** Transpile and run the circuit on `AerSimulator` with `memory=True` to capture chronological shot outcomes.
5. **Post-Processing & Analysis:**
   - **Coin Flip:** 1 qubit, 1 shot (`0` $\rightarrow$ HEADS, `1` $\rightarrow$ TAILS).
   - **Batch Generator:** Multi-qubit circuit, concatenated shot memory sliced to requested bit count.
   - **Quantum Dice:** 3 qubits ($2^3 = 8$ states), rejection sampling for `1–6`.
   - **Statistics:** Compute counts, percentages, frequency difference, and Shannon entropy $H(X) = -\sum P(x)\log_2 P(x)$.

---

## 8. Quantum Circuit Explanation
- **Coin Flip Circuit (`1` qubit, `1` classical bit):**
  `q_0: |0⟩ ──[ H ]──[ M ]── c_0`
  Before `H`, `q_0` is deterministically `|0⟩`. After `H`, it is in $(|0\rangle + |1\rangle)/\sqrt{2}$. Measurement collapses it to `0` or `1`.
- **Quantum Dice Circuit (`3` qubits, `3` classical bits):**
  Applies `H` to `q_0`, `q_1`, `q_2` and measures all three, producing a 3-bit string from `000` (0) to `111` (7).

---

## 9. Source Code Explanation
- `quantum/circuit_builder.py`: Initializes `AerSimulator`, constructs 1-qubit, multi-qubit, and 3-qubit circuits, and renders Qiskit `mpl` / `text` diagrams.
- `quantum/coin_flip.py`: Executes a 1-shot coin flip and maps `"0"` to `"HEADS"` and `"1"` to `"TAILS"`.
- `quantum/random_generator.py`: Uses multi-qubit Hadamard circuits and `result.get_memory()` to preserve exact chronological bitstreams.
- `quantum/quantum_dice.py`: Loops 3-qubit measurements until a value in `1..6` is obtained (rejecting `0` and `7`).
- `analysis/statistics.py`: Computes zero/one frequencies, percentages, and Shannon entropy.
- `database/history.py`: Stores real experiment results in SQLite and exports them to CSV.

---

## 10. Results and Outputs
> **[Screenshot Placeholder 1]:** Insert actual screenshot of the **Overview Dashboard** after running experiments (`assets/overview_screenshot.png`).
>
> **[Screenshot Placeholder 2]:** Insert actual screenshot of the **Quantum Coin Flip** page showing a live flip and Qiskit circuit diagram (`assets/coin_flip_screenshot.png`).
>
> **[Screenshot Placeholder 3]:** Insert actual screenshot of the **Batch Random Generator** and **Statistical Analysis** charts (`assets/batch_stats_screenshot.png`).
>
> **[Screenshot Placeholder 4]:** Insert actual screenshot of the **Quantum Dice** rejection sampling results (`assets/quantum_dice_screenshot.png`).

*(Record actual observed counts, percentages, and Shannon entropy values from your live application runs here.)*

---

## 11. Observations and Learnings
- Applying a Hadamard gate to $|0\rangle$ produces an equal 50/50 theoretical probability distribution, but finite sample sizes exhibit natural binomial fluctuations around 50%.
- Using `result.get_memory()` is essential for preserving the true chronological order of generated bits, whereas `get_counts()` only returns aggregated frequencies.
- Modulo mapping (`val % 6 + 1`) on 3 qubits introduces bias (1 and 2 would appear with probability 2/8 instead of 1/6); rejection sampling eliminates this bias cleanly.

---

## 12. Challenges and Limitations
- **Local Simulator vs. Physical QPU:** Qiskit `AerSimulator` runs on a classical computer and samples outcomes using classical pseudorandom algorithms internally. It models quantum probability distributions accurately for learning and testing, but it does **not** produce physical quantum entropy.
- **Qubit Scaling:** Simulating large numbers of qubits classically requires exponential memory ($2^n$ statevector amplitudes), so batch generation uses a practical multi-qubit register (up to 12 qubits per shot) across multiple shots.

---

## 13. Conclusion and Future Scope
**Conclusion:** QUANTUM LAB successfully demonstrates quantum superposition, Hadamard gates, measurement collapse, rejection sampling, and Shannon entropy analysis in a modular Qiskit + Streamlit application.

**Future Scope:**
- Connect to real quantum hardware via **IBM Quantum Runtime** (`qiskit-ibm-runtime`) to compare physical QPU entropy and hardware noise against `AerSimulator`.
- Add Bloch sphere state visualization and NIST randomness test suite checks for large bitstreams.
- Support multi-qubit entanglement experiments (Bell states) for correlated randomness demonstrations.

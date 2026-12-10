# 1M1B Quantum Computing Virtual Internship — Presentation Compliance Checklist

**Presentation File:** `final_submission/QUANTUM_LAB_Internship_Presentation.pptx` (19 slides, 16:9 widescreen)  
**Backup Preserved:** `final_submission/backup/QUANTUM_LAB_Internship_Presentation_v1_backup.pptx`  
**Speaker Notes:** `final_submission/Presentation_Speaker_Notes.docx` & embedded in all `19/19` slides  
**PDF Preview:** `final_submission/Presentation_Preview.pdf`

| # | Mandatory 1M1B Section | Slide Number(s) | Verification Status | Verified Content Summary |
| :-: | :--- | :---: | :---: | :--- |
| 1 | **Project Title** | Slide 1 | Verified | Title (`QUANTUM LAB`), Subtitle (`Quantum Coin Flip & Random Bit Generator`), 1M1B Internship, Project 2, Intern (`Kuppam Dheepesh Gupta`), Project Level (`BASIC (BEGINNER)`), and core technologies. |
| 2 | **Project Level** | Slides 1 & 2 | Verified | Explicitly classified as `BASIC (BEGINNER)` explaining foundational quantum circuit simulation scope. |
| 3 | **Problem Statement** | Slide 2 | Verified | Covers deterministic classical PRNGs, beginner conceptual barriers, interactive demo gap, random bit generation rationale, and how QUANTUM LAB solves it. |
| 4 | **Project Overview** | Slide 3 | Verified | Lists all 8 modules, intended educational outcome, and embeds `01_overview.png`. |
| 5 | **Quantum Computing Concepts Used** | Slides 4 & 5 | Verified | Covers Qubits (`|ψ⟩ = α|0⟩ + β|1⟩`, `|α|² + |β|² = 1`), Superposition, Hadamard Gate (`H|0⟩ = (|0⟩ + |1⟩)/√2`), Born Rule (`50% / 50%`), Quantum Measurement, Rejection Sampling (3-qubit dice), and `03_quantum_circuit.png`. |
| 6 | **Tools and Technologies** | Slide 6 | Verified | Table of exact `requirements.txt` versions (Python `3.12.10`, Qiskit `2.6.3`, Qiskit Aer `0.18.4`, Streamlit `1.68.0`, NumPy `2.5.5`, Pandas `3.1.2`, Plotly `7.2.0`, Matplotlib `3.11.2`, SQLite, Pytest `9.2.0`). |
| 7 | **Methodology / Implementation** | Slides 7 & 8 | Verified | 8-step pipeline (`Initialize` → `Construct` → `Hadamard` → `Measure` → `Simulate` → `Extract` → `Analyze` → `Persist`), Coin Flip / Batch RNG / Dice workflows, and 4-layer System Architecture. |
| 8 | **Code** | Slides 9 & 10 | Verified | Actual source code from `quantum/circuit_builder.py`, `quantum/coin_flip.py`, `quantum/random_generator.py` (`result.get_memory()`), and `quantum/quantum_dice.py` (rejection sampling) with side-by-side explanations. |
| 9 | **Results and Outputs** | Slides 11–15 | Verified | Embeds all 11 genuine screenshots (`01_overview.png` through `10_experiment_history.png` + `12_test_results.png`), recorded metrics (`1,002` bits: `498` zeros / `49.7%`, `504` ones / `50.3%`, diff `6`, Shannon entropy `0.999974 bits`), and `13 passed in 10.14s`. |
| 10 | **Observations and Learnings** | Slide 16 | Verified | Explicitly lists 6 experimental observations and 6 personal technical learnings. |
| 11 | **Challenges and Limitations** | Slide 17 | Verified | Clearly separates Technical Challenges (chronological memory, rejection sampling, SQLite/CSV, UI integration) from Scientific Limitations (`AerSimulator` classical CPU simulation, no physical quantum entropy). |
| 12 | **Conclusion and Future Scope** | Slide 18 | Verified | Summarizes implemented features & `13/13` passing tests, and clearly distinguishes proposed Future Scope (IBM Quantum Runtime / real QPU, Bloch sphere, NIST tests). |
| — | **References & Acknowledgement** | Slide 19 | Verified | Verified documentation/textbook references, GitHub link, and 1M1B acknowledgement. |

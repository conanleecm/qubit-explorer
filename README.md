# Qubit Explorer

**An Interactive Quantum Computing Lab**

[Launch Qubit Explorer](https://qubit-explorer.streamlit.app/)

*For the best experience, use a desktop or laptop.*


Qubit Explorer introduces quantum computing through interactive puzzles. Learners manipulate a simulated qubit using quantum gates, visualize how its state changes and discover the principles of superposition, phase and quantum interference.

No prior knowledge of quantum computing is required.

## Features

- **Eight progressive puzzles** challenging learners to reach target quantum states in the fewest possible moves using seven quantum gates (I, X, H, Z, S, Y and T).
- **Interactive Bloch sphere** displaying current and target quantum states.
- **Interactive complex plane** illustrating the relationship between phase and amplitude.
- **Real-time feedback** on measurement probabilities, gate sequences and move counts.
- **Guided learning** through tutorials, hints, knowledge checks and explanations.
- **Progress tracking** allowing learners to revisit unlocked levels within a session.

## Screenshots

### Quantum Gate Puzzles

![Quantum gate puzzle gameplay](screenshots/gameplay.png)

### Interactive Bloch Sphere

![Interactive Bloch sphere](screenshots/bloch-sphere.png)

### Understanding Quantum Phase

![Interactive complex plane](screenshots/complex-plane.png)

## Learning Objectives

By completing the eight puzzles, learners will be able to:

- Interpret single-qubit state vectors and calculate measurement probabilities.
- Explain superposition, relative phase and quantum interference.
- Apply quantum gates and explain why their order matters.
- Recognize equivalent quantum states that differ only by a global phase.
- Interpret quantum states using the Bloch sphere.

## Technical Implementation

Qubit Explorer is built with Python, Streamlit and Plotly. The single-qubit simulator is implemented from scratch using Python's built-in complex number support without relying on external quantum computing libraries.

Quantum states are represented by two complex probability amplitudes. Quantum gates transform these amplitudes according to their mathematical definitions. State comparisons account for global phase equivalence and use floating-point tolerance to handle numerical errors.

The simulator models ideal single-qubit operations and displays predicted measurement probabilities without performing actual measurements.

### Application Architecture

| File | Purpose |
| --- | --- |
| `app.py` | Streamlit interface, navigation and session management |
| `quantum.py` | Quantum simulation and mathematical operations |
| `puzzles.py` | Puzzle definitions and educational content |
| `visualizations.py` | Interactive Bloch sphere and complex plane |
| `formatting.py` | Formatting real and complex amplitudes |
| `main.py` | Command-line interface for experimenting with quantum gates |
| `test_quantum.py` | Automated tests for quantum operations |
| `test_puzzles.py` | Automated tests for puzzle solvability and optimal moves |

## Installation and Usage

**Prerequisites:** Python 3.12 or later and Git.

Clone the repository and create a virtual environment.

```bash
git clone https://github.com/conanleecm/qubit-explorer.git
cd qubit-explorer
python -m venv .venv
```

Activate the virtual environment.

**Windows (PowerShell)**

```powershell
.\.venv\Scripts\Activate.ps1
```

**macOS and Linux**

```bash
source .venv/bin/activate
```

Install dependencies and launch the application.

```bash
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

## Testing

Automated tests verify quantum gate operations, state validation, measurement probabilities, global phase equivalence and Bloch sphere coordinates.

Puzzle tests use Python's `itertools.product()` to generate and evaluate all shorter gate sequences, verifying that each puzzle's stated optimal move count is correct.

```bash
python test_quantum.py
python test_puzzles.py
```

## Author

**Conan Lee** | [LinkedIn](https://www.linkedin.com/in/conan-lee/)

With a background in physics, science education and psychology, I developed Qubit Explorer to explore how interactive learning can make abstract scientific concepts more accessible.

The project also served as a practical opportunity to develop my Python programming, mathematical modelling and software development skills.

## Acknowledgements

ChatGPT assisted with programming guidance, code generation, debugging and code review. I reviewed, adapted and tested the implementation throughout development.
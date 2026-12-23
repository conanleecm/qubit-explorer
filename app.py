import streamlit as st
from puzzles import levels, gate_descriptions
from quantum import get_probabilities, are_states_equivalent, gate_functions, get_state_name
def format_state(state):
    return f"[{state[0]:.3g}, {state[1]:.3g}]"

if "screen" not in st.session_state:
    st.session_state.screen = "intro"

if st.session_state.screen == "intro":

    st.header("Quantum Computing Lab")

    st.write(
        "Explore the fundamentals of quantum computing by solving puzzles, "
        "experimenting with quantum gates and discovering how quantum states change."
    )

    st.divider()
    st.subheader("1. From Bits to Qubits")

    bit_col, qubit_col = st.columns(2)

    with bit_col:
        st.write("**Classical Bit**")
        st.write("### 0 or 1")
        st.write(
            "The basic unit of classical information.\n\n"
            "A bit can only be either 0 or 1."
        )

    with qubit_col:
        st.write("**Quantum Bit (Qubit)**")
        st.write("### |0⟩ and |1⟩")
        st.write(
            "The basic unit of quantum information. \n\n"
            "A qubit can be a combination of both |0⟩ and |1⟩."
        )

    st.divider()
    st.subheader("2. Superposition and Measurement")

    st.write(
        "|0⟩ and |1⟩ are the basic quantum states. "
        "A combination of both is called **superposition**.\n\n"
        "Although a qubit can be in a superposition, "
        "each measurement produces only one outcome — either 0 or 1. "
        "The qubit's quantum state determines how likely each outcome is."
    )

    zero_col, one_col, plus_col = st.columns(3)

    with zero_col:
        st.write("### |0⟩")
        st.write("Measuring 0: 100%")
        st.progress(1.0)
        st.write("Measuring 1: 0%")
        st.progress(0.0)

    with one_col:
        st.write("### |1⟩")
        st.write("Measuring 0: 0%")
        st.progress(0.0)
        st.write("Measuring 1: 100%")
        st.progress(1.0)

    with plus_col:
        st.write("### |+⟩")
        st.write("Measuring 0: 50%")
        st.progress(0.5)
        st.write("Measuring 1: 50%")
        st.progress(0.5)

    st.write(
        "The state |+⟩ is an example of superposition with equal probabilities of measuring 0 and 1. "
        "However, not all superpositions have equal probabilities."
    )

    st.write(
        "**Note:** The probability bars show how likely each measurement outcome is. "
        "No actual measurement is performed."
    )

    st.divider()
    st.subheader("3. State Vectors")

    st.write(
        "A qubit's quantum state can be represented by two numbers, called probability amplitudes. "
        "We write these numbers together as a state vector, such as [0.6, 0.8]. "
        "The first number corresponds to |0⟩, and the second corresponds to |1⟩."
    )

    st.write(
        r"| Quantum state | State vector |" "\n"
        r"| --- | --- |" "\n"
        r"| \|0⟩ | [1, 0] |" "\n"
        r"| \|1⟩ | [0, 1] |" "\n"
        r"| \|+⟩ | [0.707, 0.707] (rounded) |" "\n"
        r"| \|-⟩ | [0.707, -0.707] (rounded) |"
    )

    st.write(
        "To calculate the probability of measuring 0 or 1, "
        "square the absolute value of the corresponding amplitude."
    )

    st.write("**Example:** Consider the state vector:")

    st.latex(r"[0.6,\ 0.8]")

    p0_col, p1_col = st.columns(2)

    with p0_col:
        st.write("Probability of measuring 0")
        st.latex(r"|0.6|^2 = 36\%")
        st.progress(0.36)

    with p1_col:
        st.write("Probability of measuring 1")
        st.latex(r"|0.8|^2 = 64\%")
        st.progress(0.64)

    st.write("The two probabilities must always add up to 100%.")

    st.write(
        "Unlike probabilities, amplitudes can be negative. "
        "The signs of these amplitudes can affect how a quantum state changes when quantum gates are applied."
    )

    st.divider()
    st.subheader("4. Quantum Gates")

    st.write(
        "Quantum gates are operations that transform a qubit's quantum state "
        "in a predictable way."
    )

    st.markdown(
        "| Gate | Name | Function |\n"
        "| --- | --- | --- |\n"
        "| I | Identity | Leaves the qubit's state unchanged.|\n"
        "| X | Pauli-X | Swaps the two amplitudes, changing \\|0⟩ to \\|1⟩ and vice versa. |\n"
        "| H | Hadamard | Transforms \\|0⟩ or \\|1⟩ into a superposition with equal probabilities of measuring 0 or 1. |"
    )

    st.write(
        "You can apply multiple gates in sequence. "
        "Changing their order can change the resulting state."
    )

    st.divider()
    st.subheader("5. Your Mission")

    st.write(
        "Transform the qubit from its initial state to the target state using the available quantum gates.\n\n"
        "Experiment freely, reset whenever needed and try to solve each puzzle in the fewest moves possible. "
        "After solving each puzzle, answer a short question to check your understanding."
    )

    st.divider()
    if "level_index" not in st.session_state:
        button_label = "Start Lab"
    else:
        button_label = "Resume Lab"
    if st.button(button_label, width="stretch", type="primary"):
            st.session_state.screen = "lab"
            st.rerun()

    st.stop()
    
with st.sidebar.expander("How to Play", expanded=False):
    st.write(
        "1. **Observe** — Compare your current and target states. \n"
        "2. **Experiment** — Apply quantum gates to change the state. \n"
        "3. **Solve** — Reach the target state in the fewest moves possible. \n"
        "4. **Reflect** — Answer the knowledge check to advance to the next level."
    )
if "level_index" not in st.session_state:
    st.session_state.level_index = 0

level = levels[st.session_state.level_index]

st.subheader(f"Level {level["level_number"]}: {level["level_title"]}")
st.write(f"Objective: {level['objective']}")

if "state" not in st.session_state:
    st.session_state.state = level["initial_state"].copy()

if "gate_history" not in st.session_state:
    st.session_state.gate_history = []

target_state = level["target_state"].copy()
puzzle_solved = are_states_equivalent(st.session_state.state, target_state)

with st.sidebar.expander("Quantum Gate Guide", expanded=False):
    for gate in level["available_gates"]:
        st.write(gate_descriptions[gate])

if st.sidebar.button("Review Introduction", width="stretch"):
    st.session_state.screen = "intro"
    st.rerun()

current_col, target_col = st.columns(2)

with current_col:
    with st.container(border=True):
        st.metric("Current State", get_state_name(st.session_state.state))
        st.write(f"State vector: {format_state(st.session_state.state)}")

with target_col:
    with st.container(border=True):
        st.metric("Target State", get_state_name(target_state))
        st.write(f"State vector: {format_state(target_state)}")

p0, p1 = get_probabilities(st.session_state.state)
st.write(f"Probability of measuring 0: {p0:.1%}")
st.progress(float(p0))
st.write(f"Probability of measuring 1: {p1:.1%}")
st.progress(float(p1))

gate_cols = st.columns(len(level["available_gates"]) + 1)

for index, gate in enumerate(level["available_gates"]):
    if gate_cols[index].button(gate, disabled=puzzle_solved, width="stretch", type="primary"):
        st.session_state.state = gate_functions[gate](st.session_state.state)
        st.session_state.gate_history.append(gate)
        st.rerun()    

if gate_cols[-1].button("Reset", width="stretch", type="secondary"):
    st.session_state.state = level["initial_state"].copy()
    st.session_state.gate_history.clear()
    st.write("Puzzle reset.")
    st.rerun()

st.write(f"Applied Gate Sequence: {' → '.join(st.session_state.gate_history)}")
st.write(f"Moves: {len(st.session_state.gate_history)} | Optimal moves: {level['optimal_moves']}")

if not puzzle_solved:
    with st.expander("Need a Hint?", expanded=False):
        st.write(level["hint"])

if puzzle_solved:
    st.success("Puzzle completed!")
    if len(st.session_state.gate_history) == level["optimal_moves"]:
        st.write("Excellent! You found an optimal solution.")
    else:
        st.write("Puzzle solved! Can you find a shorter solution?")
    if format_state(st.session_state.state) != format_state(target_state):
        st.write("**Note:** Although these state vectors look different, they describe the same quantum state. "
                "Reversing the signs of both amplitudes does not change the quantum state."
                )
    
    st.subheader("Knowledge Check")
    answer = st.radio(
        level["question"], 
        level["options"],
        index = None
    )

    if answer is not None:
        if answer == level["correct_answer"]:
            st.success("Correct!")            
        else:
            st.info("Not quite!")
        st.subheader("Lesson Learned")
        st.write(level["learning_note"])


    if st.session_state.level_index < len(levels) - 1:
        if st.button("Next Level", disabled=answer is None, width="stretch", type="primary"):
            st.session_state.level_index = st.session_state.level_index + 1
            level = levels[st.session_state.level_index]
            st.session_state.state = level["initial_state"].copy()
            st.session_state.gate_history.clear()
            st.rerun()
    elif answer is not None:
        st.success("Congratulations! You have successfully completed all levels.")
        if st.button("Play Again", width="stretch", type="primary"):
            st.session_state.level_index = 0
            st.session_state.state = levels[0]["initial_state"].copy()
            st.session_state.gate_history.clear()
            st.rerun()
                    
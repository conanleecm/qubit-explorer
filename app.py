import streamlit as st
import math
from puzzles import levels, gate_descriptions
from quantum import (
    get_probabilities,
    calculate_probability,
    are_states_equivalent,
    gate_functions,
    get_state_name,
)
from formatting import format_state, format_amplitude
from visualizations import create_complex_plane, create_bloch_sphere

st.set_page_config(page_title="Qubit Explorer")


def scroll_if_requested():
    if not st.session_state.get("scroll_to_top", False):
        return

    st.session_state.scroll_to_top = False

    request_id = st.session_state.get("scroll_request_id", 0) + 1
    st.session_state.scroll_request_id = request_id

    st.html(
        f"""
        <script>
        // Scroll request {request_id}
        requestAnimationFrame(() => {{
            requestAnimationFrame(() => {{
                const main = document.querySelector('[data-testid="stMain"]');
                if (main) main.scrollTop = 0;
            }});
        }});
        </script>
        """,
        unsafe_allow_javascript=True,
    )


def display_state(label, state):
    with st.container(border=True):
        state_name = get_state_name(state)

        if state_name == "Other state":
            state_name = "Superposition"

        st.metric(f"**{label}**", state_name)
        st.write(f"**State vector**: {format_state(state)}")


def save_level_progress():
    index = st.session_state.level_index

    saved_level = {
        "state": st.session_state.state.copy(),
        "gate_history": st.session_state.gate_history.copy(),
    }

    st.session_state.level_progress[index] = saved_level


def load_level_progress(index):
    if index in st.session_state.level_progress:
        saved_level = st.session_state.level_progress[index]
        st.session_state.state = saved_level["state"].copy()
        st.session_state.gate_history = saved_level["gate_history"].copy()

    else:
        level = levels[index]
        st.session_state.state = level["initial_state"].copy()
        st.session_state.gate_history = []


if "screen" not in st.session_state:
    st.session_state.screen = "intro"

if st.session_state.screen == "intro":

    st.header("Qubit Explorer")

    st.write("**An Interactive Quantum Computing Lab**")

    st.write(
        "Explore the fundamentals of quantum computing by solving puzzles, "
        "experimenting with quantum gates and discovering how quantum states change."
    )

    st.caption("For the best experience, use a desktop or laptop.")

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
        "**Note:** The probability bars show how likely it is to measure 0 or 1. "
        "No actual measurement is performed."
    )

    st.divider()
    st.subheader("3. State Vectors")

    st.write(
        "A qubit's quantum state can be represented by two numbers, "
        "called **probability amplitudes**. "
        "We write these numbers together as a **state vector**, "
        "such as [0.6, 0.8]. "
        "The first number corresponds to |0⟩, and the second corresponds to |1⟩."
    )

    st.write(
        r"| Quantum state | State vector |"
        "\n"
        r"| --- | --- |"
        "\n"
        r"| \|0⟩ | [1, 0] |"
        "\n"
        r"| \|1⟩ | [0, 1] |"
        "\n"
        r"| \|+⟩ | [0.707, 0.707] (rounded) |"
        "\n"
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
        "**Quantum gates** are operations that transform a qubit's quantum state "
        "in a predictable way."
    )

    st.markdown(
        "| Gate | Name | Function |\n"
        "| --- | --- | --- |\n"
        "| **I** | Identity | Leaves the qubit's state unchanged.|\n"
        "| **X** | Pauli-X | Swaps the two amplitudes, changing \\|0⟩ to \\|1⟩ and vice versa. |\n"
        "| **H** | Hadamard | Transforms \\|0⟩ or \\|1⟩ into a superposition with equal probabilities of measuring 0 or 1. |\n"
        "| **Z** | Pauli-Z | Reverses the sign of the second amplitude. |"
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
        button_label = "**Start**"
    else:
        button_label = "**Resume**"
    if st.button(button_label, width="stretch", type="primary"):
        st.session_state.screen = "lab"
        st.session_state.scroll_to_top = True
        st.rerun()

    scroll_if_requested()
    st.stop()

if st.session_state.screen == "intermediate":
    st.header("Beyond Real Amplitudes")

    st.write("Let's explore complex amplitudes and phase.")

    st.subheader("1. Complex Amplitudes")

    st.write(
        "So far, we have used real numbers to represent quantum amplitudes. "
        "However, amplitudes can also be **complex numbers**.\n\n"
        "Complex numbers can include the **imaginary unit i**, defined as:"
    )

    st.latex(r"i\times i=-1")

    st.write("A complex number contains a **real part** and an **imaginary part**.")

    st.latex(r"0.3+0.4i")

    st.write("In this example, 0.3 is the real part and 0.4 is the imaginary part.")

    st.divider()

    st.subheader("2. Probabilities with Complex Amplitudes")

    st.write(
        "Just as before, to calculate the probability of measuring 0 or 1, "
        "square the absolute value of the corresponding amplitude.\n\n"
        "For a complex amplitude, square the real and imaginary parts "
        "and add them together."
    )

    st.latex(r"|a+bi|^2=a^2+b^2")

    st.write("**Example:** Consider the amplitude:")

    st.latex(r"0.3+0.4i")

    st.latex(r"|0.3+0.4i|^2=0.3^2+0.4^2=0.25=25\%")

    st.progress(0.25)

    st.divider()

    st.subheader("3. Understanding Phase")

    st.write(
        "A complex amplitude can be represented as an arrow on a plane. "
        "The horizontal axis represents its real part, "
        "while the vertical axis represents its imaginary part."
    )

    phase_degrees = st.slider("**Phase (degrees)**", 0, 360, 45)
    phase_radians = math.radians(phase_degrees)

    amplitude = 0.5 * math.cos(phase_radians) + 0.5j * math.sin(phase_radians)
    fig = create_complex_plane(amplitude, phase_degrees)
    st.plotly_chart(fig, config={"displayModeBar": False})

    amp_col, abs_col, prob_col = st.columns(3)
    with amp_col:
        st.write(f"**Amplitude:** {format_amplitude(amplitude)}")
    with abs_col:
        st.write(f"**Absolute value:** {abs(amplitude):.2f}")
    with prob_col:
        st.write(f"**Associated probability:** {calculate_probability(amplitude):.1%}")

    st.write(
        "The length of the arrow represents the absolute value of the amplitude. "
        "The angle measured counterclockwise from the positive real axis is called its **phase**.\n\n"
        "Changing the phase rotates the arrow without changing its length. "
        "Therefore, the probability associated with that amplitude remains unchanged."
    )

    st.divider()

    st.subheader("4. Relative and Global Phase")

    st.write(
        "When both amplitudes are nonzero, the difference between their "
        "phases is called **relative phase**.\n\n"
        "Changing the relative phase can change the quantum state "
        "even when the probabilities of measuring 0 and 1 remain unchanged."
    )

    st.markdown(
        "| Quantum state | State vector (rounded) | Relative phase | Measuring 0 | Measuring 1 |\n"
        "| --- | --- | --- | --- | --- |\n"
        "| \\|+⟩ | [0.707, 0.707] | 0° | 50% | 50% |\n"
        "| \\|−⟩ | [0.707, −0.707] | 180° | 50% | 50% |"
    )

    st.caption("State vectors are rounded to three decimal places.")

    st.write(
        "Both states have the same probabilities of measuring 0 and 1, "
        "but their different relative phases make them different quantum states.\n\n"
        "In contrast, rotating both amplitudes by the same angle "
        "does not change their relative phase. "
        "This is called a **global phase change**, which preserves the quantum state."
    )

    st.divider()

    st.subheader("5. Additional Quantum Gates")

    st.write(
        "In Level 5, you used the Z gate to reverse the sign of the second amplitude. "
        "This is equivalent to changing its phase by 180°.\n\n"
        "The following gates allow us to explore more complex quantum transformations."
    )

    st.markdown(
        "| Gate | Name | Function |\n"
        "| --- | --- | --- |\n"
        "| Z | Pauli-Z | Multiplies the second amplitude by −1 (180° phase change). |\n"
        "| S | Phase | Multiplies the second amplitude by i (90° phase change). |\n"
        "| **Y** | Pauli-Y | Swaps the amplitudes, then multiplies the first by −i and the second by\u00a0i. |\n"
        "| T | 45° Phase | Multiplies the second amplitude by $\\frac{1+i}{\\sqrt{2}}$ (45° phase change). |"
    )

    st.write(
        "The Z, S and T gates change the phase of the second amplitude without changing its absolute value. "
        "Therefore, the probabilities of measuring 0 or 1 remain unchanged.\n\n"
        "The Y gate, however, swaps these probabilities."
    )

    st.divider()

    st.subheader("6. Phase and Quantum Interference")

    st.write(
        "Recall from Level 4 that |+⟩ and |−⟩ have the same probabilities "
        "of measuring 0 and 1 but differ in the sign of their second amplitude. "
        "This difference can cause the two states to behave differently "
        "when quantum gates are applied.\n\n"
        "The Hadamard gate adds and subtracts the two amplitudes, "
        "then divides each result by $\\sqrt{2}$."
    )

    st.latex(
        r"[a,b]\rightarrow" r"\left[\frac{a+b}{\sqrt{2}},\frac{a-b}{\sqrt{2}}\right]"
    )

    st.write("The table shows how applying the H gate changes each state.")

    st.markdown(
        "| State | State vector (rounded) | Measuring 0 | Measuring 1 |\n"
        "| --- | --- | --- | --- |\n"
        "| \\|+⟩ → \\|0⟩ | [0.707, 0.707] → [1, 0] | 50% → 100% | 50% → 0% |\n"
        "| \\|−⟩ → \\|1⟩ | [0.707, −0.707] → [0, 1] | 50% → 0% | 50% → 100% |"
    )

    st.write(
        "Although the two initial states have the same probabilities of measuring 0 and 1, "
        "their different relative phases lead to different results.\n\n"
        "This is an example of **quantum interference**, where amplitudes reinforce or cancel each other."
    )

    st.divider()

    if st.button("**Continue**", width="stretch", type="primary"):
        st.session_state.screen = "lab"
        st.session_state.scroll_to_top = True
        st.rerun()

    scroll_if_requested()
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

if "unlocked_level_index" not in st.session_state:
    st.session_state.unlocked_level_index = 0

if "completed_level_index" not in st.session_state:
    st.session_state.completed_level_index = -1

if "level_progress" not in st.session_state:
    st.session_state.level_progress = {}

level = levels[st.session_state.level_index]

st.subheader(f"Level {level["level_number"]}: {level["level_title"]}")
st.write(f"**Objective:** {level['objective']}")

if "state" not in st.session_state:
    st.session_state.state = level["initial_state"].copy()

if "gate_history" not in st.session_state:
    st.session_state.gate_history = []

target_state = level["target_state"].copy()
puzzle_solved = are_states_equivalent(st.session_state.state, target_state)

with st.sidebar.expander("Levels", expanded=True):
    for index, puzzle in enumerate(levels):
        if index <= st.session_state.completed_level_index:
            button_label = f"✓ Level {puzzle["level_number"]}: {puzzle["level_title"]}"
        else:
            button_label = f"Level {puzzle["level_number"]}: {puzzle["level_title"]}"
        if index == st.session_state.level_index:
            button_type = "primary"
        else:
            button_type = "secondary"

        if st.button(
            button_label,
            disabled=index > st.session_state.unlocked_level_index,
            width="stretch",
            type=button_type,
        ):
            save_level_progress()
            st.session_state.level_index = index
            load_level_progress(index)
            st.session_state.scroll_to_top = True
            st.rerun()

with st.sidebar.expander("Quantum Gate Guide", expanded=False):
    for gate in level["available_gates"]:
        st.write(gate_descriptions[gate])

if st.sidebar.button("Review Introduction", width="stretch"):
    st.session_state.screen = "intro"
    st.session_state.scroll_to_top = True
    st.rerun()

if level["level_number"] >= 6:
    if st.sidebar.button("Review Intermediate Concepts", width="stretch"):
        st.session_state.screen = "intermediate"
        st.session_state.scroll_to_top = True
        st.rerun()

current_col, target_col = st.columns(2)

with current_col:
    display_state("Current State", st.session_state.state)

with target_col:
    display_state("Target State", target_state)

p0, p1 = get_probabilities(st.session_state.state)
st.write(f"**Probability of measuring 0:** {p0:.1%}")
st.progress(float(p0))
st.write(f"**Probability of measuring 1:** {p1:.1%}")
st.progress(float(p1))

gate_cols = st.columns(len(level["available_gates"]) + 1)

for index, gate in enumerate(level["available_gates"]):
    if gate_cols[index].button(
        gate, disabled=puzzle_solved, width="stretch", type="primary"
    ):
        st.session_state.state = gate_functions[gate](st.session_state.state)
        st.session_state.gate_history.append(gate)
        st.rerun()

if gate_cols[-1].button("Reset", width="stretch", type="secondary"):
    st.session_state.state = level["initial_state"].copy()
    st.session_state.gate_history.clear()
    st.rerun()

st.write(f"**Applied Gate Sequence**: {' → '.join(st.session_state.gate_history)}")
st.write(
    f"**Moves:** {len(st.session_state.gate_history)} | **Optimal moves:** {level['optimal_moves']}"
)

with st.expander("Bloch Sphere", expanded=True):
    st.write(
        "The **Bloch sphere** represents a qubit's quantum state as a point on its surface. "
        "The top and bottom represent |0⟩ and |1⟩, while states along the equator "
        "have equal probabilities of measuring 0 or 1."
    )

    st.caption("Drag to rotate the sphere.")

    fig = create_bloch_sphere(st.session_state.state, level["target_state"])
    st.plotly_chart(fig, config={"displayModeBar": False, "scrollZoom": False})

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
        st.write(
            "**Note:** Although these state vectors look different, they describe the same quantum state."
        )

    st.subheader("Knowledge Check")

    if st.session_state.level_index <= st.session_state.completed_level_index:
        answer = st.radio(
            level["question"],
            level["options"],
            index=level["options"].index(level["correct_answer"]),
            disabled=True,
        )
    else:
        answer = st.radio(level["question"], level["options"], index=None)

    if answer == level["correct_answer"]:
        if st.session_state.level_index > st.session_state.completed_level_index:
            st.session_state.completed_level_index = st.session_state.level_index
            st.rerun()
        st.success("Correct!")
        st.subheader("Lesson Learned")
        st.write(level["learning_note"])

        if st.session_state.level_index < len(levels) - 1:
            if st.button("**Next Level**", width="stretch", type="primary"):
                save_level_progress()
                st.session_state.level_index += 1

                is_new_level = (
                    st.session_state.level_index > st.session_state.unlocked_level_index
                )

                st.session_state.unlocked_level_index = max(
                    st.session_state.unlocked_level_index, st.session_state.level_index
                )
                level = levels[st.session_state.level_index]
                load_level_progress(st.session_state.level_index)

                if level["level_number"] == 6 and is_new_level:
                    st.session_state.screen = "intermediate"

                st.session_state.scroll_to_top = True
                st.rerun()

        else:
            st.success("Congratulations! You have successfully completed all levels.")

            if st.button("**Play Again**", width="stretch", type="primary"):
                st.session_state.unlocked_level_index = 0
                st.session_state.completed_level_index = -1
                st.session_state.level_progress.clear()
                st.session_state.level_index = 0
                st.session_state.state = levels[0]["initial_state"].copy()
                st.session_state.gate_history.clear()
                st.session_state.scroll_to_top = True
                st.rerun()

    elif answer is not None:
        st.info("Not quite!")

scroll_if_requested()

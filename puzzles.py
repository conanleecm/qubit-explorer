import math

level_1 = {
    "level_number": 1,
    "level_title": "Flip the Qubit",
    "objective": "Transform state |0⟩ into state |1⟩.",
    "initial_state": [1, 0],
    "target_state": [0, 1],
    "available_gates": ["I", "X"],
    "optimal_moves": 1,
    "hint": "Which gate swaps the two amplitudes?",
    "question": "What happens when you measure a qubit in state |1⟩?",
    "options": [
        "Always get 0",
        "Always get 1",
        "Get either 0 or 1 with equal probability",
    ],
    "correct_answer": "Always get 1",
    "learning_note": (
        "The Pauli-X gate swaps the two amplitudes, transforming |0⟩ into |1⟩ and vice versa. "
        "When a qubit is in state |1⟩, measuring it gives 1 with certainty."
    ),
}

level_2 = {
    "level_number": 2,
    "level_title": "Create Superposition",
    "objective": "Transform state |0⟩ into state |+⟩.",
    "initial_state": [1, 0],
    "target_state": [1 / math.sqrt(2), 1 / math.sqrt(2)],
    "available_gates": ["I", "X", "H"],
    "optimal_moves": 1,
    "hint": "Which gate transforms a basic quantum state into a superposition?",
    "question": "What is the probability of measuring 0 when the qubit is in state |+⟩?",
    "options": ["0%", "50%", "100%"],
    "correct_answer": "50%",
    "learning_note": (
        "The Hadamard gate transforms |0⟩ into |+⟩, a superposition with two equal amplitudes. "
        "This gives a 50% probability of measuring 0 and a 50% probability of measuring 1."
    ),
}

level_3 = {
    "level_number": 3,
    "level_title": "Reverse the Transformation",
    "objective": "The X gate was applied to |0⟩, followed by the H gate. Restore the original state |0⟩.",
    "initial_state": [1 / math.sqrt(2), -1 / math.sqrt(2)],
    "target_state": [1, 0],
    "available_gates": ["I", "X", "H"],
    "optimal_moves": 2,
    "hint": "Think about which gate you should undo first to reverse the original sequence.",
    "question": "What is the general rule for undoing a sequence of X and H gates?",
    "options": [
        "Apply the same gates in the same order.",
        "Apply the same gates in reverse order.",
        "Apply only the last gate again.",
        "Quantum gate sequences cannot be reversed.",
    ],
    "correct_answer": "Apply the same gates in reverse order.",
    "learning_note": (
        "Quantum gates are reversible. "
        "The X and H gates can each be undone by applying the same gate again. "
        "To reverse a sequence of gates, undo them in reverse order."
    ),
}

level_4 = {
    "level_number": 4,
    "level_title": "Quantum Interference",
    "objective": "Transform state |+⟩ into state |−⟩.",
    "initial_state": [1 / math.sqrt(2), 1 / math.sqrt(2)],
    "target_state": [1 / math.sqrt(2), -1 / math.sqrt(2)],
    "available_gates": ["I", "X", "H"],
    "optimal_moves": 3,
    "hint": "Could reaching |0⟩ or |1⟩ first help you create |−⟩?",
    "question": "Why are |+⟩ and |−⟩ different quantum states?",
    "options": [
        "They have different probabilities of measuring 0 and 1.",
        "They have opposite signs for the second amplitude.",
        "They have different numbers of amplitudes.",
    ],
    "correct_answer": "They have opposite signs for the second amplitude.",
    "learning_note": (
        "The states |+⟩ and |−⟩ have the same probabilities of measuring 0 and 1 "
        "but have opposite signs for the second amplitude. "
        "The signs affect how amplitudes add together or cancel each other "
        "when quantum gates are applied. This is called **quantum interference**."
    ),
}

level_5 = {
    "level_number": 5,
    "level_title": "Flip the Phase",
    "objective": "Transform state |+⟩ into state |−⟩ using the new set of gates.",
    "initial_state": [1 / math.sqrt(2), 1 / math.sqrt(2)],
    "target_state": [1 / math.sqrt(2), -1 / math.sqrt(2)],
    "available_gates": ["I", "X", "H", "Z"],
    "optimal_moves": 1,
    "hint": "Which gate reverses the sign of the second amplitude?",
    "question": "Why can the Z gate solve this puzzle in fewer moves?",
    "options": [
        "It directly reverses the sign of the second amplitude.",
        "It changes the probabilities of measuring 0 and 1.",
        "It swaps the two amplitudes.",
    ],
    "correct_answer": "It directly reverses the sign of the second amplitude.",
    "learning_note": (
        "In Level 4, the shortest solution required three gates. "
        "The Z gate achieves the same transformation in one move. "
        "Choosing the right quantum gate can make quantum computations more efficient."
    ),
}

level_6 = {
    "level_number": 6,
    "level_title": "Explore Imaginary Amplitudes",
    "objective": "Transform state |+⟩ into state |+i⟩.",
    "initial_state": [1 / math.sqrt(2), 1 / math.sqrt(2)],
    "target_state": [1 / math.sqrt(2), 1j / math.sqrt(2)],
    "available_gates": ["I", "X", "H", "Z", "S"],
    "optimal_moves": 1,
    "hint": "Which gate multiplies the second amplitude by i?",
    "question": "Does multiplying the second amplitude by i change the probability of measuring 1?",
    "options": ["Yes, it increases.", "Yes, it decreases.", "No, it stays the same."],
    "correct_answer": "No, it stays the same.",
    "learning_note": (
        "The S gate transforms |+⟩ into |+i⟩ by multiplying the second amplitude by i. "
        "Its absolute value remains unchanged, so the probabilities of measuring 0 and 1 remain the same."
    ),
}

level_7 = {
    "level_number": 7,
    "level_title": "Combine Bit and Phase Flips",
    "objective": "Transform the initial state into the quantum state represented by [−0.8i, 0.6i].",
    "initial_state": [0.6, 0.8],
    "target_state": [-0.8j, 0.6j],
    "available_gates": ["I", "X", "H", "Z", "S", "Y"],
    "optimal_moves": 1,
    "hint": "Which gate swaps the amplitudes and multiplies them by imaginary factors?",
    "question": "What is the probability of measuring 0 after applying the Y gate to the initial state?",
    "options": ["36%", "50%", "64%"],
    "correct_answer": "64%",
    "learning_note": (
        "Like the X gate, the Y gate swaps the probabilities of measuring 0 and 1. "
        "After swapping the amplitudes, it multiplies the first amplitude by −i and the second by i. "
        "This combines a bit flip with a phase flip."
    ),
}

phase_45 = (1 + 1j) / math.sqrt(2)

level_8 = {
    "level_number": 8,
    "level_title": "Precise Phase Control",
    "objective": (
        "Transform state |0⟩ into the target state, "
        "with approximately an 85.4% probability of measuring 0."
    ),
    "initial_state": [1, 0],
    "target_state": [(1 + phase_45) / 2, (1 - phase_45) / 2],
    "available_gates": ["I", "X", "H", "Z", "S", "Y", "T"],
    "optimal_moves": 3,
    "hint": (
        "Create a superposition, change its phase, "
        "then try applying the first gate again."
    ),
    "question": "Why can applying the H gate after a phase change produce different probabilities?",
    "options": [
        "The phase affects how much the amplitudes add together or cancel each other.",
        "A phase change alters the total probability.",
        "The H gate always produces equal probabilities.",
    ],
    "correct_answer": "The phase affects how much the amplitudes add together or cancel each other.",
    "learning_note": (
        "The T gate changes the phase of the second amplitude "
        "without changing the probabilities of measuring 0 or 1. "
        "When H is applied afterwards, the phase difference affects "
        "how much the amplitudes add together or cancel each other. "
        "This can change the probabilities through **quantum interference**."
    ),
}

levels = [level_1, level_2, level_3, level_4, level_5, level_6, level_7, level_8]

gate_descriptions = {
    "I": "**I — Identity Gate:**  \n" "Leaves the qubit's state unchanged.",
    "X": "**X — Pauli-X Gate:**  \n"
    "Swaps the two amplitudes, changing |0⟩ to |1⟩ and vice versa.",
    "H": "**H — Hadamard Gate:**  \n"
    "Transforms |0⟩ or |1⟩ into a superposition "
    "with equal probabilities of measuring 0 or 1.",
    "Z": "**Z — Pauli-Z Gate:**  \n" "Reverses the sign of the second amplitude.",
    "S": "**S — Phase Gate:**  \n" "Multiplies the second amplitude by i. ",
    "Y": "**Y — Pauli-Y Gate:**  \n"
    "Swaps the amplitudes, then multiplies the first by −i and the second by i.",
    "T": "**T — 45° Phase Gate:**  \n"
    "Multiplies the second amplitude by $\\frac{1+i}{\\sqrt{2}}$.",
}

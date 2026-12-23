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
    "options": ["Always get 0", "Always get 1", "Get either 0 or 1 with equal probability"],
    "correct_answer": "Always get 1",

    "learning_note": (
        "The Pauli-X gate swaps the two amplitudes, transforming |0⟩ into |1⟩ and vice versa. "
        "When a qubit is in state |1⟩, measuring it gives 1 with certainty."
    )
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
    )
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
    "options": ["Apply the same gates in the same order.", "Apply the same gates in reverse order.",
                "Apply only the last gate again.", "Quantum gate sequences cannot be reversed."],
    "correct_answer": "Apply the same gates in reverse order.",

    "learning_note": (
        "Quantum gates are reversible. "
        "The X and H gates can each be undone by applying the same gate again. "
        "To reverse a sequence of gates, undo them in reverse order."
    )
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
        "They have different numbers of amplitudes."
    ],
    "correct_answer": "They have opposite signs for the second amplitude.",
    
    "learning_note": (
        "The states |+⟩ and |−⟩ have the same probabilities of measuring 0 and 1 "
        "but have opposite signs for the second amplitude. "
        "The signs affect how amplitudes add together or cancel each other "
        "when quantum gates are applied. This is called **quantum interference**."
    )
}

levels = [level_1, level_2, level_3, level_4]

gate_descriptions = {
    "I": "**I — Identity Gate:**  \n"
         "Leaves the qubit's state unchanged.",

    "X": "**X — Pauli-X Gate:**  \n"
         "Swaps the two amplitudes, changing |0⟩ to |1⟩ and vice versa.",

    "H": "**H — Hadamard Gate:**  \n"
         "Transforms |0⟩ or |1⟩ into a superposition "
         "with equal probabilities of measuring 0 or 1."
}

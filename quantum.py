import math

def calculate_probability(amplitude):
    return abs(amplitude) ** 2

def get_probabilities(state):
    p0 = calculate_probability(state[0])
    p1 = calculate_probability(state[1])
    return [p0, p1]

def is_valid_state(state):
    if len(state) != 2:
        return False
    p0, p1 = get_probabilities(state)
    return abs(p0 + p1 - 1) < 0.000001

def apply_x(state):
    new_state = [state[1], state[0]]
    return new_state

def apply_h(state):
    new_alpha = (state[0] + state[1]) / math.sqrt(2)
    new_beta = (state[0] - state[1]) / math.sqrt(2)
    return [new_alpha, new_beta]

def apply_i(state):
    new_state = [state[0], state[1]]
    return new_state

def are_states_equivalent(state, target_state):
    if not is_valid_state(state) or not is_valid_state(target_state):
        return False
    inner_product = target_state[0].conjugate() * state[0] + target_state[1].conjugate() * state[1]
    return abs(abs(inner_product) - 1) < 0.000001

gate_functions = {
    "I": apply_i,
    "X": apply_x,
    "H": apply_h
}

def apply_sequence(state, sequence):
    for gate in sequence:
        state = gate_functions[gate](state)
    return state

def get_state_name(state):
    named_states = {
        "|0⟩": [1, 0],
        "|1⟩": [0, 1],
        "|+⟩": [1 / math.sqrt(2), 1 / math.sqrt(2)],
        "|−⟩": [1 / math.sqrt(2), -1 / math.sqrt(2)]
    }

    for name, reference_state in named_states.items():
        if are_states_equivalent(state, reference_state):
            return name

    return "Other state"
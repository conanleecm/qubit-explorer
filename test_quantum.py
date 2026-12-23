from quantum import get_probabilities, is_valid_state, apply_x, apply_h, apply_i, are_states_equivalent, get_state_name

assert is_valid_state([1, 0])
assert is_valid_state([0.6j, 0.8])
assert not is_valid_state([])
assert not is_valid_state([1])
assert not is_valid_state([1, 0, 2])
assert not is_valid_state([0.5, 0.5])
assert apply_x([1, 0]) == [0, 1]
assert apply_x([0, 1]) == [1, 0]
assert apply_x(apply_x([0.6j, 0.8])) == [0.6j, 0.8]
assert abs(get_probabilities(apply_h([1, 0]))[0] - 0.5) < 0.000001
assert abs(get_probabilities(apply_h([1, 0]))[1] - 0.5) < 0.000001
assert is_valid_state(apply_h([0.6j, 0.8]))
assert abs(apply_h(apply_h([1, 0]))[0] - 1) < 0.000001
assert abs(apply_h(apply_h([1, 0]))[1] - 0) < 0.000001
assert is_valid_state(apply_h(apply_h([0.6j, 0.8])))
test_state = [1, 0]
assert apply_i(test_state) == test_state
assert apply_i(test_state) is not test_state
assert are_states_equivalent([0, 1], [0, 1])          
assert are_states_equivalent([0, -1], [0, 1])      
assert are_states_equivalent([0, 1j], [0, 1])      
assert not are_states_equivalent([1, 0], [0, 1])      
assert not are_states_equivalent([0.6, 0.8], [0.6, -0.8])
assert not are_states_equivalent([2, 0], [1, 0])      
assert not are_states_equivalent([1, 0], [2, 0])
assert get_state_name([1, 0]) == "|0⟩"
assert get_state_name([0, 1]) == "|1⟩"
assert get_state_name([-1, 0]) == "|0⟩"
assert get_state_name([0, 1j]) == "|1⟩"           
print("All tests passed")
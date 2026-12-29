import math
from quantum import (
    get_probabilities,
    is_valid_state,
    apply_x,
    apply_h,
    apply_i,
    apply_z,
    apply_y,
    apply_s,
    apply_t,
    are_states_equivalent,
    get_state_name,
    get_bloch_coordinates,
)

assert is_valid_state([1, 0])
assert is_valid_state([0.6j, 0.8])
assert not is_valid_state([])
assert not is_valid_state([1])
assert not is_valid_state([1, 0, 2])
assert not is_valid_state([0.5, 0.5])
assert not is_valid_state(5)
assert not is_valid_state(["hello", "world"])
assert not is_valid_state([1, "hello"])
assert not is_valid_state(["hello", 1])
assert not is_valid_state(None)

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

assert apply_z([0.6, 0.8]) == [0.6, -0.8]
assert apply_z(apply_z([0.6, 0.8])) == [0.6, 0.8]

assert (
    abs(get_probabilities(apply_z([0.6, 0.8]))[0] - get_probabilities([0.6, 0.8])[0])
    < 0.000001
)
assert (
    abs(get_probabilities(apply_z([0.6, 0.8]))[1] - get_probabilities([0.6, 0.8])[1])
    < 0.000001
)
assert apply_y([0.6, 0.8]) == [-0.8j, 0.6j]
assert apply_y(apply_y([0.6, 0.8])) == [0.6, 0.8]
assert is_valid_state(apply_y([0.6, 0.8]))

assert apply_s([0.6, 0.8]) == [0.6, 0.8j]
assert apply_s(apply_s([0.6, 0.8])) == apply_z([0.6, 0.8])
assert is_valid_state(apply_s([0.6, 0.8]))

assert apply_t([0, 1]) == [0, (1 + 1j) / math.sqrt(2)]
assert are_states_equivalent(apply_t(apply_t([0.6, 0.8])), apply_s([0.6, 0.8]))
assert is_valid_state(apply_t([0.6, 0.8]))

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
assert get_state_name(apply_s(apply_h([1, 0]))) == "|+i⟩"
assert get_state_name(apply_s(apply_h([0, 1]))) == "|−i⟩"
assert get_state_name(apply_t(apply_h([1, 0]))) == "Other state"


def assert_bloch_coordinates(state, expected_coordinates):
    (
        x,
        y,
        z,
    ) = get_bloch_coordinates(state)
    (
        expected_x,
        expected_y,
        expected_z,
    ) = expected_coordinates
    assert (
        abs(x - expected_x) < 0.000001
        and abs(y - expected_y) < 0.000001
        and abs(z - expected_z) < 0.000001
    )


assert_bloch_coordinates([1, 0], (0, 0, 1))
assert_bloch_coordinates([0, 1], (0, 0, -1))
assert_bloch_coordinates([1 / math.sqrt(2), 1 / math.sqrt(2)], (1, 0, 0))
assert_bloch_coordinates([1 / math.sqrt(2), -1 / math.sqrt(2)], (-1, 0, 0))
assert_bloch_coordinates([1 / math.sqrt(2), 1j / math.sqrt(2)], (0, 1, 0))
assert_bloch_coordinates([1 / math.sqrt(2), -1j / math.sqrt(2)], (0, -1, 0))
assert_bloch_coordinates([0.6j, 0.8j], get_bloch_coordinates([0.6, 0.8]))
x, y, z = get_bloch_coordinates([0.6, 0.8j])
assert abs(x**2 + y**2 + z**2 - 1) < 0.000001

print("All tests passed")

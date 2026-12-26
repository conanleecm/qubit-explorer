from itertools import product
from puzzles import level_1, level_2, level_3, level_4, levels
from quantum import apply_x, apply_h, are_states_equivalent, apply_sequence

assert are_states_equivalent(apply_x(level_1["initial_state"]), level_1["target_state"])
assert are_states_equivalent(apply_h(level_2["initial_state"]), level_2["target_state"])
assert are_states_equivalent(
    apply_x(apply_h(level_3["initial_state"])), level_3["target_state"]
)
assert are_states_equivalent(
    apply_sequence(level_4["initial_state"], ["H", "X", "H"]), level_4["target_state"]
)

for level in levels:
    for move_number in range(level["optimal_moves"]):
        for possible_sequence in product(level["available_gates"], repeat=move_number):
            assert not are_states_equivalent(
                apply_sequence(level["initial_state"], possible_sequence),
                level["target_state"],
            ), f"Level {level['level_number']}: Shorter solution found: {possible_sequence}"

for level in levels:
    solution_found = False
    for possible_sequence in product(
        level["available_gates"], repeat=level["optimal_moves"]
    ):
        if are_states_equivalent(
            apply_sequence(level["initial_state"], possible_sequence),
            level["target_state"],
        ):
            solution_found = True
            break
    assert (
        solution_found
    ), f"Level {level['level_number']}: No solution found in exactly {level['optimal_moves']} moves."
print("All puzzle tests passed!")

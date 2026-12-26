from quantum import get_probabilities, are_states_equivalent, gate_functions
from puzzles import levels
from formatting import format_state


def main():

    print("Welcome to Quantum Computing Lab!")

    game_running = True

    for level in levels:
        print(f"Level {level["level_number"]}: {level["level_title"]}")
        print(f"Objective: {level['objective']}")
        print(f"Available gates: {level['available_gates']}")
        print(f"Optimal moves: {level['optimal_moves']}")

        gate_history = []

        initial_state = level["initial_state"].copy()
        target_state = level["target_state"].copy()
        state = initial_state.copy()
        available_gates = level["available_gates"].copy()

        print(f"Initial quantum state: {format_state(initial_state)}")
        p0, p1 = get_probabilities(state)
        print(f"Probability of measuring 0: {p0:.1%}")
        print(f"Probability of measuring 1: {p1:.1%}")

        while True:

            gate = (
                input(
                    f"Choose a gate ({', '.join(available_gates)}, Q to Quit, R to Reset): "
                )
                .strip()
                .upper()
            )

            if gate not in gate_functions and gate not in ["Q", "R"]:
                print("Invalid gate.")
                continue

            if gate not in available_gates and gate not in ["Q", "R"]:
                print("Gate not available in this level.")
                continue

            if gate in available_gates:
                state = gate_functions[gate](state)

            elif gate == "Q":
                game_running = False
                print("Game ended.")
                break

            elif gate == "R":
                state = initial_state.copy()
                gate_history.clear()
                print(
                    "Puzzle reset. Initial quantum state restored and move history cleared."
                )
                continue

            if gate in available_gates:
                gate_history.append(gate)
                p0, p1 = get_probabilities(state)

                print(f"Updated quantum state: {format_state(state)}")
                print(f"Probability of measuring 0: {p0:.1%}")
                print(f"Probability of measuring 1: {p1:.1%}")
                print(f"Gate history: {gate_history}")
                print(f"Moves: {len(gate_history)}")

                if are_states_equivalent(state, target_state):
                    print("Puzzle completed!")
                    print(f"Total moves: {len(gate_history)}")

                    if len(gate_history) == level["optimal_moves"]:
                        print("Excellent! You found an optimal solution.")

                    else:
                        print("Puzzle solved! Can you find a shorter solution?")

                    break

        if not game_running:
            break

    if game_running:
        print(
            f"Congratulations! You have completed all {len(levels)} levels of Quantum Computing Lab!"
        )


if __name__ == "__main__":
    main()

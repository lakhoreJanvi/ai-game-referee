from state import GameState
from tools import validate_move, play_round

def print_rules():
    print(
        "Rock–Paper–Scissors–Plus\n"
        "Rules:\n"
        "1. Best of 3 rounds\n"
        "2. Moves: rock, paper, scissors, bomb\n"
        "3. Bomb beats all but can be used once\n"
        "4. Invalid move wastes the round\n"
    )

def main():
    state = GameState()
    print_rules()

    while not state.is_game_over():
        user_input = input(f"\nRound {state.round_number + 1} - Your move: ")

        validation = validate_move(user_input, state)

        if not validation["valid"]:
            print(f"Invalid input: {validation['reason']}")
            state.round_number += 1
            continue

        result = play_round(validation["move"], state)

        print(
            f"\nRound {result['round']}\n"
            f" You played: {result['user_move']}\n"
            f" Bot played: {result['bot_move']}\n"
            f" Winner: {result['winner']}"
        )

    print("\nGame Over!")
    print(f"Final Score — You: {state.user_score}, Bot: {state.bot_score}")

    if state.user_score > state.bot_score:
        print("🏆 You win!")
    elif state.bot_score > state.user_score:
        print("🤖 Bot wins!")
    else:
        print("🤝 It's a draw!")

if __name__ == "__main__":
    main()

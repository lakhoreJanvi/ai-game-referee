from google.adk.tools import FunctionTool
from state import GameState
from logic import VALID_MOVES, resolve_round, bot_choose_move

def validate_move(move: str, state: GameState) -> dict:
    """Validate whether the user's move is legal."""
    move = move.lower().strip()

    if move not in VALID_MOVES:
        return {"valid": False, "reason": "Invalid move"}

    if move == "bomb" and state.user_bomb_used:
        return {"valid": False, "reason": "Bomb already used"}

    return {"valid": True, "move": move}

def play_round(user_move: str, state: GameState) -> dict:
    """Play one round and update game state"""
    bot_move = bot_choose_move(state.bot_bomb_used)

    state.round_number += 1

    if user_move == "bomb":
        state.user_bomb_used = True
    if bot_move == "bomb":
        state.bot_bomb_used = True

    winner = resolve_round(user_move, bot_move)

    if winner == "user":
        state.user_score += 1
    elif winner == "bot":
        state.bot_score += 1

    round_result = {
        "round": state.round_number,
        "user_move": user_move,
        "bot_move": bot_move,
        "winner": winner,
    }

    state.history.append(round_result)
    return round_result

validate_move_tool = FunctionTool(validate_move)
play_round_tool = FunctionTool(play_round)

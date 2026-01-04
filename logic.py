import random

VALID_MOVES = {"rock", "paper", "scissors", "bomb"}

def bot_choose_move(bot_bomb_used: bool) -> str:
    moves = ["rock", "paper", "scissors"]
    if not bot_bomb_used:
        moves.append("bomb")
    return random.choice(moves)

def resolve_round(user_move: str, bot_move: str):
    if user_move == bot_move:
        return "draw"

    if user_move == "bomb" and bot_move != "bomb":
        return "user"
    
    if bot_move == "bomb" and user_move != "bomb":
        return "bot"

    win_map = {
        "rock": "scissors",
        "scissors": "paper",
        "paper": "rock",
    }

    if win_map[user_move] == bot_move:
        return "user"
    return "bot"

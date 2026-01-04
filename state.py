from dataclasses import dataclass, field

@dataclass
class GameState:
    round_number: int = 0
    user_score: int = 0
    bot_score: int = 0
    user_bomb_used: bool = False
    bot_bomb_used: bool = False
    history: list = field(default_factory=list)

    def is_game_over(self) -> bool:
        return self.round_number >= 3

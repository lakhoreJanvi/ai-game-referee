from google.adk.agents import LlmAgent
from tools import validate_move, play_round

game_agent = LlmAgent(
    name="game_referee",
    tools=[validate_move, play_round],
)

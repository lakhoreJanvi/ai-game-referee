## AI Game Referee – Rock Paper Scissors Plus

### State Model
The game state is maintained in a `GameState` dataclass, tracking rounds, scores,
bomb usage, and history. This ensures state persists across turns without relying
on prompt memory.

### Agent & Tool Design
A single ADK agent orchestrates the game. Explicit tools handle:
- Move validation
- Round resolution and state mutation

This cleanly separates intent understanding, game logic, and response generation.

### Tradeoffs
- CLI-based interaction for simplicity
- Single agent instead of multi-agent for clarity

### Improvements
With more time, I would:
- Add unit tests for game logic
- Improve natural language understanding
- Add structured outputs for UI integration

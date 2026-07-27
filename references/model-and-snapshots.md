# Model And Snapshot Rules

Use this reference for probability logic, recommendations, stats, and bad-day diagnosis.

## Model Layers

1. Main model computes team strength, probability, Edge, EV, confidence, and bet grade.
2. Recommendation safety gate may downgrade risky high-confidence bettable picks.
3. Adaptive engine is a future local correction layer and must remain gated.
4. DeepSeek supplies postgame attribution and learning notes, not direct recommendation control.

## Snapshot Integrity

- Pregame analysis is the model's historical truth.
- Keep the last valid pregame snapshot for statistics and learning.
- Do not overwrite a pregame recommendation after the game starts or finishes.
- In-game and postgame updates may update scores/result labels, not the original recommendation logic.

## Bad-Day Diagnosis

Do not conclude the whole model is broken from one or two dates. Split performance by:

- All analyzed games.
- Recommended teams.
- High confidence.
- Medium confidence.
- Bettable.
- Small watch.
- Avoid/low-confidence.
- Tracked picks.
- Safety-gate applied versus not applied.
- DeepSeek bias type.

Common interpretations:

- Avoid performs better than bettable: recommendation exit is too loose.
- High confidence equals or underperforms medium confidence: high-confidence criteria are too optimistic.
- Losses cluster in pitcher/home-away: adjust safety gate before main weights.
- Locked old snapshots still show old classifications: expected; do not rewrite them.

## Safety-Gate Pattern

Safety gate should:

- Target high-confidence + bettable picks first.
- Downgrade to medium + small-watch when risk is thin or contradictory.
- Record flags in payload and reason text.
- Avoid changing `pick_probability`.

Prefer conservative downgrade rules before touching `model_config.py`.

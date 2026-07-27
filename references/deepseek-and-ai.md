# DeepSeek And AI Learning

Use this reference when changing AI learning, DeepSeek API settings, token usage, or adaptive-engine behavior.

## Current Separation

- DeepSeek observes, attributes failures, records bias labels, and counts tokens.
- DeepSeek does not directly change win probability, confidence, bet grade, or recommended team.
- Adaptive/local correction must remain sample-gated and rollback-safe.

## Learning Modes

- `observe`: write postgame attribution and token usage only.
- `shadow`: compare AI suggestions in the background without frontend changes.
- `assist`: reserved for future small corrections after gates pass.
- `semi_auto`: reserved for future AI-generated correction plans with backtest and review.
- `off`: stop DeepSeek learning/API analysis.

High-risk modes must be blocked if adaptive sample gates are incomplete.

## Queue Rules

- Queue only completed games with final scores.
- Prefer small batches to avoid site slowdown and token spikes.
- Track status: queued, done, failed.
- Failed API timeouts with zero tokens are infrastructure failures, not model misses.

## Token Accounting

Track per case:

- model name.
- case type.
- input tokens.
- output tokens.
- total tokens.
- estimated cost.
- status/result.
- failure reason or parsed JSON.

Summaries should separate light and focus models, then provide totals.

## AI Expansion Guidance

- Local calibration should come before adding more LLM providers.
- Gemini/Search-style grounding is useful for live news, injuries, weather, and late lineup changes.
- DeepSeek can reason over supplied data, but should not be treated as a reliable live data source by itself.

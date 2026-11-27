# Luxury Escapes AI search visibility report

Interactive visibility benchmark comparing how Gemini 3.8 Flash and Gemini 4 Hydrogen retrieve, cite, and recommend Luxury Escapes and travel competitors across 50 Australian overseas honeymoon planning conversations (395 user turns) with Google Search grounding enabled.

## Files

- `luxury_escapes_ai_visibility.html`: Standalone interactive report with a model switcher between Gemini 3.8 Flash (537 search queries) and Gemini 4 Hydrogen (3,004 search queries).
- `index.html`: Redirect to `luxury_escapes_ai_visibility.html`.
- `data/honeymoon_trip_planner_traces.json`: Full raw multi-turn conversation logs and Google Search grounding traces for Gemini 3.8 Flash (`gemini-3.8-flash`).
- `data/honeymoon_hydrogen_trip_planner_traces.json`: Full raw multi-turn conversation logs and Google Search grounding traces for Gemini 4 Hydrogen (`gemini-4-hydrogen`), replaying the exact 395 user prompts.
- `data/personas/`: 50 Australian overseas honeymooner persona definitions (ages 25 to 45) and panel manifest.

## Viewing locally

Open `luxury_escapes_ai_visibility.html` directly in any modern browser.

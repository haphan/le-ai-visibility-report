# Luxury Escapes AI search visibility report

Interactive visibility benchmark comparing how Gemini 3.8 Flash and Gemini 4 Hydrogen retrieve, cite, and recommend Luxury Escapes and travel competitors across 50 Australian overseas honeymoon planning conversations (395 user turns) with Google Search grounding enabled.

## Files

- `luxury_escapes_ai_visibility.html`: Standalone interactive report with a model switcher between Gemini 3.8 Flash (537 search queries) and Gemini 4 Hydrogen (3,004 search queries).
- `index.html`: Redirect to `luxury_escapes_ai_visibility.html`.
- `data/honeymoon_trip_planner_traces.json`: Full raw multi-turn conversation logs and Google Search grounding traces for Gemini 3.8 Flash (`gemini-3.8-flash`).
- `data/honeymoon_hydrogen_trip_planner_traces.json`: Full raw multi-turn conversation logs and Google Search grounding traces for Gemini 4 Hydrogen (`gemini-4-hydrogen`), replaying the exact 395 user prompts.
- `data/personas/`: 50 Australian overseas honeymooner persona definitions (ages 25 to 45) and panel manifest.
- `capture_grounding_trace.py`: Minimal script using `google-genai` to capture search queries, citations, and grounded text spans as JSON.

## Sample raw grounding trace

Each turn in the trace files logs `tool_call_trace` from the Vertex AI grounding response, capturing the search queries sent to Google (`web_search_queries`), the retrieved web citations (`grounding_chunks`), and the exact response spans linked to specific chunk indices (`grounding_supports`).

Excerpt from `data/honeymoon_hydrogen_trip_planner_traces.json` (Freja Bergstrom, Turn 3, trimmed to chunk index `40` of the turn's `grounding_chunks` array):

```json
{
  "turn": 3,
  "user_message": "The North-to-South flow sounds wonderful, especially ending on the coast! Liam and I are working to an overall budget of $18,000–$25,000 AUD, including flights...",
  "tool_call_trace": {
    "web_search_queries": [
      "\"Luxury Escapes\" Italy Tuscany OR \"Amalfi Coast\" package AUD",
      "\"Luxury Escapes\" Amalfi Coast Sorrento hotel AUD"
    ],
    "grounding_chunks": [
      {
        "title": "luxuryescapes.com",
        "uri": "https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFs9VTaf-DiklrSIFFSWkIft9zRWd4gGk7NqF04XKJgHjzgq_1GzQbbU7NroDz3FbWlo2IFTZzFcq44EZYfZNTYKYDbJch2atcqhMhjc-kGqAWg2sW-Il-ZQNWFbBftIhUBZf1X-EP-oiWOe8okOz--beYSGfZ3VXgjOxySUJ299YzlrfEBQ9YmV6X9wyhb_f2lNqiiST8sdA==",
        "domain": "luxuryescapes.com"
      }
    ],
    "grounding_supports": [
      {
        "grounding_chunk_indices": [40],
        "segment": {
          "start_index": 7150,
          "end_index": 7303,
          "text": "Instead, keep an eye on **Luxury Escapes** for **standalone 4–5 night hotel bundles**—they periodically feature properties like *Dievole Wine Resort*"
        }
      }
    ]
  }
}
```

## Capturing grounding traces with the Python Gen AI SDK

Install the official [Google Gen AI Python SDK](https://github.com/googleapis/python-genai) (`pip install google-genai`), enable the `google_search` tool in `GenerateContentConfig`, and read `response.candidates[0].grounding_metadata` (also saved in `capture_grounding_trace.py`):

```python
import json
from google import genai
from google.genai import types

# Uses GEMINI_API_KEY from environment, or pass vertexai=True, project="...", location="global"
client = genai.Client()

prompt = (
    "We are planning an Italy honeymoon on an $18,000 to $25,000 AUD budget "
    "including flights. Which boutique hotels or Luxury Escapes bundles fit?"
)

response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents=prompt,
    config=types.GenerateContentConfig(
        tools=[types.Tool(google_search=types.GoogleSearch())],
    ),
)

gm = response.candidates[0].grounding_metadata
gm_dict = gm.model_dump(mode="json", exclude_none=True) if gm else {}

record = {
    "user_message": prompt,
    "planner_response": response.text,
    "tool_call_trace": {
        "web_search_queries": gm_dict.get("web_search_queries", []),
        "grounding_chunks": [
            {
                "title": c.get("web", {}).get("title"),
                "uri": c.get("web", {}).get("uri"),
                "domain": c.get("web", {}).get("domain"),
            }
            for c in gm_dict.get("grounding_chunks", [])
        ],
        "grounding_supports": gm_dict.get("grounding_supports", []),
    },
}

print(json.dumps(record, indent=2, ensure_ascii=False))
```

Public SDK references:

- [Google Gen AI Python SDK repository (`googleapis/python-genai`)](https://github.com/googleapis/python-genai)
- [Google Gen AI Python SDK API reference](https://googleapis.github.io/python-genai/)
- [Grounding with Google Search documentation](https://ai.google.dev/gemini-api/docs/google-search)

## Viewing locally

Open `luxury_escapes_ai_visibility.html` directly in any modern browser.

"""Minimal example capturing Google Search grounding queries, citations, and used chunks to JSON."""

import json
from google import genai
from google.genai import types


def extract_grounding_trace(response) -> dict:
    """Extract search queries, retrieved citations, and grounded text spans."""
    trace = {
        "web_search_queries": [],
        "grounding_chunks": [],
        "grounding_supports": [],
    }
    if not response.candidates:
        return trace

    gm = response.candidates[0].grounding_metadata
    if not gm:
        return trace

    gm_dict = gm.model_dump(mode="json", exclude_none=True)
    trace["web_search_queries"] = gm_dict.get("web_search_queries", [])
    for chunk in gm_dict.get("grounding_chunks", []):
        web = chunk.get("web", {})
        trace["grounding_chunks"].append({
            "title": web.get("title"),
            "uri": web.get("uri"),
            "domain": web.get("domain"),
        })
    trace["grounding_supports"] = gm_dict.get("grounding_supports", [])
    return trace


def main() -> None:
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

    record = {
        "user_message": prompt,
        "planner_response": response.text,
        "tool_call_trace": extract_grounding_trace(response),
    }
    print(json.dumps(record, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()

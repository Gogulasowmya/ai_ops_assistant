import json

def call_llm(system_prompt, user_prompt):
    """
    Dummy LLM response so your project runs without API errors.
    This simulates an LLM output.
    """

    if "Planner" in system_prompt or "planner" in system_prompt:
        return json.dumps({
            "steps": [
                {"tool": "github", "input": "AI"},
                {"tool": "weather", "input": "Delhi"}
            ]
        })

    if "Verifier" in system_prompt or "verifier" in system_prompt:
        return f"Final verified output:\n{user_prompt}"

    return "{}"


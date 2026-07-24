import json

class ParserError(Exception):
    pass
def parse_response(response: str) -> dict:
    """
    Parse the LLM JSON response.
    """

    # Remove markdown code fences if present
    response = response.replace("```json", "")
    response = response.replace("```", "")
    response = response.strip()

    # Find first JSON object
    start = response.find("{")
    end = response.rfind("}")

    if start == -1 or end == -1:
        raise ParserError("No JSON object found.")

    response = response[start:end + 1]

    try:
        data = json.loads(response)

    except json.JSONDecodeError as e:
        raise ParserError(
            f"Invalid JSON received from LLM: {e}"
        )

    if not isinstance(data, dict):
        raise ParserError("LLM response must be a JSON object.")

    if "tool" not in data:
        raise ParserError("Missing required field: tool")

    if "action" not in data:
        raise ParserError("Missing required field: action")

    return data
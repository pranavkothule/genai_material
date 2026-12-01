import json
def format_response(response):
    """
    Input format --> ```json{}``` or {}
    output format --> {}

    Args:
        response (_type_): _description_
    """
    if response.startswith("```json"):
        response = response[7:-3]
    elif response.startswith("```"):
        response = response[3:-3]

    try:
        return json.loads(response)
    except json.JSONDecodeError:
        return {"error": "Invalid JSON format in the response."}
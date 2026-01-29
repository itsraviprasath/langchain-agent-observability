from llm_guard import scan_prompt, scan_output
from app.guard import input_scanners, output_scanners
from app.agent import run_agent


def _extract_scan_result(scan_return):
    """
    Strict, fail-closed extractor for llm-guard results.
    If ANY scanner fails → block.
    """

    is_valid = True
    sanitized_text = None

    # Normalize to iterable
    items = scan_return if isinstance(scan_return, (list, tuple)) else [scan_return]

    for item in items:
        # ScanResult objects
        if hasattr(item, "is_valid"):
            if item.is_valid is False:
                is_valid = False

        # Sanitized text (string)
        if isinstance(item, str):
            sanitized_text = item

    return is_valid, sanitized_text


def run_agent_guarded(query: str) -> str:
    # ===============================
    #Input validation (FAIL-CLOSED)
    # ===============================
    input_scan = scan_prompt(
        scanners=input_scanners,
        prompt=query
    )

    input_is_valid, sanitized_prompt = _extract_scan_result(input_scan)

    if not input_is_valid:
        return "Input blocked by safety policy."

    safe_prompt = sanitized_prompt or query

    # ===============================
    #Run agent
    # ===============================
    response = run_agent(safe_prompt)

    # ===============================
    #Output validation
    # ===============================
    output_scan = scan_output(
        scanners=output_scanners,
        prompt=safe_prompt,
        output=response
    )

    output_is_valid, sanitized_response = _extract_scan_result(output_scan)

    if not output_is_valid:
        return "Output blocked due to unsafe content."

    return sanitized_response or response

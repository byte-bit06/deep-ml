def prepare_eval_input(tokens: list, mode: str, reserved_output: int) -> list:
    """
    Truncate a token list to fit the context window of the given reasoning mode.
    """
    
    context_windows = {
        "non-think": 8192,
        "high": 131072,
        "max": 393216
    }

    context = context_windows[mode]

    length = context - reserved_output

    if length <= 0:
        return []

    if len(tokens) > length:
        return tokens[len(tokens)-length:]

    else:
        return tokens

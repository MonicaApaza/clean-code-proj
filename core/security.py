import re

MAX_FILE_SIZE_BYTES = 25_000  # 25 KB

INJECTION_PATTERNS = [
    r"ignore (all |previous )?instructions",
    r"you are now",
    r"forget everything",
    r"system prompt",
    r"jailbreak",
]


def validate_and_sanitize(code: str) -> str:
    if len(code.encode("utf-8")) > MAX_FILE_SIZE_BYTES:
        raise ValueError("File too large (max 25 KB)")

    for pattern in INJECTION_PATTERNS:
        if re.search(pattern, code, re.IGNORECASE):
            raise ValueError(f"Suspicious content detected: '{pattern}'")

    # Escape keys to avoid conflicts with f-strings in the prompt
    return code.strip()

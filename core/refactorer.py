from groq import Groq
from .prompt import SYSTEM_PROMPT, build_prompt
from .security import validate_and_sanitize


def refactor_code(raw_code: str, output_path: str | None = None) -> str:
    clean_code = validate_and_sanitize(raw_code)

    client = Groq()  # read GROQ_API_KEY

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": build_prompt(clean_code)},
        ],
        temperature=0.2,  # low = deterministic output, high = more creative
    )

    result = response.choices[0].message.content or ""

    if output_path:
        with open(output_path, "w") as f:
            f.write(result)

    return result

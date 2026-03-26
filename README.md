# Clean Code Bot

CLI tool that refactors dirty Python code using AI. It applies SOLID principles, fixes naming, removes code smells, and generates docstrings — all via a chain-of-thought reasoning process powered by Groq.

## Requirements

- Python 3.10+
- A [Groq API key](https://console.groq.com)

## Setup

```bash
# Create and activate virtual environment
python -m venv .venv
.venv\Scripts\Activate.ps1        # PowerShell
# or
source .venv/Scripts/activate      # bash

# Install dependencies
pip install -r requirements.txt
```

Set your API key in the terminal before running:

```powershell
$env:GROQ_API_KEY = "gsk_..."
```

## Usage

```bash
python run.py <input_file> [OPTIONS]
```

| Option | Description |
|---|---|
| `--output`, `-o` | Save the refactored result to a file |
| `--show-analysis` | Print the full chain-of-thought reasoning |

**Examples:**

```bash
# Print refactored code to terminal
python run.py examples/dirty_example.py

# Save result to a markdown file
python run.py examples/dirty_example.py --output result.md

# Show full CoT analysis
python run.py examples/dirty_example.py --show-analysis
```

## Running tests

```bash
python -m pytest tests/ -v
```

## Project structure

```
clean-code-proj/
├── core/
│   ├── main.py          # CLI entry point (Click)
│   ├── refactorer.py    # Orchestrates validation → prompt → Groq API
│   ├── prompt.py        # System prompt and CoT template
│   └── security.py      # Input validation and injection detection
├── examples/
│   └── dirty_example.py # Sample file with intentional code smells
├── tests/               # pytest test suite
├── run.py               # Top-level runner
└── requirements.txt
```

## How it works

1. **Validate** — input is checked for size (max 25 KB) and prompt injection patterns
2. **Prompt** — code is wrapped in a chain-of-thought template that guides the model through analysis, refactoring plan, and final output
3. **Refactor** — sent to `llama-3.3-70b-versatile` via Groq at low temperature for deterministic output

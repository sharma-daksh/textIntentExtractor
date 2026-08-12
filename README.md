# No-LLM OS Command NLP

A pure-Python, rule-based NLP pipeline for converting noisy speech-to-text into structured OS commands.

No LLM, API key, training dataset, or internet connection is required.

## Pipeline

raw text
  -> normalization
  -> filler/noise removal
  -> common speech-to-text normalization
  -> intent detection
  -> entity extraction
  -> structured command

## Supported intents

- create_folder
- create_file
- delete
- move
- copy
- rename
- open_application
- close_application
- open_url
- search
- list_directory
- unknown

## Install

Python 3.10+ is recommended.

```bash
python -m pip install -r requirements.txt
```

There are currently no third-party dependencies. The file is kept so the project can grow later.

## Run

```bash
python app.py
```

Example:

Input:
```text
create a ughhh folder named final in which there wilol be a file named main all inside downloads
```

Output:
```json
{
  "intent": "create_folder",
  "confidence": 0.96,
  "command": "Create a folder named final inside Downloads containing a file named main.",
  "location": "Downloads",
  "target": "final",
  "destination": null,
  "new_name": null,
  "items": ["main"],
  "requires_confirmation": false,
  "ambiguous": false,
  "ambiguity_reason": null
}
```

## Important limitation

This is intentionally a deterministic NLP system, not a general language model.

It works best when commands belong to the supported OS command vocabulary. Add patterns to `src/intents.py` and normalization rules to `src/normalizer.py` as your project grows.

The parser never executes an OS command. Use its structured output as input to a separate, permission-checked executor.

## Architecture

```text
Speech-to-text
      |
      v
Normalizer
      |
      v
Intent detector
      |
      v
Entity extractor
      |
      v
CommandResult
      |
      v
Validated OS executor
```

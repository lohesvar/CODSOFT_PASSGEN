# CodSoft Task 3 — Password Generator

A command-line password generator using Python's `secrets` module for security-conscious random generation.

## Features
- User chooses the password length.
- Optional uppercase letters, digits and symbols.
- Always includes at least one character from each selected type.
- Uses `secrets` rather than the predictable `random` module.
- Validates input and selected character-type requirements.

## Requirements
- Python 3.8 or later
- No external packages

## Run
```bash
python main.py
```

**Security note:** Use a trusted password manager to store generated passwords. Never commit real passwords or secrets to GitHub.

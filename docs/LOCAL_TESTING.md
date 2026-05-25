# Local Testing

This repository includes a minimal smoke test suite and local run instructions.

## Setup

1. Create and activate a Python virtual environment:
   ```bash
   python -m venv .venv
   .venv\Scripts\activate
   ```
   (macOS/Linux: `source .venv/bin/activate`)

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   pip install pytest
   ```

## Run the application

```bash
python main.py
```

Open the app at:

```bash
http://127.0.0.1:5000
```

## Run smoke tests

```bash
pytest tests/ -q
```

## Notes

- The smoke tests validate importability of the Flask app and the presence of key repo artifacts.
- This repository is intentionally kept minimal for onboarding and intake validation.

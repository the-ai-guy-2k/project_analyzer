# Project Onboarding Analyzer

A local Flask web application designed for DevOps and infrastructure professionals. Quickly understand new projects by pasting common artifacts (README, requirements.txt, package.json, Dockerfile, CI/CD config, etc.) and generating a structured onboarding report with stack detection, run commands, and risk assessment.

## What It Does

- **Artifact Intake**: Paste project files (README, requirements.txt, package.json, Dockerfile, docker-compose, CI/CD configs, etc.)
- **Rule-Based Analysis**: Automatically detects tech stack (Flask, Django, FastAPI, React, Express, Docker, GitHub Actions, Jenkins, etc.)
- **Onboarding Reports**: Generates practical reports with:
  - Detected tech stack
  - Important files
  - Likely run commands
  - Dependency notes
  - Environment setup guidance
  - Docker/containerization notes
  - CI/CD pipeline hints
  - Risks and missing information
  - First checks for new team members
  - Team questions to ask
  - Personal notes storage

## Tech Stack

- **Backend**: Python, Flask
- **Database**: SQLite
- **Frontend**: HTML5, CSS (clean dark developer theme)
- **Deployment**: Docker ready (local testing for now)

## Local Run Instructions

### Prerequisites
- Python 3.8+
- pip

### Steps

1. **Create and activate virtual environment**:
   ```bash
   python -m venv .venv
   .venv\Scripts\activate
   ```
   (On macOS/Linux: `source .venv/bin/activate`)

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the app**:
   ```bash
   python main.py
   ```

4. **Open in browser**:
   ```
   http://127.0.0.1:5000
   ```

5. **To deactivate virtual environment**:
   ```bash
   deactivate
   ```

## Features

### Dashboard (`/`)
- Search existing analyses
- Quick project overview
- Navigation to create new analysis or view existing reports

### New Analysis (`/new`)
- Form to paste project artifacts:
  - Project name
  - README / documentation
  - requirements.txt
  - package.json
  - Dockerfile
  - docker-compose.yml
  - CI/CD configuration
  - Folder structure
  - Handoff notes
  - Personal notes
- Rule-based parsing engine
- Automatic report generation

### Analysis Report (`/analysis/<id>`)
- Project summary with detected stack
- Important files identified
- Suggested startup commands
- Dependency management notes
- Environment configuration guidance
- Docker containerization notes
- CI/CD pipeline insights
- Risk assessment
- Missing information flags
- First checks for new team members
- Team discussion questions
- Personal notes view
- Original artifact archive

## Database

SQLite database (`onboarding.db`) with `analyses` table containing:
- Project metadata (name, timestamps)
- Input artifacts (README, requirements, configs, etc.)
- Analysis results (stack, commands, notes, etc.)
- User notes (handoff, personal, team questions)

**Auto-initialized** on first run.

## Docker (Future Enhancement)

Currently blocked due to Docker Desktop availability. Once available:

```bash
docker build -t project-onboarding-analyzer .
docker run -p 5000:5000 project-onboarding-analyzer
```

## Portfolio Purpose

## Configuration and Testing

### Configuration

- Use `config.example.json` and `.env.example` as templates for local configuration.
- Do not commit real secrets or credentials to the repository. Keep sensitive values in environment variables or secret management systems.

### Testing

- A minimal smoke test suite exists in the `tests/` directory. Run it with:

```bash
pip install -r requirements.txt
pip install pytest
pytest tests/ -q
```

- The smoke tests validate that the Flask app is importable and that key repository artifacts exist.

### Local Validation

- To check Python syntax quickly:

```bash
python -m py_compile main.py
```

These additions support baseline repository standards and onboarding validation.

Demonstrates:
- Flask web application architecture
- SQLite database design and queries
- Rule-based parsing and analysis logic
- Responsive HTML/CSS UI with dark theme
- RESTful routing patterns
- Form handling and data persistence
- Containerization readiness (Dockerfile included)
- Clean, maintainable Python code
- DevOps-focused tooling design

## MVP Scope

**In scope**:
- Local Flask app with rule-based analysis
- SQLite persistence
- Web UI for input and reporting
- Tech stack detection
- Run command suggestions
- CI/CD notes and Docker guidance

**Out of scope** (future enhancements):
- User authentication
- OpenAI integration for advanced analysis
- GitHub repository import
- Kubernetes support
- Cloud deployment
- Commercial hosting

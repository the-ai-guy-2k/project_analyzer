# Repository Guidance

## Purpose

This repo is a local onboarding analyzer for DevOps intake workflows.

## Branching

- Use feature branches for approved modernization work.
- Preserve `main` as the baseline source branch.
- Do not merge without review and validation.

## Configuration

- Use `config.example.json` as a baseline configuration sample.
- Use `.env.example` for environment variable guidance.
- Do not commit real credentials or secret values.

## Testing

- Run smoke tests with `pytest tests/ -q`.
- Keep tests minimal until the next layer of modernization is approved.

## Documentation

- Document local testing and repository guidance in `docs/`.
- Keep operational docs updated as the repo matures.

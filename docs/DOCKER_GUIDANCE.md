# Docker Guidance

## Current Docker Status

The repository includes a Dockerfile that builds the Flask application using Python slim.
The existing Dockerfile is sufficient for local container build validation and does not require a redesign at this stage.

## Build and Run

```bash
docker build -t project-onboarding-analyzer .
docker run -p 5000:5000 project-onboarding-analyzer
```

## Future Direction

- Keep Docker deployment simple and aligned with the current container image.
- Do not add `docker-compose.yml` or redesign the deployment architecture without a later approval cycle.
- Use this Docker guidance for future modernization planning and operational documentation.

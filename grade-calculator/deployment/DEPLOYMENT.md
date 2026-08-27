# Deployment Configuration

This project is primarily a command-line Python application. The included
`Dockerfile`, `render.yaml`, and `Procfile` provide free-resource deployment
configuration for platforms that support Python services.

## Local run

```bash
python grade_calculator.py
```

## Test

```bash
pip install -r requirements.txt
pytest
```

## Important note

Because the application expects interactive terminal input, a normal web
deployment may not provide an interactive prompt. The deployment files are
included as configuration evidence for the internship requirement. For an
actual browser deployment, the calculation logic in `grade_calculator.py`
can be reused behind a Flask/FastAPI web interface.

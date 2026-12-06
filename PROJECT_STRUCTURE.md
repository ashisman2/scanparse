# Project structure

```text
.
├── .dockerignore
├── .gitignore
├── .github/workflows/ci.yml
├── CHANGELOG.md
├── Dockerfile
├── LICENSE
├── README.md
├── SECURITY.md
├── PROJECT_STRUCTURE.md
├── docs/
│   ├── CONTRIBUTING.md
│   ├── api.md
│   ├── architecture.md
│   └── security.md
├── examples/
│   ├── api_client.py
│   └── basic.py
├── pyproject.toml
├── scanparse/
│   ├── __init__.py
│   ├── __main__.py
│   ├── api.py
│   ├── app.py
│   ├── backends/
│   │   ├── __init__.py
│   │   └── base.py
│   ├── cli.py
│   ├── config.py
│   ├── document.py
│   ├── ingest.py
│   ├── lang.py
│   ├── parsers.py
│   ├── preprocessing.py
│   └── security.py
└── tests/
    ├── benchmark/
    ├── test_public_api.py
    └── test_scanparse.py
```

The default installation is local and CPU-friendly. `surya`, `vlm`, `ui`, `api`, and `docx` are optional extras so downstream users install only what they need.

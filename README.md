# Production-Ready AI Project Template

A comprehensive, scalable, and modern template for building AI and LLM-powered applications.

## 🚀 Features

- **FastAPI Backend**: High-performance asynchronous API.
- **Pydantic V2**: Robust data validation and structured outputs.
- **Modern Tooling**: `uv` for dependency management, `ruff` for linting, `mypy` for typing.
- **CI/CD**: GitHub Actions for automated testing and linting.
- **Project Structure**: Clear separation of concerns (Core, Data, Models, Utils).
- **Environment Management**: Easy configuration with `pydantic-settings` and `.env`.

## 📂 Project Structure

```text
├── .github/            # GitHub Actions and templates
├── configs/            # Configuration files (YAML/Hydra)
├── data/               # Local data storage (raw/processed)
├── src/                # Main source code
│   ├── app/            # Entry points (FastAPI, CLI)
│   ├── core/           # Business logic, agents, chains
│   ├── data/           # Data ingestion and processing
│   ├── models/         # Pydantic schemas
│   └── utils/          # Shared utilities (logging, etc.)
├── tests/              # Unit and integration tests
├── .env.example        # Template for environment variables
├── pyproject.toml      # Project dependencies and tool config
└── ruff.toml           # Linting rules
```

## 🛠️ Getting Started

### 1. Installation

We recommend using [`uv`](https://github.com/astral-sh/uv) for the fastest experience:

```bash
# Create virtual environment and install dependencies
uv venv
uv pip install -e ".[dev]"
```

Alternatively, using `pip`:

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -e ".[dev]"
```

### 2. Configuration

Copy the example environment file and fill in your keys:

```bash
cp .env.example .env
```

### 3. Running the App

```bash
uvicorn src.app.main:app --reload
```

## 🧪 Testing & Quality

### Linting & Formatting
```bash
ruff check .
ruff format .
```

### Type Checking
```bash
mypy .
```

### Running Tests
```bash
pytest
```

## 📄 License

MIT

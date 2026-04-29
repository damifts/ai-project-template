# ai-project-template

Ready-to-use template for **AI** projects (training, inference, research, scripts with PyTorch/Transformers).
Clean structure, zero legacy, optimised Ruff, Pylance strict.

---

## 🧱 Structure

```
ai-starter/
├── pyproject.toml
├── .vscode/
│   └── settings.json
├── src/
│   └── ai_project/
│       ├── __init__.py
│       ├── main.py
│       ├── config.py
│       ├── data.py
│       ├── model.py
│       ├── train.py
│       └── utils.py
├── tests/
│   ├── __init__.py
│   └── test_data.py
├── notebooks/
│   └── exploration.ipynb
├── data/
│   ├── raw/.gitkeep
│   └── processed/.gitkeep
├── models/.gitkeep
├── .gitignore
└── README.md
```

---

## 🚀 Quick start

1. Create a virtual environment with Python 3.12+:
   ```bash
   python3.12 -m venv .venv && source .venv/bin/activate   # Linux/macOS
   # or .venv\Scripts\activate on Windows
   ```
2. Install in development mode:
   ```bash
   pip install -e ".[dev]"
   ```
3. Verify Ruff and tests:
   ```bash
   ruff check .
   ruff format --check .
   pytest
   ```
4. Run the main script:
   ```bash
   python -m ai_project.main
   ```

---

## Why this template works

- **No `setup.py`, `setup.cfg`** – only `pyproject.toml`.
- **Ruff** configured with strict but sensible rules (includes `B`, `SIM`, `UP`).
- **Pylance strict** enabled via `.vscode/settings.json` (rigorous type checking).
- **Modular structure**: `config`, `data`, `model`, `train` separated. Swap them without breaking everything.
- **Zero bloat**: no Makefile, Docker, or pre-set CI/CD (add if needed). Minimal boilerplate.
- **AI/ML-ready**: `data/`, `models/` folders ready, sensible logging, model saving.
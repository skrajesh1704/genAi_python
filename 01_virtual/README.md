# 01_virtual — Python Virtual Environments

## Why Use a Virtual Environment?
- Keeps each project's dependencies isolated so package versions never conflict across projects.
- Avoids polluting the global Python installation.
- Note: The `.venv/` folder is listed in `.gitignore` and should **not** be committed to Git—only `requirements.txt` is tracked.

## Common Commands

```bash
# Create a virtual environment
python3 -m venv .venv

# Activate (Linux / macOS)
source .venv/bin/activate

# Install dependencies from requirements.txt
pip install -r requirements.txt

# Save installed packages to requirements.txt
pip freeze > requirements.txt
```

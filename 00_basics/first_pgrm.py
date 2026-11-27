# ==========================================
# 00_basics - Introduction to Python
# ==========================================

"""
1. What is Python?
------------------
- A high-level, interpreted, general-purpose programming language.
- Created by Guido van Rossum and first released in 1991.
- Designed for readability: uses clean, English-like syntax and
  indentation (spaces) instead of curly braces { }.
- Dynamically typed: you do not need to declare variable types manually.

2. Python Versions:
-------------------
- Python 2 (2.x): Legacy version; reached End of Life (EOL) in January 2020.
- Python 3 (3.x): The current, actively maintained standard (e.g., 3.10, 3.12, 3.14).
  Always use Python 3 for new projects.

3. Common Uses of Python:
-------------------------
- Generative AI, Machine Learning & Data Science (PyTorch, TensorFlow, pandas)
- Web & Backend Development (Django, Flask, FastAPI)
- Automation & Scripting (file handling, bots, task automation)
- Testing, DevOps & Cloud tooling
"""

# 4. Your First Python Program
# 'import sys' loads Python's built-in system module.
import sys

# 'print()' outputs text to the terminal.
print("Hello World")

# Check which Python version and executable are running this file
print("Python Version:", sys.version.split()[0])
print("Python Executable:", sys.executable)

def test_requirements_exists():
import os
import sys

# Ensure repository root is on sys.path so tests can import `main`
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

from main import app


def test_import_main_app():
    assert app is not None
    assert app.name == "main"


def test_readme_exists():
    assert os.path.exists("README.md")


def test_requirements_exists():
    assert os.path.exists("requirements.txt")

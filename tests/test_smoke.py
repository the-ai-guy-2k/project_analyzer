import os

from main import app


def test_import_main_app():
    assert app is not None
    assert app.name == "__main__" or app.name == "main"


def test_readme_exists():
    assert os.path.exists("README.md")


def test_requirements_exists():
    assert os.path.exists("requirements.txt")

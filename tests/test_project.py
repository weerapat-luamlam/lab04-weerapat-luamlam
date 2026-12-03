import re
import subprocess
from pathlib import Path
from dotenv import dotenv_values


def test_gitignore_ignores_env_and_venv():
    for path in [".env", ".venv/"]:
        result = subprocess.run(
            ["git", "check-ignore", "-q", path]
        )
        assert result.returncode == 0


def test_env_example_has_all_names_and_no_secret():
    values = dotenv_values(".env.example")

    required = {
        "APP_NAME",
        "API_KEY",
        "MAX_WORDS",
        "STUDENT_ID"
    }

    assert required.issubset(values.keys())
    assert "tk-demo-" not in Path(
        ".env.example"
    ).read_text(encoding="utf-8")


def test_requirements_are_pinned():
    lines = Path("requirements.txt").read_text(
        encoding="utf-8-sig"
    ).splitlines()

    packages = [
        line.strip() for line in lines
        if line.strip() and not line.startswith("#")
    ]

    assert packages

    for package in packages:
        assert re.fullmatch(
            r"[\w.-]+==[^\s]+", package
        )

    assert any(
        p.startswith("python-dotenv==")
        for p in packages
    )
    assert any(
        p.startswith("pytest==")
        for p in packages
    )
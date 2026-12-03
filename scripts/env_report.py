import sys
import platform
from pathlib import Path
from importlib.metadata import version

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from app.config import STUDENT_ID, API_KEY

in_venv = sys.prefix != sys.base_prefix

report = [
    f"python={platform.python_version()}",
    f"os={platform.system()}",
    f"in_venv={'yes' if in_venv else 'no'}",
    f"venv_dir={Path(sys.prefix).name if in_venv else 'none'}",
    f"python-dotenv={version('python-dotenv')}",
    f"pytest={version('pytest')}",
    f"student_id={STUDENT_ID}",
    f"api_key_set={'yes' if API_KEY else 'no'}"
]

content = "\n".join(report)

(ROOT / "env_report.txt").write_text(
    content + "\n", encoding="utf-8"
)

print(content)
print("wrote env_report.txt")
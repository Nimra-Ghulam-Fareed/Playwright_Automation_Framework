
import os
from pathlib import Path
from dotenv import load_dotenv

PROJECT_ROOT = Path(__file__).resolve().parents[1]

load_dotenv(PROJECT_ROOT / ".env")

BASE_URL = os.getenv(
    "BASE_URL",
    "https://the-internet.herokuapp.com"
)

BROWSER = os.getenv("BROWSER", "chromium")

HEADLESS = os.getenv("HEADLESS", "false").lower() == "true"

TIMEOUT = int(os.getenv("TIMEOUT", "10000"))

REPORT_DIR = PROJECT_ROOT / "reports"
SCREENSHOT_DIR = PROJECT_ROOT / "screenshots"
LOG_DIR = PROJECT_ROOT / "logs"

for folder in [REPORT_DIR, SCREENSHOT_DIR, LOG_DIR]:
    folder.mkdir(parents=True, exist_ok=True)

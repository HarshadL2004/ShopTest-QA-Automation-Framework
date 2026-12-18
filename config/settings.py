import os
from dataclasses import dataclass
from pathlib import Path

from dotenv import load_dotenv

load_dotenv()


def _read_bool(name, default):
    value = os.getenv(name)
    if value is None:
        return default
    normalized = value.strip().lower()
    if normalized in {"1", "true", "yes", "on"}:
        return True
    if normalized in {"0", "false", "no", "off"}:
        return False
    raise ValueError(f"{name} must be a boolean value.")


@dataclass(frozen=True)
class Settings:
    api_base_url: str
    ui_base_url: str
    api_timeout: float
    browser: str
    headless: bool
    log_level: str
    log_dir: Path
    screenshot_dir: Path

    @classmethod
    def from_environment(cls):
        timeout = float(os.getenv("API_TIMEOUT", "15"))
        if timeout <= 0:
            raise ValueError("API_TIMEOUT must be greater than zero.")

        browser = os.getenv("BROWSER", "chrome").strip().lower()
        if browser != "chrome":
            raise ValueError("BROWSER currently supports only 'chrome'.")

        log_level = os.getenv("LOG_LEVEL", "INFO").strip().upper()
        if log_level not in {"DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"}:
            raise ValueError("LOG_LEVEL must be a standard Python logging level.")

        return cls(
            api_base_url=os.getenv(
                "API_BASE_URL", "https://api.practicesoftwaretesting.com"
            ).rstrip("/"),
            ui_base_url=os.getenv(
                "BASE_URL", "https://practicesoftwaretesting.com"
            ).rstrip("/"),
            api_timeout=timeout,
            browser=browser,
            headless=_read_bool("HEADLESS", False),
            log_level=log_level,
            log_dir=Path(os.getenv("LOG_DIR", "logs")),
            screenshot_dir=Path(os.getenv("SCREENSHOT_DIR", "screenshots")),
        )


settings = Settings.from_environment()

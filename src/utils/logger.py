import logging
from pathlib import Path


def configure_logging(log_dir, level):
    root_logger = logging.getLogger()
    if getattr(root_logger, "_automation_logging_configured", False):
        return

    Path(log_dir).mkdir(parents=True, exist_ok=True)
    formatter = logging.Formatter(
        "%(asctime)s %(levelname)s %(name)s: %(message)s"
    )
    file_handler = logging.FileHandler(
        Path(log_dir) / "automation.log", encoding="utf-8"
    )
    file_handler.setFormatter(formatter)
    console_handler = logging.StreamHandler()
    console_handler.setFormatter(formatter)

    root_logger.setLevel(level)
    root_logger.addHandler(file_handler)
    root_logger.addHandler(console_handler)
    root_logger._automation_logging_configured = True

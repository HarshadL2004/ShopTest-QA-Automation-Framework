import logging
import re
import os
from dataclasses import dataclass, field
from uuid import uuid4

import allure
import pytest
from selenium import webdriver
from selenium.common.exceptions import WebDriverException

from config.settings import settings
from src.api.products_client import ProductsClient
from src.utils.logger import configure_logging

logger = logging.getLogger(__name__)


@dataclass(frozen=True)
class UserCredentials:
    email: str = field(repr=False)
    password: str = field(repr=False)


@pytest.hookimpl(tryfirst=True)
def pytest_sessionstart(session):
    configure_logging(settings.log_dir, settings.log_level)
    logger.info("Test session started.")


def pytest_sessionfinish(session, exitstatus):
    logger.info("Test session completed with exit status %s.", exitstatus)


@pytest.fixture
def base_url():
    return settings.api_base_url


@pytest.fixture
def ui_base_url():
    return settings.ui_base_url


@pytest.fixture
def test_user_credentials():
    email = os.getenv("TEST_USER_EMAIL")
    password = os.getenv("TEST_USER_PASSWORD")
    if not email or not password:
        pytest.fail(
            "Set TEST_USER_EMAIL and TEST_USER_PASSWORD in .env to run "
            "authenticated UI tests.",
            pytrace=False,
        )
    return UserCredentials(email=email, password=password)


@pytest.fixture
def driver():
    if settings.browser != "chrome":
        raise ValueError(f"Unsupported browser: {settings.browser}")

    options = webdriver.ChromeOptions()
    options.add_argument("--window-size=1920,1080")
    if settings.headless:
        options.add_argument("--headless=new")

    logger.info("Initializing Chrome (headless=%s).", settings.headless)
    try:
        browser = webdriver.Chrome(options=options)
    except WebDriverException:
        logger.exception("Chrome initialization failed.")
        raise

    try:
        yield browser
    finally:
        logger.info("Closing Chrome.")
        browser.quit()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    if report.when not in {"setup", "call"} or not report.failed:
        return

    browser = item.funcargs.get("driver")
    if browser is None:
        return

    settings.screenshot_dir.mkdir(parents=True, exist_ok=True)
    safe_name = re.sub(r"[^A-Za-z0-9_.-]+", "_", item.nodeid).strip("_")
    screenshot_path = settings.screenshot_dir / f"{safe_name}-{uuid4().hex[:8]}.png"
    try:
        browser.execute_script(
            "document.querySelectorAll('input[type=email], input[type=password]')"
            ".forEach((field) => { field.value = ''; });"
        )
        if not browser.save_screenshot(str(screenshot_path)):
            logger.error("Chrome did not save failure screenshot %s.", screenshot_path)
            return
        logger.error("Failure screenshot saved to %s.", screenshot_path)
        allure.attach.file(
            str(screenshot_path),
            name="Failure screenshot",
            attachment_type=allure.attachment_type.PNG,
        )
        for handler in logging.getLogger().handlers:
            handler.flush()
        log_path = settings.log_dir / "automation.log"
        if log_path.is_file():
            allure.attach.file(
                str(log_path),
                name="Execution log",
                attachment_type=allure.attachment_type.TEXT,
            )
    except (OSError, WebDriverException):
        logger.exception("Could not capture or attach failure artifacts.")


@pytest.fixture
def products_client(base_url):
    client = ProductsClient(base_url)
    try:
        yield client
    finally:
        client.close()

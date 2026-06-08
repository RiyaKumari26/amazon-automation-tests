"""Pytest configuration and fixtures for Amazon automation tests."""

import os
import pytest
from dotenv import load_dotenv
from utils.browser_utils import BrowserManager

# Load environment variables from .env file if it exists
load_dotenv()


@pytest.fixture(scope="function")
def browser_manager():
    """
    Fixture that provides a browser manager instance.
    Supports both local and LambdaTest cloud execution.
    """
    use_lambdatest = os.getenv("USE_LAMBDATEST", "false").lower() == "true"
    manager = BrowserManager(use_lambdatest=use_lambdatest)
    yield manager
    manager.close()


@pytest.fixture(scope="function")
def page(browser_manager):
    """Fixture that provides a Playwright page object."""
    page = browser_manager.launch_browser()
    yield page
    page.close()


def pytest_configure(config):
    """Configure pytest with custom markers."""
    config.addinivalue_line(
        "markers", "amazon: mark test as Amazon automation test"
    )

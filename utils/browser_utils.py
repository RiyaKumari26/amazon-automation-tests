"""Browser utilities and helper functions for Amazon automation tests."""

import os
from playwright.sync_api import sync_playwright, Browser, Page


class BrowserManager:
    """Manages browser instances for local and cloud execution."""

    def __init__(self, use_lambdatest=False):
        self.use_lambdatest = use_lambdatest
        self.playwright = None
        self.browser = None
        self.context = None

    def launch_browser(self) -> Page:
        """
        Launch browser based on execution environment.
        Returns a page object ready for automation.
        """
        self.playwright = sync_playwright().start()

        if self.use_lambdatest:
            return self._launch_lambdatest_browser()
        else:
            return self._launch_local_browser()

    def _launch_local_browser(self) -> Page:
        """Launch local Chromium browser."""
        self.browser = self.playwright.chromium.launch(headless=False)
        self.context = self.browser.new_context()
        page = self.context.new_page()
        return page

    def _launch_lambdatest_browser(self) -> Page:
        """
        Launch browser on LambdaTest cloud.
        Requires LT_USERNAME and LT_ACCESS_KEY environment variables.
        """
        lt_username = os.getenv("LT_USERNAME")
        lt_access_key = os.getenv("LT_ACCESS_KEY")

        if not lt_username or not lt_access_key:
            raise ValueError(
                "LambdaTest credentials not found. "
                "Set LT_USERNAME and LT_ACCESS_KEY environment variables."
            )

        capabilities = {
            "browserName": "chromium",
            "browserVersion": "latest",
            "platformName": "Windows 10",
            "LT:Options": {
                "username": lt_username,
                "accessKey": lt_access_key,
                "projectName": "Amazon Automation Tests",
                "buildName": "Parallel Execution",
            },
        }

        self.browser = self.playwright.chromium.connect(
            f"wss://cdp.lambdatest.com/playwright?capabilities={capabilities}"
        )
        self.context = self.browser.new_context()
        page = self.context.new_page()
        return page

    def close(self):
        """Close browser and cleanup resources."""
        if self.context:
            self.context.close()
        if self.browser:
            self.browser.close()
        if self.playwright:
            self.playwright.stop()


def search_product(page: Page, product_name: str) -> str:
    """
    Search for a product on Amazon and return the price of the first result.

    Args:
        page: Playwright page object
        product_name: Name of product to search for

    Returns:
        Price string of the first search result
    """
    page.goto("https://www.amazon.com", wait_until="networkidle")

    # Find and fill the search box
    search_box = page.locator("#twotabsearchtextbox")
    search_box.fill(product_name)
    search_box.press("Enter")

    # Wait for results to load
    page.wait_for_selector('[data-component-type="s-search-result"]', timeout=10000)

    # Get the first product result
    first_product = page.locator('[data-component-type="s-search-result"]').first

    # Extract product title
    product_title = first_product.locator("h2 a span").first.text_content()
    print(f"Found product: {product_title}")

    # Click on the first product to open details
    first_product.locator("h2 a").first.click()

    # Wait for product page to load
    page.wait_for_selector('[data-a-color="price"]', timeout=10000)

    # Extract price - handle multiple price formats
    price_element = page.locator('[data-a-color="price"]').first
    price_text = price_element.text_content()
    print(f"Price: {price_text}")

    return price_text


def add_to_cart(page: Page) -> None:
    """
    Add the current product to the shopping cart.

    Args:
        page: Playwright page object
    """
    # Find and click the "Add to Cart" button
    add_to_cart_button = page.locator("#add-to-cart-button")
    add_to_cart_button.click()

    # Wait for cart confirmation
    page.wait_for_selector('[data-feature-id="atc-success"]', timeout=5000)
    print("Product added to cart successfully")

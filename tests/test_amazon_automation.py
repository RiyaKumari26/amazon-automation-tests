"""
Amazon Automation Tests - Parallel Execution Test Suite

Test Case 1: Search for iPhone, add to cart, retrieve price
Test Case 2: Search for Galaxy device, add to cart, retrieve price

Both tests run in parallel using pytest-xdist.
"""

import pytest
from utils.browser_utils import search_product, add_to_cart


class TestAmazonAutomation:
    """Test suite for Amazon automation scenarios."""

    @pytest.mark.amazon
    def test_iphone_search_add_to_cart_retrieve_price(self, page):
        """
        Test Case 1: Navigate Amazon, search iPhone, add to cart, retrieve price.

        Steps:
        1. Navigate to Amazon.com
        2. Search for "iPhone"
        3. Select first iPhone from results
        4. Retrieve and print the price
        5. Add to shopping cart
        """
        print("\n=== Test Case 1: iPhone Search and Add to Cart ===")

        # Search for iPhone and get price
        iphone_price = search_product(page, "iPhone")
        assert iphone_price, "Failed to retrieve iPhone price"

        print(f"✓ Test Case 1 - iPhone Price Retrieved: {iphone_price}")

        # Add to cart
        add_to_cart(page)
        print("✓ Test Case 1 - iPhone Added to Cart Successfully")

    @pytest.mark.amazon
    def test_galaxy_search_add_to_cart_retrieve_price(self, page):
        """
        Test Case 2: Navigate Amazon, search Galaxy, add to cart, retrieve price.

        Steps:
        1. Navigate to Amazon.com
        2. Search for "Galaxy device"
        3. Select first Galaxy device from results
        4. Retrieve and print the price
        5. Add to shopping cart
        """
        print("\n=== Test Case 2: Galaxy Device Search and Add to Cart ===")

        # Search for Galaxy device and get price
        galaxy_price = search_product(page, "Galaxy device")
        assert galaxy_price, "Failed to retrieve Galaxy device price"

        print(f"✓ Test Case 2 - Galaxy Device Price Retrieved: {galaxy_price}")

        # Add to cart
        add_to_cart(page)
        print("✓ Test Case 2 - Galaxy Device Added to Cart Successfully")

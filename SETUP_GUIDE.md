# 🚀 Quick Start Setup Guide

## Overview
This is a complete, production-ready automation test suite built with Python + Playwright for Amazon.com with parallel execution capabilities.

## ✅ What's Included

### Project Files
- ✅ **tests/test_amazon_automation.py** - Two test cases (iPhone & Galaxy)
- ✅ **utils/browser_utils.py** - Reusable browser utilities and helpers
- ✅ **tests/conftest.py** - pytest fixtures and configuration
- ✅ **requirements.txt** - All dependencies listed
- ✅ **pytest.ini** - pytest configuration
- ✅ **.env.example** - LambdaTest configuration template
- ✅ **README.md** - Comprehensive documentation
- ✅ **.gitignore** - Git ignore rules

### Test Cases Implemented
1. **Test Case 1**: iPhone Search & Cart
   - Navigates to Amazon.com
   - Searches for "iPhone"
   - Adds first result to cart
   - Retrieves and prints price
   
2. **Test Case 2**: Galaxy Device Search & Cart
   - Navigates to Amazon.com
   - Searches for "Galaxy device"
   - Adds first result to cart
   - Retrieves and prints price

### Key Features
✨ **Parallel Execution** - Both tests run simultaneously using pytest-xdist
✨ **Modular Design** - Clean separation of concerns (browser mgmt, tests, helpers)
✨ **Cloud Ready** - LambdaTest integration included (bonus feature)
✨ **Well Documented** - Comprehensive README and inline code comments
✨ **Production Quality** - Error handling, assertions, proper fixtures
✨ **Easy Setup** - Simple installation with requirements.txt

## 📋 System Requirements
- Python 3.8 or higher
- pip (Python package manager)
- Modern OS (Windows, macOS, or Linux)
- Internet connection (for Amazon.com access)

## 🛠 Installation Steps

### 1. Clone Repository
```bash
git clone https://github.com/RiyaKumari26/amazon-automation-tests.git
cd amazon-automation-tests
```

### 2. Create Virtual Environment
```bash
# macOS/Linux
python3 -m venv venv
source venv/bin/activate

# Windows
python -m venv venv
venv\Scripts\activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Install Playwright Browsers
```bash
playwright install
```

## 🚀 Running Tests

### Local Execution - Parallel (Recommended)
```bash
pytest -n auto
```

### Local Execution - With Verbose Output
```bash
pytest -v -n auto
```

### Local Execution - Single Worker (Debugging)
```bash
pytest -v
```

### Run Specific Test
```bash
# Test Case 1 only
pytest tests/test_amazon_automation.py::TestAmazonAutomation::test_iphone_search_add_to_cart_retrieve_price -v

# Test Case 2 only
pytest tests/test_amazon_automation.py::TestAmazonAutomation::test_galaxy_search_add_to_cart_retrieve_price -v
```

## ☁️ LambdaTest Cloud Setup (Optional)

### 1. Sign Up
Visit [LambdaTest.com](https://www.lambdatest.com) and create a free account

### 2. Get Credentials
- Go to Account Settings → Access Key
- Copy your username and access key

### 3. Configure Environment
```bash
# Copy the example file
cp .env.example .env

# Edit .env with your credentials
LT_USERNAME=your_username
LT_ACCESS_KEY=your_access_key
USE_LAMBDATEST=true
```

### 4. Run on Cloud
```bash
pytest -v -n auto
```

## 📊 Expected Output

When tests run successfully, you'll see:
```
=== Test Case 1: iPhone Search and Add to Cart ===
Found product: [Product Name]
Price: $[Price]
✓ Test Case 1 - iPhone Price Retrieved: $[Price]
✓ Test Case 1 - iPhone Added to Cart Successfully

=== Test Case 2: Galaxy Device Search and Add to Cart ===
Found product: [Product Name]
Price: $[Price]
✓ Test Case 2 - Galaxy Device Price Retrieved: $[Price]
✓ Test Case 2 - Galaxy Device Added to Cart Successfully
```

## 🔧 Troubleshooting

### Problem: "ModuleNotFoundError: No module named 'playwright'"
**Solution**: Install dependencies
```bash
pip install -r requirements.txt
playwright install
```

### Problem: Tests timeout
**Solution**: Add delays in browser_utils.py or increase timeout values
```python
page.wait_for_timeout(2000)  # Add 2-second delay
```

### Problem: Amazon blocks your automation
**Solution**: Add delay between actions or use headless=True for faster execution

### Problem: LambdaTest connection fails
**Solution**: Verify credentials in .env file
```bash
echo $LT_USERNAME
echo $LT_ACCESS_KEY
```

## 📁 Project Structure Explanation

```
amazon-automation-tests/
├── utils/
│   ├── browser_utils.py      # BrowserManager class and helper functions
│   │                           # - search_product(): Searches and gets price
│   │                           # - add_to_cart(): Adds product to cart
│   │                           # - LambdaTest support included
│   └── __init__.py
│
├── tests/
│   ├── test_amazon_automation.py  # Main test cases (parallel ready)
│   ├── conftest.py                # Fixtures and pytest config
│   └── __init__.py
│
├── requirements.txt   # playwright, pytest, pytest-xdist, python-dotenv
├── pytest.ini         # pytest configuration for parallel execution
├── .env.example       # LambdaTest credentials template
├── .gitignore         # Git ignore rules
└── README.md          # Full documentation
```

## 🎯 Design Highlights

### Parallel Execution Strategy
- Uses pytest-xdist with `pytest -n auto`
- Each test runs in isolated browser session
- No shared state between tests (thread-safe)
- Automatically detects CPU cores for optimal workers

### Code Quality
- ✅ Type hints for better IDE support
- ✅ Comprehensive docstrings
- ✅ Clean exception handling
- ✅ Modular design (easy to add tests)
- ✅ Environment-based configuration

### Scalability
- Easy to add new test cases
- Reusable helper functions
- Fixture-based setup/teardown
- Cloud and local execution support

## 📚 Advanced Usage

### Adding New Test Cases
```python
@pytest.mark.amazon
def test_new_product_search(self, page):
    """Test Case 3: New product search."""
    product_price = search_product(page, "new product name")
    add_to_cart(page)
    assert product_price, "Price retrieval failed"
```

### Custom Browser Options
Edit `browser_utils.py` to add:
- Different browser (Firefox, WebKit)
- Custom user agents
- Proxy configuration
- Additional capabilities

### CI/CD Integration
See README.md for GitHub Actions workflow example

## 📞 Support

- **Framework Docs**: https://playwright.dev
- **pytest Docs**: https://docs.pytest.org
- **pytest-xdist**: https://pytest-xdist.readthedocs.io

## ✨ Next Steps

1. ✅ Clone the repository
2. ✅ Install dependencies
3. ✅ Run tests locally
4. ✅ (Optional) Configure LambdaTest
5. ✅ Review test output
6. ✅ Add custom test cases as needed

Happy testing! 🎉

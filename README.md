# TopMarket Automation Project

![Automation Tests](https://github.com/ezarhanna/topmarket-automation/actions/workflows/tests.yml/badge.svg)

End-to-end UI test automation for the **TopMarket** online store, [topmarket.co.il/en](https://www.topmarket.co.il/en/), built with **Python, Selenium and pytest** using the **Page Object Model**.

📊 **Live Allure report:** https://ezarhanna.github.io/topmarket-automation/
📄 **STD (test design):** [docs/STD_TopMarket_Automation.xlsx](docs/STD_TopMarket_Automation.xlsx)

---

## About the project

TopMarket is a real e-commerce site, so the tests deal with real-world challenges:

- hidden duplicate elements in desktop and mobile menus
- login and "added to cart" popups
- element IDs that change for every product
- product lists that refresh with AJAX after sorting and filtering
- banners and chat widgets that cover buttons

The project covers registration, sign in and sign out, profile updates, menu navigation, sorting, price filtering, the cart and product comparison.

## Tech stack

| Tool | Purpose |
|---|---|
| **Python** | Language |
| **Selenium WebDriver** | Browser automation |
| **pytest** | Test runner, fixtures, parametrize |
| **POM** | Page Object Model architecture |
| **DDT** | Data-driven tests with `@pytest.mark.parametrize` |
| **Allure** | Test reporting with steps and screenshots |
| **GitHub Actions** | CI: runs all tests headless on every push and publishes the Allure report |

## Project structure

```
├── .github/workflows/tests.yml   # CI pipeline
├── data/
│   └── test_data.py              # Test data (credentials come from secrets)
├── docs/
│   └── STD_TopMarket_Automation.xlsx
├── pages/                        # Page Object Model
│   ├── base_page.py              # Shared actions: click, fill_text, hover, safe_click, waits
│   ├── register_page.py
│   ├── sign_in_page.py
│   ├── sign_out_page.py
│   ├── profile_page.py
│   ├── menu_page.py
│   └── cart_page.py              # Subcategories, sorting, price filter, cart, compare
├── tests/
│   ├── conftest.py               # Browser fixtures and headless mode for CI
│   ├── base_test.py
│   ├── register_test.py
│   ├── sign_in_test.py
│   ├── sign_out_test.py
│   ├── profile_test.py
│   ├── menu_test.py
│   └── cart_test.py
├── pytest.ini
└── requirements.txt
```

## Test coverage

**32 test cases in 6 test classes**, with 26 positive and 6 negative tests.

| Class | Tests | What is tested |
|---|---|---|
| `Test_Register` | 4 | Valid registration; invalid email, empty email and mismatched passwords (DDT) |
| `Test_Sign_In` | 4 | Valid sign in; unregistered email and wrong password (DDT); empty fields |
| `TestSignOut` | 1 | Sign in, sign out and verify the user is signed out |
| `Test_Profile` | 3 | Update first name, last name and phone (DDT) |
| `Test_Menu` | 4 | Open main categories (DDT); open a subcategory with hover |
| `Test_Cart` | 16 | Add to cart (DDT); clear the cart; check subcategory counts; sort by price, name and popularity; filter by price range; compare two products |

Every test uses **assertions** to decide pass or fail, and **Allure steps** to show exactly where a failure happened. A screenshot is attached automatically when a test fails.

## How to run locally

**1. Clone and install:**
```bash
git clone https://github.com/ezarhanna/topmarket-automation.git
cd topmarket-automation
pip install -r requirements.txt
```

**2. Add credentials.** Create `data/local_secrets.py` with an existing TopMarket account. This file is git-ignored, so it is never uploaded.
```python
EMAIL = "your_email@example.com"
PASSWORD = "your_password"
```

**3. Run the tests:**
```bash
pytest --clean-alluredir
```

**4. Open the Allure report.** This needs the [Allure command-line tool](https://allurereport.org/docs/install/).
```bash
allure serve allure-results
```

To run in headless mode, set the environment variable `HEADLESS=true`.

## CI with GitHub Actions

On every push to `main`, and on manual runs, the workflow:

1. sets up Python and installs the requirements,
2. runs all tests in headless Chrome, reading credentials from the **GitHub Secrets** `TEST_EMAIL` and `TEST_PASSWORD`,
3. builds the Allure report with history, so trends show over runs,
4. publishes it to **GitHub Pages**.

## Author

**Ezar Hanna**, QA Automation

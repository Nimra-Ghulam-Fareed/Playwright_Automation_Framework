:::writing{variant="document" id="62841"}
# Playwright Automation Framework

A Python-based test automation framework using **Playwright and Pytest** for UI automation, API testing, data-driven testing, and CI/CD integration.

## 🚀 Technologies

- Python 3.13
- Playwright
- Pytest
- Pytest-HTML
- Pytest-Xdist
- Pytest-Rerunfailures
- OpenPyXL
- Python-Dotenv
- Git & GitHub
- GitHub Actions

## ✨ Framework Features

- Page Object Model (POM)
- Cross-browser testing support
- UI automation testing
- REST API testing
- API authentication testing
- JSON and Excel data-driven testing
- Reusable API client
- Environment-based configuration
- Logging and screenshots
- HTML test reports
- Test execution with parallel testing
- Automatic test retries
- GitHub Actions CI/CD integration

## 📁 Project Structure

```text
Playwright_Automation_Framework/
│
├── .github/
│   └── workflows/
│       └── playwright-tests.yml
│
├── config/
│   └── settings.py
│
├── pages/
│   ├── base_page.py
│   ├── login_page.py
│   └── secure_page.py
│
├── tests/
│   ├── test_login.py
│   ├── test_login_data.py
│   ├── test_api.py
│   ├── test_api_auth.py
│   └── test_api_ui.py
│
├── test_data/
│   └── login_data.json
│
├── utils/
│   ├── api_client.py
│   ├── data_reader.py
│   └── logger.py
│
├── reports/
├── screenshots/
├── logs/
│
├── .env.example
├── .gitignore
├── conftest.py
├── pytest.ini
├── requirements.txt
└── README.md
```

## ⚙️ Installation

Clone the repository:

```bash
git clone https://github.com/Nimra-Ghulam-Fareed/Playwright_Automation_Framework.git
```

Navigate to the project:

```bash
cd Playwright_Automation_Framework
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Install Playwright Chromium:

```bash
python -m playwright install chromium
```

Create your `.env` file using `.env.example` as a template.

## ▶️ Run Tests

Run all tests:

```bash
python -m pytest tests -v
```

Run UI tests:

```bash
python -m pytest tests -m ui -v
```

Run API tests:

```bash
python -m pytest tests -m api -v
```

Generate HTML report:

```bash
python -m pytest tests -v --html=reports/report.html --self-contained-html
```

Run tests in parallel:

```bash
python -m pytest tests -n 2
```

## 🔄 CI/CD Integration

This project uses **GitHub Actions** to automatically execute Playwright tests when code is pushed to the `main` branch or a pull request is created.

Test reports are uploaded as GitHub Actions artifacts.

## 👩‍💻 Author

**Nimra**  
QA Python Engineer

GitHub: https://github.com/Nimra-Ghulam-Fareed

## Project Status

Automated testing and CI/CD pipeline configured with GitHub Actions.

:::
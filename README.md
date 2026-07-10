# API Automation Framework (Python)

A Python-based API Automation Framework built using **Pytest** and **Requests** to automate REST API testing. This project demonstrates CRUD operations, authentication testing, JSON schema validation, request/response logging, and data-driven testing using public APIs.

---

## Project Overview

This framework automates API testing for the following public APIs:

- ReqRes API
- Fake Store API
- JSONPlaceholder API

The project is designed using a reusable framework structure to improve code maintainability and reduce duplication.

---

## Tech Stack

- Python 3
- Pytest
- Requests
- JSON Schema
- Python-dotenv
- Logging
- Allure Reports
- Jenkins
- Git
- GitHub

---

## Project Structure

```
API-Automation-Framework
│
├── api
│   ├── reqres_api.py
│   ├── fakestore_api.py
│   └── jsonplaceholder_api.py
│
├── core
│   ├── api_client.py
│   ├── config.py
│   ├── logger.py
│   └── schema_validator.py
│
├── schemas
│
├── test_data
│
├── tests
│
├── utils
│
├── reports
│
├── .env
├── conftest.py
├── pytest.ini
├── requirements.txt
└── README.md
```

---

## Features

- REST API Automation
- CRUD Operations
- Authentication Testing
- Request & Response Logging
- JSON Schema Validation
- Data-Driven Testing
- Reusable API Client
- Environment Configuration
- Pytest Fixtures
- Allure Report Support
- Jenkins CI Ready

---

## APIs Covered

### ReqRes

- Login
- Register
- Get Users
- Get Single User
- Create User
- Update User
- Delete User

### Fake Store API

- Get Products
- Get Product by ID
- Get Categories
- Add Product
- Update Product
- Delete Product
- Login
- Cart APIs

### JSONPlaceholder

- Get Posts
- Create Post
- Update Post
- Delete Post
- Comments
- Albums
- Photos
- Todos
- Users

---

## Installation

Clone the repository

```bash
git clone https://github.com/your-username/API-Automation-Framework.git
```

Move into the project

```bash
cd API-Automation-Framework
```

Create virtual environment

```bash
python -m venv venv
```

Activate virtual environment

Windows

```bash
venv\Scripts\activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

---

## Run Tests

Run all tests

```bash
pytest
```

Verbose mode

```bash
pytest -v
```

Run a specific test file

```bash
pytest tests/test_reqres.py
```

---

## Generate Allure Report

Execute

```bash
pytest --alluredir=reports
```

Generate report

```bash
allure serve reports
```

---

## CI/CD

This framework can be integrated with Jenkins to execute automated API tests and publish Allure reports.

---

## Skills Demonstrated

- Python Programming
- API Testing
- REST Assured Concepts using Python Requests
- Pytest Framework
- JSON Handling
- Schema Validation
- Logging
- Environment Variables
- Git & GitHub
- Jenkins Integration

---

## Future Improvements

- API Key Authentication
- HTML Reporting
- Parallel Test Execution
- GitHub Actions CI
- Docker Support

---

## Author

**Pankaj Kaushik**

GitHub: https://github.com/kaushik7060


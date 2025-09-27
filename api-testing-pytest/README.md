# api-testing-pytest
Tiny API smoke tests using `pytest` + `requests` against JSONPlaceholder.

## How to run
```bash
pip install -r requirements.txt
pytest -q --html=report.html --self-contained-html

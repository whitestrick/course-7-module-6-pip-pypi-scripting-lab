# Automating Python Projects with Pip, PyPi & Scripting

A small automation toolkit built for the Moringa Automating Python Projects lab. It writes a timestamped log file, fetches data from a public API with the `requests` package, and tracks every dependency in `requirements.txt` so the environment can be rebuilt exactly.

## Features

- `generate_log(data)` writes each entry on its own line to `log_YYYYMMDD.txt`, prints a confirmation and returns the filename
- Raises a `ValueError` when the input is not a list
- An empty list creates a valid, empty log file
- `fetch_data()` uses `requests` to fetch a post from JSONPlaceholder and returns it as a dictionary
- `requirements.txt` pins every package, so installs are reproducible

## Screenshot

![All 5 tests passing](docs/pip-lab-tests-passing.png)

## Getting started

Requirements: Python 3.

```bash
git clone git@github.com:whitestrick/course-7-module-6-pip-pypi-scripting-lab.git
cd course-7-module-6-pip-pypi-scripting-lab
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## Usage

Write a sample log file:

```bash
python lib/generate_log.py
```

This prints `Log written to log_YYYYMMDD.txt`, using today's date.

Fetch a post title from the API:

```bash
python lib/fetch_data.py
```

This prints `Fetched Post Title:` followed by the title, or `No title found` if the request fails.

Use the log function in your own code:

```python
from lib.generate_log import generate_log

filename = generate_log(["Entry one", "Entry two"])
```

Run the tests:

```bash
python -m pytest
```

## Project structure

```
lib/generate_log.py            writes the timestamped log file
lib/fetch_data.py              fetches a post with requests
testing/test_generate_log.py   the tests
requirements.txt               pinned dependencies
docs/                          README screenshot
```

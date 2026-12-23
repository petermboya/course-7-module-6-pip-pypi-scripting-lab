# Automating Python Projects with Pip, PyPI and Scripting

A small Python automation project that writes timestamped log files and fetches data from a public API. It shows how to manage dependencies with `pip`, use an external package from PyPI (`requests`), and record the environment in `requirements.txt`.

## Features

- **Log generator** (`lib/generate_log.py`): writes a list of entries to a file named `log_YYYYMMDD.txt`, one entry per line.
  - Raises a `ValueError` if the input is not a list.
  - Creates an empty file for an empty list.
  - Prints a confirmation message with the file name.
- **API fetcher** (`lib/fetch_data.py`): uses the `requests` package to fetch a sample post from the JSONPlaceholder API and returns the data (or an empty dictionary if the request fails).
- **Tests** (`testing/`): pytest tests for both scripts. The API test uses a mock, so it needs no internet connection.

## Project Structure

```
.
├── lib/
│   ├── __init__.py
│   ├── generate_log.py
│   └── fetch_data.py
├── testing/
│   ├── __init__.py
│   ├── test_generate_log.py
│   └── test_fetch_data.py
├── requirements.txt
├── pytest.ini
├── screenshot.png
└── README.md
```

## Setup

1. Clone the repository and move into it:

   ```
   git clone https://github.com/petermboya/REPO-NAME.git
   cd REPO-NAME
   ```

2. Create and activate a virtual environment:

   ```
   python3 -m venv .venv
   source .venv/bin/activate
   ```

3. Install the dependencies:

   ```
   pip install -r requirements.txt
   ```

## Usage

Run each script from the project root.

Generate a log file:

```
python lib/generate_log.py
```

This creates a file such as `log_20261223.txt` containing:

```
User logged in
User updated profile
Report exported
```

Fetch data from the API:

```
python lib/fetch_data.py
```

This prints the title of a sample post.

## Running the Tests

```
pytest
```

All tests should pass:

![Passing tests](screenshot.png)

## Dependencies

- Python 3
- [requests](https://pypi.org/project/requests/)
- [pytest](https://pypi.org/project/pytest/)

The full list of pinned versions is in `requirements.txt`. It was created with `pip freeze > requirements.txt`.

## Author

Peter Mboya ([petermboya](https://github.com/petermboya))
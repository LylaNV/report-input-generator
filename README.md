Report input generator
==============================

This is a Python application for generating report inputs.


Description
---------------

This application finds the common elements in two delimited strings, which can be used as input parameters for report generation. Generating the report itself is outside the scope of this application.

- **Delimiters:** whitespace, commas, semicolons and colons. Delimiters can be mixed and repeated within the
  same input. Other characters, such as `.`, `-` and `@`, are treated as part of a word.
- **Matching:** case-insensitive and based on whole words only (partial matches are excluded). For example, `apple`
  matches `APPLE` but not `pineapple`.
- **Output:** a list of unique, lowercase strings. The order of elements is not guaranteed.

Example
---------------

```python
from reportinput.report_params import gen_params

gen_params(
    "Dog,caTfish,Frog,FIsh,apple  ,    Monkey,appLe,fox",
    "Frog  apple    fox cat fish fish"
)
# ["apple", "fish", "fox", "frog"] (in any order)
```

`caTfish` is not matched with `cat` or `fish`, and `apple` is returned once even though it appears twice in the first string.

Installation
---------------

From this folder, install the `reportinput` Python package using the following `pip` command:

    pip install -e .

Running the tests
---------------

The installation step also installs pytest. Run the tests from the project folder:

```bash
    pytest -v
```
The tests are in `tests/test_report_params.py`, in two groups:
- `TestSplitIntoWords` checks how a string is split into lowecase words.
- `TestGenParams` checks that the common words are found as the requirements describe.

Linting and formatting
---------------

The code is checked with ruff for style and errors, and with mypy for types:

```bash
    pip install ruff mypy
    ruff check .
    ruff format --check .
    mypy src
```
Ruff is configured in `pyproject.toml`, and mypy in `setup.cfg`.

Continuous integration
---------------
GitHub Actions runs ruff, mypy and the tests on Python 3.15 for pull requests to `main`, and for pushes to `main` that change the code, the tests, the project configuration or the workflow. See `.github/workflows/ci.yml`.
Report input generator
==============================

This is a Python application for generating report inputs.


Description
---------------

This application finds the common elements in two delimited strings, as input parameters for report generation.
Generating the report itself is outside the scope of this application.

- **Delimiters** are whitespace, commas, semicolons and colons. They can be mixed and repeated within the same input.
  Other characters, such as `.`, `-` and `@`, are treated as part of a word.
- **Matching** is case-insensitive and on whole words only, so `apple` does not match `pineapple`.
- **Output** is a list of unique, lowercase strings. The order is not guaranteed.

Example
---------------

Given the following inputes:

**Input 1**:

    "Dog,caTfish,Frog,FIsh,apple  ,    Monkey,appLe,fox"

**Input 2**:

    "Frog  apple    fox cat fish fish"

The output will be like:

    ["apple", "fish", "fox", "frog"]

Setup
---------------

From this folder, install the `reportinput` Python package using the following `pip` command:

    pip install -e .


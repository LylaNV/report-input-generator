Report input generator
==============================

This is a Python application for generating report inputs.


Description
---------------

The application processes two strings with potentially different delimiters and identifies their common elements. The report generation itself is outside the scope of this application.

It returns the common elements as a list of unique, lowercase strings. Matching is case-insensitive, and partial matches are not included (e.g., "pineapple" and "apple" are not considered a match).

The supported delimiters are whitespace, commas, semicolons, and colons.

Example
---------------

Given the following inputes:

**Input 1**:
    "Dog,caTfish,Frog,FIsh,apple  ,    Monkey,appLe,fox"

**Input 2**:
And another input like:

    "Frog  apple    fox cat fish fish"

The output will be like:

    ["apple", "fish", "fox", "frog"]

Setup
---------------

From this folder, install the `reportinput` Python package using the following `pip` command:

    pip install -e .


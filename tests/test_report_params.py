import pytest

# from reportinput.report_params import gen_params
from reportinput.report_params import split_into_words


class TestSplitIntoWords:
    """
    Unit tests for split_into_words: lowercasing and spiliting based on delimiters
    """

    @pytest.mark.parametrize(
        "input_string",
        [
            ("frog"),
            ("FROG"),
            ("FrOg"),
        ],
        ids=["lowercase", "upercase", "mixed_cases"],
    )
    def test_convert_to_lowercase(self, input_string):
        assert split_into_words(input_string) == ["frog"]

    @pytest.mark.parametrize(
        "input_string",
        [
            ("apple cat"),
            ("apple\ncat"),
            ("apple\tcat"),
            ("apple\vcat"),
            ("apple\n\t\vcat"),
        ],
        ids=["space", "newline", "tab", "vertical_tab", "mixed_witespace"],
    )
    def test_split_on_various_whitespace(self, input_string):
        assert split_into_words(input_string) == ["apple", "cat"]

    @pytest.mark.parametrize(
        "input_string",
        [
            ("apple cat"),
            ("apple,cat"),
            ("apple:cat"),
            ("apple;cat"),
            ("apple;:,\n\t\vcat"),
        ],
        ids=["whitespace", "comma", "colon", "semiclolon", "mixed_delimiters"],
    )
    def test_split_on_each_delimiter(self, input_string):
        assert split_into_words(input_string) == ["apple", "cat"]

    @pytest.mark.parametrize(
        "input_string",
        [
            (""),
            (" "),
            (",, \n \v : ; "),
        ],
    )
    def test_empty_and_delimiter_only_input(self, input_string):
        assert split_into_words(input_string) == []

    def test_complicated_input(self):
        """
        complecated input: mixed-delimites, mixed lowercase and uppercase, repeated delimiters
        """
        assert split_into_words(" \ndog cat,,,fIsh\vapple: CAKE :  ") == [
            "dog",
            "cat",
            "fish",
            "apple",
            "cake",
        ]

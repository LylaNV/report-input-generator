import pytest

# from reportinput.report_params import gen_params
from reportinput.report_params import split_into_words


class TestSplitIntoWords:
    """
    Unit tests for split_into_words: lowercasing and splitting based
    on supported delimiters
    """

    @pytest.mark.parametrize(
        "input_string",
        [
            ("frog"),
            ("FROG"),
            ("FrOg"),
        ],
        ids=["lowercase", "uppercase", "mixed_case"],
    )
    def test_convert_input_to_lowercase(self, input_string):
        assert split_into_words(input_string) == ["frog"]

    @pytest.mark.parametrize(
        "input_string",
        [
            ("apple cat"),
            ("apple\ncat"),
            ("apple\tcat"),
            ("apple,cat"),
            ("apple:cat"),
            ("apple;cat"),
            ("apple ;:,\n\tcat"),
        ],
        ids=["space", "newline", "tab", "comma", "colon", "semicolon", "mixed_delimiters"],
    )
    def test_split_on_supported_delimiter(self, input_string):
        assert split_into_words(input_string) == ["apple", "cat"]

    @pytest.mark.parametrize(
        "input_string",
        [
            ("uio.no"),
            ("well-known"),
            ("liliput@uio"),
        ],
        ids=["period", "hyphen", "at_sign"],
    )
    def test_do_not_split_on_unsupported_delimiter(self, input_string):
        assert split_into_words(input_string) == [input_string]

    def test_return_empty_list_for_empty_input(self):
        assert split_into_words("") == []

    def test_return_empty_list_for_delimiter_only_input(self):
        assert split_into_words("\n, : , ; ,, :\t") == []

    def test_handles_mixed_input(self):
        """
        complicated input: mixed-delimiters, mixed lowercase and uppercase,
        repeated delimiters
        """
        assert split_into_words(" \ndog cat,,,fIsh\vapple: CAKE :  ") == [
            "dog",
            "cat",
            "fish",
            "apple",
            "cake",
        ]

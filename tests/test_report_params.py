import pytest

from reportinput.report_params import gen_params, split_into_words


class TestSplitIntoWords:
    """
    Unit tests for split_into_words: lowercasing and splitting based
    on supported delimiters
    """

    def test_return_empty_list_for_empty_input(self):
        assert split_into_words("") == []

    @pytest.mark.parametrize(
        "input_string",
        [
            None,
            123,
            ["apple"],
        ],
        ids=["none", "number", "list"],
    )
    def test_raise_type_error_for_non_string_input(self, input_string):
        with pytest.raises(TypeError):
            split_into_words(input_string)

    @pytest.mark.parametrize(
        "input_string",
        [
            "frog",
            "FROG",
            "FrOg",
        ],
        ids=["lowercase", "uppercase", "mixed_case"],
    )
    def test_convert_input_to_lowercase(self, input_string):
        assert split_into_words(input_string) == ["frog"]

    @pytest.mark.parametrize(
        "input_string",
        [
            "apple cat",
            "apple\ncat",
            "apple\tcat",
            "apple\vcat",
            "apple\r\ncat",
            "apple,cat",
            "apple:cat",
            "apple;cat",
            "apple \r\n;:,\n\t\vcat",
        ],
        ids=["space", "newline", "tab", "vertical_tab", "windows_newline", "comma", "colon", "semicolon", "mixed_delimiters"],
    )
    def test_split_on_supported_delimiter(self, input_string):
        assert split_into_words(input_string) == ["apple", "cat"]

    @pytest.mark.parametrize(
        "input_string",
        [
            "uio.no",
            "well-known",
            "liliput@uio",
        ],
        ids=["period", "hyphen", "at_sign"],
    )
    def test_do_not_split_on_unsupported_delimiter(self, input_string):
        assert split_into_words(input_string) == [input_string]

    def test_return_empty_list_for_delimiter_only_input(self):
        assert split_into_words("\n, : , ; ,, :\t") == []

    def test_handles_mixed_input(self):
        """
        complicated input: mixed-delimiters, mixed lowercase and uppercase,
        repeated delimiters
        """
        assert split_into_words(" \ndog cat,,,fIsh\tapple: CAKE :  ") == [
            "dog",
            "cat",
            "fish",
            "apple",
            "cake",
        ]


class TestGenParams:
    """
    Unit tests for gen_params: finding the common words in two delimited
    strings and returning them as a unique, lowercase list.
    """

    def test_return_empty_for_no_matching_inputs(self):
        assert gen_params("apple", "orange") == []

    def test_return_empty_for_partial_matching_inputs(self):
        assert gen_params("apple", "pineapple") == []

    def test_return_list_with_one_item_for_single_matching(self):
        assert gen_params("apple, frog", "cat, apple") == ["apple"]

    def test_return_unique_list_with_one_item_for_duplicate_single_matching(self):
        assert gen_params("apple, frog, apple", "cat, apple, apple") == ["apple"]

    @pytest.mark.parametrize(
        "string1, string2",
        [
            ("", ""),
            ("cat", ""),
            ("", "cat"),
        ],
        ids=["both_empty", "second_empty", "first_empty"],
    )
    def test_return_empty_for_empty_inputs(self, string1, string2):
        assert gen_params(string1, string2) == []

    @pytest.mark.parametrize(
        "string1, string2",
        [
            (None, "apple"),
            ("apple", None),
            (123, "apple"),
            (["apple"], "apple"),
        ],
        ids=["first_none", "second_none", "first_number", "list"],
    )
    def test_raise_type_error_for_conditions_with_non_string_input(self, string1, string2):
        with pytest.raises(TypeError):
            gen_params(string1, string2)

    @pytest.mark.parametrize(
        "string1, string2",
        [
            ("frog", "frog"),
            ("FROG", "FROG"),
            ("FrOg", "fRog"),
        ],
        ids=["both_lowercase", "both_uppercase", "mixed_upper_and_lower_case"],
    )
    def test_return_lowercase_list_of_matching_elements_regardless_of_input_case(self, string1, string2):
        assert gen_params(string1, string2) == ["frog"]

    def test_handles_combined_input_conditions(self):
        """
        combined input conditions: repeated matching, partial match, mixed-delimiters,
        mixed lowercase and uppercase, consecutive delimiters, first and last spaces
        """
        assert sorted(
            gen_params(
                "MIlk, ;cat:orange:, banana, apple cAt \nFISH",
                "   cat ::orAnge, CAT applepie \tmilk ",
            )
        ) == ["cat", "milk", "orange"]

    def test_example_from_requirements(self):
        assert sorted(
            gen_params(
                "Dog,caTfish,Frog,FIsh,apple  ,    Monkey,appLe,fox",
                "Frog  apple    fox cat fish fish",
            )
        ) == ["apple", "fish", "fox", "frog"]

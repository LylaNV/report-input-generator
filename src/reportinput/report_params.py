def gen_params(a: str, b: str) -> list[str]:
    """
    This is just a stub to get you started. Please change anything to improve.
    """

    return list(set(split_into_words(a)) & set(split_into_words(b)))


def split_into_words(input_string: str) -> list[str]:
    """
    Split the input string into lowercase elements using whitespace,
    commas, semicolons, and colons as delimiters.
    """

    delimiters = [",", ":", ";"]

    input_string = input_string.lower()

    for delimiter in delimiters:
        input_string = input_string.replace(delimiter, " ")

    return input_string.split()

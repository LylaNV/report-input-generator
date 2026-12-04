def gen_params(a: str, b: str) -> list[str]:
    """
    Return a list of unique lowercase strings common to the two inputs.
    """
    if not isinstance(a, str) or not isinstance(b, str):
        raise TypeError("gen_params expects two strings")

    return list(set(split_into_words(a)) & set(split_into_words(b)))


def split_into_words(input_string: str) -> list[str]:
    """
    Split the input string into lowercase elements using whitespace,
    commas, semicolons, and colons as delimiters.
    """
    if not isinstance(input_string, str):
        raise TypeError("split_into_words expectes a string")

    delimiters = [",", ":", ";"]

    input_string = input_string.lower()

    for delimiter in delimiters:
        input_string = input_string.replace(delimiter, " ")

    return input_string.split()

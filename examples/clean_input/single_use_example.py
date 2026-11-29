import clean_input as ci


if __name__ == "__main__":
    """
    Transformations can be applied individually.
    """
    print("Single Use Example:")

    text = "Craig 19"

    print(f"\tText: '{text}'")
    print(f"\tAlpha: '{ci.Alpha.transform(text)}'")
    print(f"\tRemoveWhitespace: '{ci.RemoveWhitespace.transform(text)}'")
    print(f"\tUppercase: '{ci.Uppercase.transform(text)}'")
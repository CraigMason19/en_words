"""
Single Use Example:

Text:
        'Yo, Craig 19'

Alpha:
        'Yo Craig '

RemoveWhitespace:
        'Yo,Craig19'

Uppercase:
        'YO, CRAIG 19'

VowelStrip (allow_y=False):
        ', Crg 19'
"""

import clean_input as ci


if __name__ == "__main__":
    """
    Transformations can be applied individually.
    """
    print("Single Use Example:")

    text = "Yo, Craig 19"

    print(f"\nText:")
    print(f"\t'{text}'")

    print(f"\nAlpha:")
    print(f"\t'{ci.Alpha().transform(text)}'")

    print(f"\nRemoveWhitespace:")
    print(f"\t'{ci.RemoveWhitespace().transform(text)}'")

    print(f"\nUppercase:")
    print(f"\t'{ci.Uppercase().transform(text)}'")

    print(f"\nVowelStrip (allow_y=False):")
    print(f"\t'{ci.VowelStrip(allow_y=False).transform(text)}'")      
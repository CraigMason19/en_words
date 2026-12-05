"""
Pipeline Example:

Text:
        'Hello,  WORLD!  123 :)'

Transformed:'
        'hello world 123'

Transformed All:
        '['hello', 'world', '123', '']'
"""

import clean_input as ci


if __name__ == "__main__":
    """
    Transformations applied together.
    """
    print("Pipeline Example:")
    
    transformations = [
        # ci.Alpha(),
        ci.Alphanumeric(),
        # ci.RemoveWhitespace(),
        # ci.Uppercase(),
        ci.Lowercase(),
        ci.NormalizeWhitespace(),
        ci.RemovePunctuation(),
    ]

    pipeline = ci.TransformationPipeline(transformations)

    text = "Hello,  WORLD!  123 :)"
    print(f"\nText:")
    print(f"\t'{text}'")

    transformed = pipeline.transform(text)
    print(f"\nTransformed:'")
    print(f"\t'{transformed}'")

    transformed = pipeline.transform_all(text.split())
    print(f"\nTransformed All:")
    print(f"\t'{transformed}'")
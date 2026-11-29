import clean_input as ci


def pipeline_example():
    print("Pipeline Example:")
    
    transformations = [
        ci.Alpha(),
        # ci.Alphanumeric(),
        # ci.RemoveWhitespace(),
        # ci.Uppercase(),
        ci.Lowercase(),
        ci.NormalizeWhitespace(),
        ci.RemovePunctuation(),
    ]

    pipeline = ci.TransformationPipeline(transformations)

    text = "Hello,  WORLD!  123 "
    print(f"\tText: {text}")

    transformed = pipeline.transform(text)
    print(f"\tTransformed: '{transformed}'")

    transformed = pipeline.transform_all(text.split())
    print(f"\tTransformed: '{transformed}'")


def single_usage_example():
    """
    Transformations can be applied individually
    """
    print("Single Usage Example:")

    text = "Craig 19"

    print(f"\tText: {text}")
    # print(f"\tAlpha: {ci.Alpha.transform(text)}")
    # print(f"\tUppercase: {ci.Uppercase.transform(text)}")
    # print(f"\tRemoveWhitespace: {ci.RemoveWhitespace.transform(text)}")


if __name__ == "__main__":
    # pipeline_example()
    print()
    single_usage_example()
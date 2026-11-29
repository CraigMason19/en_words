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
    print(f"\tText: '{text}'")

    transformed = pipeline.transform(text)
    print(f"\tTransformed: '{transformed}'")

    transformed = pipeline.transform_all(text.split())
    print(f"\tTransformed All: {transformed}")
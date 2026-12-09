import unittest

import clean_input as ci


class TestTransformationStringRepresentation(unittest.TestCase):
    def test_str_of_derived_class(self):
        t = ci.Alphanumeric()
        result = str(t)
        expected = "Alphanumeric"

        self.assertEqual(result, expected)

    def test_repr_of_derived_class(self):
        t = ci.Alphanumeric()
        result = repr(t)
        expected = "Alphanumeric()"

        self.assertEqual(result, expected)

    def test_repr_of_derived_class_includes_parameters(self):
        t = ci.VowelStrip()
        result = repr(t)
        expected = "VowelStrip(allow_y=True)"

        self.assertEqual(result, expected)


class TestAlpha(unittest.TestCase):
    def test_strips_numbers(self):
        text = "Hello123"
        result = ci.Alpha().transform(text)
        expected = "Hello"

        self.assertEqual(result, expected)

    def test_strips_punctuation(self):
        text = "Hello!!!!###;"
        result = ci.Alpha().transform(text)
        expected = "Hello"

        self.assertEqual(result, expected)

    def test_spaces_are_not_stripped(self):
        text = "Hello ;"
        result = ci.Alpha().transform(text)
        expected = "Hello "

        self.assertEqual(result, expected) 

    def test_other_whitespace_is_stripped(self):
        text = "Hello\tWorld\n!"
        result = ci.Alpha().transform(text)
        expected = "HelloWorld"

        self.assertEqual(result, expected)


class TestAlphanumeric(unittest.TestCase):
    def test_doesnt_strip_numbers(self):
        text = "Hello 123"
        result = ci.Alphanumeric().transform(text)
        expected = "Hello 123"

        self.assertEqual(result, expected)

    def test_strips_punctuation(self):
        text = "Hello!!!!###;"
        result = ci.Alphanumeric().transform(text)
        expected = "Hello"

        self.assertEqual(result, expected)

    def test_spaces_are_not_stripped(self):
        text = "Hello ;"
        result = ci.Alphanumeric().transform(text)
        expected = "Hello "

        self.assertEqual(result, expected) 


class TestLowercase(unittest.TestCase):
    def test_doesnt_strip_numbers(self):
        text = "Hello 123"
        result = ci.Lowercase().transform(text)
        expected = "hello 123"

        self.assertEqual(result, expected)

    def test_doesnt_strip_punctuation(self):
        text = "HelLO!!!!###;"
        result = ci.Lowercase().transform(text)
        expected = "hello!!!!###;"

        self.assertEqual(result, expected)

    def test_spaces_are_not_stripped(self):
        text = "Hello WORLD"
        result = ci.Lowercase().transform(text)
        expected = "hello world"

        self.assertEqual(result, expected) 


class TestNormalizeWhitespace(unittest.TestCase):
    def test_multiple_spaces_reduced(self):
        text = "Hello    World          #19!"
        result = ci.NormalizeWhitespace().transform(text)
        expected = "Hello World #19!"

        self.assertEqual(result, expected)

    def test_mixed_whitespace_is_normalized(self):
        text = "Hello\t \nWorld"
        result = ci.NormalizeWhitespace().transform(text)
        expected = "Hello World"

        self.assertEqual(result, expected)

    def test_leading_and_trailing_whitespace_is_removed(self):
        text = "\t Hello World \n"
        result = ci.NormalizeWhitespace().transform(text)
        expected = "Hello World"

        self.assertEqual(result, expected)


class TestRemovePunctuation(unittest.TestCase):
    def test_punctuation_removed(self):
        text = "Hello World, #19!"
        result = ci.RemovePunctuation().transform(text)
        expected = "Hello World 19"

        self.assertEqual(result, expected)


class TestRemoveWhitespace(unittest.TestCase):
    def test_whitespace_removed(self):
        text = "Hello World,           #19  !!!!!"
        result = ci.RemoveWhitespace().transform(text)
        expected = "HelloWorld,#19!!!!!"

        self.assertEqual(result, expected)

    def test_mixed_whitespace_removed(self):
        text = "Hello\tWorld\n 123"
        result = ci.RemoveWhitespace().transform(text)
        expected = "HelloWorld123"

        self.assertEqual(result, expected)


class TestTitle(unittest.TestCase):
    def test_transforms_first_letters(self):
        text = "hello world"
        result = ci.Title().transform(text)
        expected = "Hello World"

        self.assertEqual(result, expected)

    def test_already_titled_is_the_same(self):
        text = "Hello World"
        result = ci.Title().transform(text)
        expected = "Hello World"

        self.assertEqual(result, expected)

    def test_capitalize_alias(self):
        text = "hello world"
        result = ci.Capitalize().transform(text)
        expected = "Hello World"

        self.assertEqual(result, expected)


class TestTitleFirst(unittest.TestCase):
    def test_transforms_first_letter_only(self):
        text = "hello world"
        result = ci.TitleFirst().transform(text)
        expected = "Hello world"

        self.assertEqual(result, expected)

    def test_already_titled_is_the_same(self):
        text = "Hello world"
        result = ci.TitleFirst().transform(text)
        expected = "Hello world"

        self.assertEqual(result, expected)

    def test_capitalize_first_alias(self):
        text = "hello world"
        result = ci.CapitalizeFirst().transform(text)
        expected = "Hello world"

        self.assertEqual(result, expected)


class TestUppercase(unittest.TestCase):
    def test_doesnt_strip_numbers(self):
        text = "Hello 123"
        result = ci.Uppercase().transform(text)
        expected = "HELLO 123"

        self.assertEqual(result, expected)

    def test_doesnt_strip_punctuation(self):
        text = "HelLO!!!!###;"
        result = ci.Uppercase().transform(text)
        expected = "HELLO!!!!###;"

        self.assertEqual(result, expected)

    def test_spaces_are_not_stripped(self):
        text = "Hello WORLD"
        result = ci.Uppercase().transform(text)
        expected = "HELLO WORLD"

        self.assertEqual(result, expected) 


class TestVowelStrip(unittest.TestCase):
    def test_doesnt_strip_numbers(self):
        text = "Hello 123"
        result = ci.VowelStrip().transform(text)
        expected = "Hll 123"

        self.assertEqual(result, expected)

    def test_doesnt_strip_punctuation(self):
        text = "Hello!!!!###;"
        result = ci.VowelStrip().transform(text)
        expected = "Hll!!!!###;"

        self.assertEqual(result, expected)

    def test_spaces_are_not_stripped(self):
        text = "Hello WORLD"
        result = ci.VowelStrip().transform(text)
        expected = "Hll WRLD"

        self.assertEqual(result, expected)

    def test_allow_y_is_true(self):
        text = "Yes, you can!"
        result = ci.VowelStrip(allow_y=True).transform(text)
        expected = "Ys, y cn!"

        self.assertEqual(result, expected)

    def test_allow_y_is_false(self):
        text = "Yes, you can!"
        result = ci.VowelStrip(allow_y=False).transform(text)
        expected = "s,  cn!"

        self.assertEqual(result, expected)


class TestTransformationPipeline(unittest.TestCase):
    def test_correct_usage(self):
        ts = [ci.Uppercase(), ci.Alpha()] 
        p = ci.TransformationPipeline(ts)

        text = "abc 123"
        result = p.transform(text)
        expected = "ABC "

        self.assertEqual(result, expected)

    def test_incorrect_pipeline_stage_raises_type_error(self):
        with self.assertRaises(TypeError):
            class foo():
                ... 
            
            ts = [ci.Uppercase(), ci.Alpha(), foo()] 
            p = ci.TransformationPipeline(ts)

    def test_empty_pipeline_returns_a_copy_of_the_input(self):
        p = ci.TransformationPipeline()

        text = "Hello 123!"
        result = p.transform(text)
        expected = text

        self.assertEqual(result, expected)


class TestTransformationPipelineTransform(unittest.TestCase):
    def test_correct_usage(self):
        ts = [ci.Uppercase(), ci.Alpha(), ci.RemoveWhitespace()] 
        p = ci.TransformationPipeline(ts)

        input = "Hello world 123"
        result = p.transform(input)
        expected = "HELLOWORLD"

        self.assertEqual(result, expected)

    def test_not_a_string_raises_type_error(self):
        with self.assertRaises(TypeError):
            ts = [ci.Uppercase(), ci.Alpha()] 
            p = ci.TransformationPipeline(ts)
            p.transform(5)


class TestTransformationPipelineTransformAll(unittest.TestCase):
    def test_correct_usage(self):
        ts = [ci.Uppercase(), ci.Alpha(), ci.RemoveWhitespace()] 
        p = ci.TransformationPipeline(ts)

        inputs = ["Hello world", "abc123"]
        result = p.transform_all(inputs)
        expected = ["HELLOWORLD", "ABC"]

        self.assertEqual(result, expected)

    def test_not_a_list_raises_type_error(self):
        with self.assertRaises(TypeError):
            ts = [ci.Uppercase(), ci.Alpha()] 
            p = ci.TransformationPipeline(ts)
            p.transform_all(("foo", "bar"))

    def test_non_string_list_item_raises_type_error(self):
        ts = [ci.Uppercase()]
        p = ci.TransformationPipeline(ts)

        with self.assertRaises(TypeError):
            p.transform_all(["hello", 5])


class TestTransformationPipelineStringRepresentation(unittest.TestCase):
    def test_repr(self):
        ts = [ci.Uppercase(), ci.Alpha()] 
        p = ci.TransformationPipeline(ts)

        result = repr(p)
        expected = "TransformationPipeline([Uppercase(), Alpha()])"

        self.assertEqual(result, expected)

    def test_repr_same_as_str(self):
        ts = [ci.Uppercase(), ci.Alpha()] 
        p = ci.TransformationPipeline(ts)

        self.assertEqual(repr(p), str(p))


if __name__ == '__main__': # pragma: no cover
    unittest.main()
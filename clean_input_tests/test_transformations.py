import unittest

import clean_input as ci 


class TestAlpha(unittest.TestCase):
    def test_strips_numbers(self):
        text = "Hello123"
        result = ci.Alpha.transform(text)
        expected = "Hello"

        self.assertEqual(result, expected)

    def test_strips_punctuation(self):
        text = "Hello!!!!###;"
        result = ci.Alpha.transform(text)
        expected = "Hello"

        self.assertEqual(result, expected)

    def test_spaces_are_not_stripped(self):
        text = "Hello ;"
        result = ci.Alpha.transform(text)
        expected = "Hello "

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


class TestTransformationStringRepresentation(unittest.TestCase):
    def test_repr(self):
        ts = [ci.Uppercase(), ci.Alpha()] 
        p = ci.TransformationPipeline(ts)

        result = repr(p)
        expected = "TransformationPipeline([Uppercase, Alpha])"

        self.assertEqual(result, expected)

    def test_repr_same_as_str(self):
        ts = [ci.Uppercase(), ci.Alpha()] 
        p = ci.TransformationPipeline(ts)

        self.assertEqual(repr(p), str(p))

if __name__ == '__main__': # pragma: no cover
    unittest.main()
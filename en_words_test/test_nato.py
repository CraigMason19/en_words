import unittest

from en_words.NATO import Nato


class TestNatoFromWord(unittest.TestCase):
    def test_mixed_case(self):
        result = Nato.from_word("HeLLo")
        expected = 'Hotel Echo Lima Lima Oscar'

        self.assertEqual(result, expected)

    def test_used_phonetic_alphabet(self):
        result = Nato.from_word("Hello", phonetic=True)
        expected = 'Hoh-tel Eck-oh Lee-mah Lee-mah Oss-cah'

        self.assertEqual(result, expected)

    def test_spaces_removed(self):
        result = Nato.from_word("HeLLo")
        expected = 'Hotel Echo Lima Lima Oscar'

        self.assertEqual(result, expected)

    def test_punctuation_removed(self):
        result = Nato.from_word("HeLLo!!!!!!!!!!!!!")
        expected = 'Hotel Echo Lima Lima Oscar'

        self.assertEqual(result, expected)

    def test_numbers_are_not_removed(self):
        result = Nato.from_word("HeLLo 1 99")
        expected = 'Hotel Echo Lima Lima Oscar One Nine Nine'

        self.assertEqual(result, expected)


class TestNatoFromAcronymAlias(unittest.TestCase):
    def test_with_out_punctuation(self):
        result = Nato.from_word("NATO")
        expected = 'November Alpha Tango Oscar'

        self.assertEqual(result, expected)

    def test_with_punctuation(self):
        result = Nato.from_word("N.A.T.O.")
        expected = 'November Alpha Tango Oscar'

        self.assertEqual(result, expected)


class TestNatoToSentence(unittest.TestCase):
    def test_valid_words(self):
        result = Nato.to_sentence(['Hotel', 'Echo', 'Lima', 'Lima', 'Oscar'])
        expected = 'H as in Hotel, E as in Echo, L as in Lima, L as in Lima, O as in Oscar.'

        self.assertEqual(result, expected)
 
    def test_words_and_numbers(self):
        result = Nato.to_sentence(['Oscar', 'Echo', 'One', 'Nine'])
        expected = 'O as in Oscar, E as in Echo, O as in One, N as in Nine.'

        self.assertEqual(result, expected)

    def test_lower_case_word_raises_value_error(self):
        with self.assertRaises(ValueError):
            Nato.to_sentence(['oscar'])

    def test_word_not_int_dictionary(self):
        with self.assertRaises(ValueError):
            Nato.to_sentence(['foo'])


class TestNatoToList(unittest.TestCase):
    def test_returns_list(self):
        result = Nato.to_list("Hey")
        
        self.assertIsInstance(result, list)

    def test_returns_list_of_str(self):
        result = Nato.to_list("Hey")

        for _ in result:
            self.assertIsInstance(_, str)

    def test_letters_and_numbers_are_returned(self):
        text = "Hello, World 19!!"
        result = Nato.to_list(text)
        expected = [
            "Hotel", "Echo", "Lima", "Lima", "Oscar", 
            "Whiskey", "Oscar", "Romeo", "Lima", "Delta",
            "One", "Nine"
        ]

        self.assertEqual(result, expected)
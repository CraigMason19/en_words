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

    def test_numbers_removed(self):
        result = Nato.from_word("HeLLo!!!!!!!!!!!!!")
        expected = 'Hotel Echo Lima Lima Oscar'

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
"""
NATO.py
-------

Provides useful helper functions for working with the NATO alphabet
 
https://www.nato.int/en/about-us/nato-history/history-by-theme/symbols-of-nato/nato-phonetic-alphabet
"""

import clean_input as ci

class Nato:
    INVALID_TOKEN_DELIMINATOR = "_"
    SPACE_TOKEN = "(space)"

    LOOKUP: dict[str, str] = {
        '0': 'Zero',
        '1': 'One',
        '2': 'Two',
        '3': 'Three',
        '4': 'Four',
        '5': 'Five',
        '6': 'Six',
        '7': 'Seven',
        '8': 'Eight',
        '9': 'Nine',

        'A': 'Alpha',
        'B': 'Bravo',
        'C': 'Charlie',
        'D': 'Delta',
        'E': 'Echo',
        'F': 'Foxtrot',
        'G': 'Golf',
        'H': 'Hotel',
        'I': 'India',
        'J': 'Juliett',
        'K': 'Kilo',
        'L': 'Lima',
        'M': 'Mike',
        'N': 'November',
        'O': 'Oscar',
        'P': 'Papa',
        'Q': 'Quebec',
        'R': 'Romeo',
        'S': 'Sierra',
        'T': 'Tango',
        'U': 'Uniform',
        'V': 'Victor',
        'W': 'Whiskey',
        'X': 'X-ray',
        'Y': 'Yankee',
        'Z': 'Zulu',
    }

    PHONETIC_LOOKUP: dict[str, str] = {
        '0': 'Zee-ro',
        '1': 'Wun',
        '2': 'Too',
        '3': 'Tree',
        '4': 'Fow-er',
        '5': 'Fife',
        '6': 'Six',
        '7': 'Sev-en',
        '8': 'Ait',
        '9': 'Nin-er',

        'A': 'Al-fah',
        'B': 'Brah-voh',
        'C': 'Char-lee',
        'D': 'Dell-tah',
        'E': 'Eck-oh',
        'F': 'Foks-trot',
        'G': 'Golf',
        'H': 'Hoh-tel',
        'I': 'In-dee-ah',
        'J': 'Jew-lee-ett',
        'K': 'Key-loh',
        'L': 'Lee-mah',
        'M': 'Mike',
        'N': 'No-vem-ber',
        'O': 'Oss-cah',
        'P': 'Pah-pah',
        'Q': 'Keh-beck',
        'R': 'Row-me-oh',
        'S': 'See-air-rah',
        'T': 'Tang-go',
        'U': 'You-nee-form',
        'V': 'Vic-tah',
        'W': 'Wiss-key',
        'X': 'Ecks-ray',
        'Y': 'Yang-key',
        'Z': 'Zoo-loo'
    }


    @staticmethod
    def from_word(word: str, phonetic: bool=False) -> str:
        """
        Converts a word into it's NATO representation.

        NOTE: Only letters and numbers are in the NATO lookup dictionaries. Other
        characters are ignored.

        Examples:
            >>> Nato.from_word("Hello")
            'Hotel Echo Lima Lima Oscar'

            >>> Nato.from_word("Hello", phonetic=True)
            'Hoh-tel Eck-oh Lee-mah Lee-mah Oss-cah'

            >>> Nato.from_word("Hello, world 19!!")
            'Hotel Echo Lima Lima Oscar One Nine'

        Args:
            word (str):
                The word to translate into NATO words.
            phonetic (bool):
                Whether to use the phonetic NATO alphabet or not.

        Returns:
            str:
                A space separated string containing the matching NATO words.
        """
        lookup = Nato.PHONETIC_LOOKUP if phonetic else Nato.LOOKUP

        p = ci.TransformationPipeline([
            ci.RemovePunctuation(),
            ci.RemoveWhitespace(),
            ci.Uppercase(),
        ])
        clean_input = p.transform(word)

        return ' '.join(lookup.get(ch, ch) for ch in clean_input)


    from_acronym = from_word  # alias


    @staticmethod
    def to_sentence(nato_words: list[str]) -> str:
        """
        Returns a string representing a English sentence with letters and their
        corresponding NATO words. Words are comma separated with a full stop at
        the end.

        Words in `nato_words` should be in their capitalized form. e.g. "Hotel" 
        rather than "hotel".

        NOTE: Only letters and numbers are in the NATO lookup dictionaries. Other 
        characters are ignored.

        Example:
            >>> to_nato_sentence(['Hotel', 'Echo', 'Lima', 'Lima', 'Oscar'])
            'H as in Hotel, E as in Echo, L as in Lima, L as in Lima, O as in Oscar, H as in Hotel'
        
        Args:
            nato_words (list[str]):
                A list of NATO words, in their capitalized form.

        Raises:
            ValueError:
                If any of the words in `nato_words` are not found in the NATO 
                lookup dictionaries.

        Returns:
            str:
                A string representing a English sentence with letters and their 
                corresponding NATO words. 
        """
        sentence = []

        for word in nato_words:
            if word in Nato.LOOKUP.values() or word in Nato.PHONETIC_LOOKUP.values():
                sentence.append(f"{word[0]} as in {word}")

            else:
                raise ValueError(f"Value not found in NATO lookup dicts: '{word}'") 

        return ', '.join(sentence) + "."


    @staticmethod
    def to_list(text: str, phonetic: bool=False) -> list[str]:
        """
        Extracts all valid NATO words from a string and returns them as a list.

        NOTE: Only letters and numbers are in the NATO lookup dictionaries. Other
        characters are ignored.

        Examples:
            >>> Nato.to_list("Hello 19")
            ['Hotel', 'Echo', 'Lima', 'Lima', 'Oscar', 'One', 'Nine']

        Args:
            word (str):
                The word to translate into NATO words.
            phonetic (bool):
                Whether to use the phonetic NATO alphabet or not.

        Returns:
            list[str]:
        """
        nato_words = Nato.from_word(text, phonetic)

        return nato_words.split()
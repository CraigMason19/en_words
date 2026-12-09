"""
transformations.py
------------------

Provides a customizable pipeline and various transformations for changing or 
normalizing strings.

Example:
	>>> import clean_input as ci
    >>> ci.Uppercase.transform("Hello, World #19!")
    'HELLO, WORLD #19!'

    >>> ts = [ci.Uppercase()]
    >>> p = ci.TransformationPipeline(ts)
    >>> ws = ["Hello, ", "World!"]
    >>> p.transform_all(ws)
    ['HELLO, ', 'WORLD!']

Globals:
    SPACE (str): 
        The space character.
    NUMBERS (str):
        The numbers 0-9 as a string.
    VOWELS (str):
        The vowels A, E, I, O, U as a string.
    VOWELS_WITH_Y (str):
        The vowels A, E, I, O, U, Y as a string.
        
Classes:
    Transformation:
        A abstract baseclass that is the contract for derived transformations.

    TransformationPipeline: 
        Represents a pipeline to apply multiple transformations to a string. 
"""

import string

from abc import ABC, abstractmethod


SPACE = " "
NUMBERS = "0123456789"
VOWELS = "AEIOU"
VOWELS_WITH_Y = "AEIOUY"


# region Transformations

class Transformation(ABC):
    """
    Abstract base class for input transformations.

    Subclasses must implement `transform()`, accepting a string
    and returning its transformed representation.
    """
    @abstractmethod
    def transform(self, text: str) -> str:
        """
        Transform the supplied text.

        Args:
            text (str):
                The input string to transform.

        Returns:
            str:
                A transformed string.
        """
        ...

    def __str__(self):
        """
        Return the name of the transformation class without parameters.

        Returns:
            str:
                The transformation class name.
        """
        return f"{self.__class__.__name__}"
    
    def __repr__(self):
        """
        Return the name of the transformation class with parameters.

        Returns:
            str:
                The transformation class name and parameters.
        """
        return f"{self.__class__.__name__}({', '.join(f'{k}={v}' for k, v in self.__dict__.items())})"


class Alpha(Transformation):
    """
    Retains ASCII characters and spaces, removing all other characters.

    Character case is preserved.

    Examples:
        >>> Alpha.transform("Hello, World!")
        'Hello World'
        >>> Alpha.transform("ABC 123 xyz")
        'ABC  xyz'
    """
    def transform(self, text: str) -> str:
        charset = string.ascii_lowercase + SPACE

        return ''.join([ch for ch in text if ch.lower() in charset])

    
class Alphanumeric(Transformation):
    """
    Retains ASCII characters, numbers and spaces, removing all other characters.

    Character case is preserved.

    Examples:
        >>> Alphanumeric.transform("Hello, World #19!")
        'Hello World 19'
        >>> Alphanumeric.transform("ABC 123 xyz")
        'ABC 123 xyz'
    """
    def transform(self, text: str) -> str:
        charset = string.ascii_lowercase + NUMBERS + SPACE

        return ''.join([ch for ch in text if ch.lower() in charset])
    

class Lowercase(Transformation):
    """
    Converts all letter characters in the string to lowercase.

    Examples:
        >>> Lowercase.transform("Hello, World #19!")
        'hello, world #19!'
    """

    def transform(self, text: str) -> str:
        return text.lower()


class NormalizeWhitespace(Transformation):
    """
    Collapses runs of whitespace into a single space.

    Examples:
        >>> NormalizeWhitespace.transform("Hello    World          #19!")
        'Hello World #19!'
    """
    def transform(self, text: str) -> str:
        return SPACE.join(text.split())
    

class RemovePunctuation(Transformation):
    """
    Removes ASCII punctuation characters.

    Examples:
        >>> RemovePunctuation.transform("Hello, World #19!")
        'Hello World 19'
    """
    def transform(self, text: str) -> str:
        return text.translate(str.maketrans("", "", string.punctuation))
    

class RemoveWhitespace(Transformation):
    """
    Removes all whitespace characters.

    Examples:
        >>> RemoveWhitespace.transform("Hello, World           #19!")
        'Hello,World#19!'
    """
    def transform(self, text: str) -> str:
        return "".join(text.split())


class Title(Transformation):
    """
    Capitalize the first letter of each word. 
    
    `Capitalize` is also an alias of this function.

    Examples:
        >>> Title.transform("hello")
        'Hello'
    """
    def transform(self, text: str) -> str:
        return text.title()

Capitalize = Title # Alias


class TitleFirst(Transformation):
    """
    Capitalize the first letter of a string. 
    
    `CapitalizeFirst` is also an alias of this function.

    Examples:
        >>> TitleFirst.transform("hello world")
        'Hello world'
    """
    def transform(self, text: str) -> str:
        first = text[0].upper()

        return first + text[1:]

CapitalizeFirst = TitleFirst # Alias


class Uppercase(Transformation):
    """
    Converts all letter characters in the string to uppercase.

    Examples:
        >>> Uppercase.transform("Hello, World #19!")
        'HELLO, WORLD #19!'
    """
    def transform(self, text: str) -> str:
        return text.upper()


class VowelStrip(Transformation):
    """
    Removes all vowels (either case) from a string.
    
    Optionally can decide if 'y' is a vowel or not as 'y' is referred to as a 
    semi-vowel. This is because it can be a vowel or a consonant sound 
    depending on the word.

    Examples:
        >>> VowelStrip().transform("Yes, you can!")
        'Ys, y cn!'
        >>> VowelStrip(True).transform("Yes, you can!")
        'Ys, y cn!'
        >>> VowelStrip(allow_y=False).transform("Yes, you can!")
        's,  cn!'
    """
    def __init__(self, allow_y: bool=True) -> None:
        """
        Initializes the VowelStrip transformation.
        
        Args:
            allow_y (bool):
                Whether or not 'y' counts as a vowel.
        """
        self.allow_y = allow_y

    def transform(self, text: str) -> str:
        vowels = VOWELS if self.allow_y else VOWELS_WITH_Y
        return ''.join([ch for ch in text if ch.upper() not in vowels])

#endregion


#region Pipeline

class TransformationPipeline:
    """
    A pipeline that applies various transformations to a string as it passes through. 

    Attributes:
        transformations (list[Transformation]):
            A list of transformations to apply to strings passing through the pipeline.
    """

    def __init__(self, transformations: list[Transformation] | None=None) -> None:
        """
        Creates a pipeline with a series of transformations.

        Args:
            transformations: list[Transformation] | None:
                A list of transformations to apply to strings passing through the pipeline.
                Default is None, so the string will be the same as when it entered.

        Raises:
            TypeError:
                If any of the pipeline stages are not of `Transformation` type.          
        """
        self.transformations = list(transformations) if transformations is not None else []

        for t in self.transformations:
            if not isinstance(t, Transformation):
                raise TypeError(f"Every pipeline stage must be a `Transformation`. '{repr(t)}'")
        

    def transform(self, text: str) -> str:
        """
        Transform a string through the various transformations in the pipeline.

        Examples:
            >>> import clean_input as ci
            
            >>> ts = [ci.Uppercase()]
            >>> p = ci.TransformationPipeline(ts)
            >>> p.transform("Hello, World!")
            'HELLO, WORLD!'

        Args:
            text (str):
                The string to transform

        Raises:
            TypeError:
                If the `text` argument supplied is not a string.

        Returns:
            str:
                The final output from all the combined transformations. 
        """
        if not isinstance(text, str):
            raise TypeError("Pipeline input must be a string.")

        for t in self.transformations:
            text = t.transform(text)

        return text


    def transform_all(self, texts: list[str]) -> list[str]:
        """
        Transforms each string in a list through the various transformations in the pipeline.

        Examples:
            >>> import clean_input as ci

            >>> ts = [ci.Uppercase()]
            >>> p = ci.TransformationPipeline(ts)
            >>> ws = ["Hello, ", "World!"]
            >>> p.transform_all(ws)
            ['HELLO, ', 'WORLD!']

        Args:
            texts (list[str]):
                A list of strings to transform at once.

        Raises:
            TypeError:
                If the `texts` input is not a list.

        Returns:
            list[str]:
                A list containing the transformed result for each input string.
        """
        if not isinstance(texts, list):
            raise TypeError("Pipeline input must be a list of strings.")

        return [self.transform(text) for text in texts]


    def __repr__(self):
        """
        Return a readable representation of the pipeline.

        Example:
            >>> ts = [ci.Uppercase(), ci.RemoveWhitespace()]
            >>> print(ci.TransformationPipeline(ts))
            'TransformationPipeline([Uppercase, RemoveWhitespace])'

        Returns:
            str:
                The pipeline class name and its ordered transformations.
        """
        return f"TransformationPipeline({self.transformations})"
        
#endregion
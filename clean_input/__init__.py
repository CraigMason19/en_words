"""
clean_input
-----------

Provides tools for cleaning & transforming input text.

Modules:
    transformations: 
	    Provides a transformation pipeline class along with various 
        transformations.
"""
from . import transformations

from .transformations import (
    Transformation,

    Alpha,
    Alphanumeric,
    Capitalize,
    CapitalizeFirst,
    Lowercase,
    NormalizeWhitespace,
    RemovePunctuation,
    RemoveWhitespace,
    Title,
    TitleFirst,
    Uppercase,
    VowelStrip,

    TransformationPipeline,
)
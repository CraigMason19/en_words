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
    Lowercase,
    NormalizeWhitespace,
    RemovePunctuation,
    RemoveWhitespace,
    Uppercase,
    VowelStrip,

    TransformationPipeline,
)
"""simcheck - assignment similarity & code plagiarism evidence toolkit.

Scores produced by this package are *evidence for a human reviewer*,
never an automatic verdict of misconduct.
"""
__version__ = "1.0.0"

from .text import tokenize_text, quoted_spans, Token  # noqa: F401
from .fingerprint import (  # noqa: F401
    stable_hash, shingles, winnow, jaccard, containment, EssayFingerprinter, EssayDoc,
)
from .minhash import MinHasher, LSHIndex  # noqa: F401
from .align import align_passages, Match  # noqa: F401
from .code import CodeFingerprinter, CodeDoc, normalized_code_tokens, function_hashes  # noqa: F401

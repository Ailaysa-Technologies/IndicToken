"""Demonstrates IndicToken's text normalization capabilities.

Run this once the normalizer is implemented by contributors.
"""

from indictoken.normalize import IndicNormalizer


def main():
    normalizer = IndicNormalizer()

    # Unicode normalization
    raw = "नम\u094Dस्ते"  # Different virama representations
    normalized = normalizer.normalize(raw, language="hi")
    print(f"Raw:       {raw!r}")
    print(f"Normalized: {normalized!r}")
    print()

    # Digit normalization
    normalizer_digits = IndicNormalizer(normalize_digits=True)
    text_with_digits = "२०२६ में स्वागत है"
    print(f"With Indic digits:    {text_with_digits}")
    print(f"Digits normalized:    {normalizer_digits.normalize(text_with_digits, language='hi')}")
    print()

    # Zero-width character stripping
    text_zwc = "नमस्\u200dते दुनि\u200cया"
    print(f"Text with ZWC:    {text_zwc!r}")
    print(f"After stripping:  {normalizer.normalize(text_zwc, language='hi')!r}")


if __name__ == "__main__":
    main()

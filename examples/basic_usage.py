"""Basic usage examples for IndicToken.

Run these once the core modules are implemented by contributors.
"""

from indictoken.tokenizer import IndicTokenizer


def main():
    tokenizer = IndicTokenizer()

    # Hindi tokenization
    result = tokenizer.tokenize("नमस्ते, आप कैसे हैं?", language="hi")
    print(f"Hindi:  {result.tokens}")

    # Bengali tokenization
    result = tokenizer.tokenize("নমস্কার, আপনি কেমন আছেন?", language="bn")
    print(f"Bengali: {result.tokens}")

    # Tamil tokenization
    result = tokenizer.tokenize("வணக்கம், எப்படி இருக்கிறீர்கள்?", language="ta")
    print(f"Tamil:  {result.tokens}")

    # Auto-detect language
    result = tokenizer.tokenize("नमस्ते दुनिया")
    print(f"Auto-detected: {result.language} — {result.tokens}")

    # Batch tokenization
    texts = [
        "హలో, మీరు ఎలా ఉన్నారు?",
        "ನಮಸ್ಕಾರ, ನೀವು ಹೇಗಿದ್ದೀರಿ?",
        "નમસ્તે, તમે કેમ છો?",
    ]
    results = tokenizer.tokenize_batch(texts)
    for r in results:
        print(f"  [{r.language}] {r.tokens}")


if __name__ == "__main__":
    main()

"""Show how text is split into tokens (works offline, no API key needed)."""

import tiktoken

# "o200k_base" is the tokenizer used by newer OpenAI models (e.g. gpt-4o).
# An "encoding" = the rules + vocabulary that turn text into token IDs.
encoding = tiktoken.get_encoding("o200k_base")

texts: list[str] = [
    "Hello world",
    "Supply chain management is fun.",
    "unbelievably",
    "مرحبا بالعالم",  # Arabic: "Hello world"
    "1234567890",
]

for text in texts:
    token_ids: list[int] = encoding.encode(text)  # text -> list of numbers
    # Decode each ID back to its text piece so we can see the split.
    pieces: list[str] = [encoding.decode([tid]) for tid in token_ids]

    print(f"Text:   {text!r}")
    print(f"Tokens: {len(token_ids)}  (chars: {len(text)})")
    print(f"IDs:    {token_ids}")
    print(f"Pieces: {pieces}")
    print("-" * 50)

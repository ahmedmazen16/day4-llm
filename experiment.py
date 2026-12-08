"""Experiment with temperature and max_tokens."""

import os
import sys

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

api_key: str | None = os.getenv("GROQ_API_KEY")
model: str | None = os.getenv("MODEL")
if not api_key or not model:
    sys.exit("GROQ_API_KEY and MODEL must be set in .env")

client = OpenAI(api_key=api_key, base_url="https://api.groq.com/openai/v1", timeout=30)

PROMPT: str = "Give me a one-line slogan for a coffee shop run by supply chain students."


def ask(temperature: float, max_tokens: int) -> tuple[str, str]:
    """Send PROMPT once; return (text, finish_reason)."""
    response = client.chat.completions.create(
        model=model,
        messages=[{"role": "user", "content": PROMPT}],
        temperature=temperature,  # randomness: 0 = predictable, higher = more creative
        max_tokens=max_tokens,    # hard cap on how many tokens the model may generate
        # gpt-oss is a reasoning model: hidden "thinking" tokens count toward
        # max_tokens. "low" keeps thinking short so there's room for the answer.
        reasoning_effort="low",
    )
    choice = response.choices[0]
    return (choice.message.content or "(empty)").strip(), choice.finish_reason


# Part 1: temperature
for temp in [0.0, 1.0, 1.6]:
    print(f"\n=== temperature={temp} ===")
    for i in range(3):
        text, _ = ask(temperature=temp, max_tokens=60)
        print(f"  {i + 1}. {text}")

# Part 2: max_tokens
# finish_reason: "stop" = model finished naturally, "length" = cut off by max_tokens
for limit in [8, 100]:
    text, reason = ask(temperature=1.0, max_tokens=limit)
    print(f"\n=== max_tokens={limit} ===\n  {text}\n  finish_reason: {reason}")

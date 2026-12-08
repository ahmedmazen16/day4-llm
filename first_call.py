"""One chat completion with Groq, plus token usage and estimated OpenAI cost."""

import os
import sys

from dotenv import load_dotenv
from openai import APIConnectionError, AuthenticationError, OpenAI, RateLimitError

load_dotenv()

api_key: str | None = os.getenv("GROQ_API_KEY")
model: str | None = os.getenv("MODEL")
if not api_key or api_key == "paste-your-key-here":
    sys.exit("GROQ_API_KEY is missing in .env")
if not model:
    sys.exit("MODEL is missing in .env (e.g. MODEL=openai/gpt-oss-20b)")

# gpt-4o-mini prices in dollars per 1 million tokens (for comparison only).
INPUT_PRICE_PER_M: float = 0.15
OUTPUT_PRICE_PER_M: float = 0.60

client = OpenAI(
    api_key=api_key,
    base_url="https://api.groq.com/openai/v1",
    timeout=30,  # give up after 30 seconds instead of hanging forever
)

try:
    response = client.chat.completions.create(
        model=model,
        messages=[
            # system = instructions for HOW to behave; user = the actual question
            {"role": "system", "content": "You are a friendly tutor. Answer in 3 sentences max."},
            {"role": "user", "content": "What is a token in a large language model?"},
        ],
    )
except AuthenticationError:
    sys.exit("Authentication failed: check GROQ_API_KEY in .env.")
except RateLimitError:
    sys.exit("Rate limit hit: you sent too many requests. Wait a minute and retry.")
except APIConnectionError:
    sys.exit("Could not reach api.groq.com. Check your internet connection.")

answer: str = response.choices[0].message.content or "(empty)"
prompt_tokens: int = response.usage.prompt_tokens        # tokens we sent
completion_tokens: int = response.usage.completion_tokens  # tokens the model wrote

cost: float = (prompt_tokens * INPUT_PRICE_PER_M + completion_tokens * OUTPUT_PRICE_PER_M) / 1_000_000

print(f"Answer:\n{answer}\n")
print(f"Prompt tokens:     {prompt_tokens}")
print(f"Completion tokens: {completion_tokens}")
print(f"Cost on gpt-4o-mini would be: ${cost:.6f}")

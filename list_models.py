"""Check that the Groq API key works and list the models it can use."""

import os
import sys

from dotenv import load_dotenv
from openai import APIConnectionError, AuthenticationError, OpenAI

load_dotenv()  # reads .env and puts its values into environment variables

api_key: str | None = os.getenv("GROQ_API_KEY")
if not api_key or api_key == "paste-your-key-here":
    sys.exit("GROQ_API_KEY is missing. Put your key in .env and save the file.")

# Groq speaks the same "language" as OpenAI's API, so we only change base_url.
client = OpenAI(api_key=api_key, base_url="https://api.groq.com/openai/v1")

try:
    models = client.models.list()  # GET /models
except AuthenticationError:
    sys.exit("Authentication failed: your key is wrong or was deleted. "
             "Create a new key at https://console.groq.com/keys and update .env.")
except APIConnectionError:
    sys.exit("Could not reach api.groq.com. Check your internet connection, "
             "VPN, or whether your network blocks the site.")

model_ids: list[str] = sorted(m.id for m in models.data)
print(f"Your key works! {len(model_ids)} models available:\n")
for model_id in model_ids:
    print(f"  {model_id}")

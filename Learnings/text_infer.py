"""
Test simple text generation using Hugging Face Inference API.
This is for checking your token, network, and API access.
"""

import os
import requests

from dotenv import load_dotenv
load_dotenv()

MODEL_ID = "gpt2"
API_URL = f"https://api-inference.huggingface.co/models/{MODEL_ID}"

def generate_text(prompt: str):
    # Get HF API token from environment
    token = os.environ.get("HF_TOKEN")
    if not token:
        raise RuntimeError("Please set HF_TOKEN environment variable.")

    headers = {"Authorization": f"Bearer {token}"}
    payload = {"inputs": prompt}

    print(f"\nSending to HF API: {prompt!r}")

    response = requests.post(API_URL, headers=headers, json=payload, timeout=60)
    response.raise_for_status()  # show error if any

    result = response.json()
    print("\n=== MODEL OUTPUT ===")
    print(result[0]["generated_text"])

if __name__ == "__main__":
    generate_text("Hello, I am learning Hugging Face. Continue this sentence:")

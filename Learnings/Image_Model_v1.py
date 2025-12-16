"""
Simple text-to-image generation using the Hugging Face Inference API.

Prerequisites:
    - Set an environment variable named HF_TOKEN with your Hugging Face API token.
      Example (Windows PowerShell):
          setx HF_TOKEN "your_token_here"

    - Install the required library:
          pip install requests

Run the script:
    python Learnings/Image_Model_v1.py

The script will generate an image file named "out.png".
"""


"""
Both attempts (runwayml/stable-diffusion-v1-5 and the tiny test model) returned 410 Gone. That means the Hugging Face public Inference API endpoints you called are not available on your current access tier. Token alone isn’t enough; these models require either a paid/pro Inference API plan or a custom endpoint you own."""



import os
import requests

from dotenv import load_dotenv
load_dotenv()


# ----------------------------------------------------------------------------
# MODEL SELECTION (fallback list). Override with HF_MODEL_ID env var.
# Note: Popular SD models may require a paid/pro Inference API plan.
# The first entry is a tiny test model that should work on the free tier.
# ----------------------------------------------------------------------------
FALLBACK_MODELS = [
    "hf-internal-testing/tiny-stable-diffusion-torch",  # tiny, for testing
    "runwayml/stable-diffusion-v1-5",                   # may need paid tier
    "stabilityai/stable-diffusion-3-medium-diffusers",  # may need paid tier
]

MODEL_ID = os.environ.get("HF_MODEL_ID") or FALLBACK_MODELS[0]

# The Hugging Face Inference API endpoint for this model
API_URL = f"https://api-inference.huggingface.co/models/{MODEL_ID}"


def generate_image(prompt: str, output_path: str = "out.png"):
    """
    Generates an image for the given text prompt using Hugging Face Inference API.

    Args:
        prompt (str): The text describing what image to generate.
        output_path (str): The file path where the resulting image will be saved.

    Raises:
        RuntimeError: If HF_TOKEN is not set in environment variables.
    """

    # -----------------------------------------------------------
    # Load the Hugging Face API Token from environment variable
    # -----------------------------------------------------------
    token = os.environ.get("HF_TOKEN")

    if not token:
        raise RuntimeError(
            "ERROR: HF_TOKEN environment variable not found.\n"
            "Please set it before running this script."
        )

    # Authorization header for HF API
    headers = {"Authorization": f"Bearer {token}"}

    # Payload sent to the API to instruct how the model should generate the image
    payload = {
        "inputs": prompt,             # User text prompt
        "parameters": {
            "num_inference_steps": 30,   # Higher = better quality, slower
            "guidance_scale": 7.5,       # Higher = more faithful to prompt
        },
    }

    # -----------------------------
    # Make request to Hugging Face
    # -----------------------------
    print(f"\nRequesting image for prompt:\n  {prompt!r}\n")

    response = requests.post(
        API_URL,
        headers=headers,
        json=payload,
        timeout=120    # Wait up to 120 seconds
    )

    # Raise an exception if the API returned an error
    try:
        response.raise_for_status()
    except requests.HTTPError as e:
        if response.status_code == 410:
            raise RuntimeError(
                f"Model endpoint returned 410 Gone for '{MODEL_ID}'.\n"
                "This model may require a paid/pro Inference API plan or your own Space endpoint.\n"
                "Options:\n"
                "  - Set HF_MODEL_ID to a model you have access to (env var)\n"
                "  - Use the tiny test model (default): hf-internal-testing/tiny-stable-diffusion-torch\n"
                "  - Deploy your own Space and call its Inference endpoint\n"
            ) from e
        raise

    # -----------------------------
    # Save the returned image bytes
    # -----------------------------
    with open(output_path, "wb") as file:
        file.write(response.content)

    print(f"Image successfully saved at: {output_path}\n")


# ----------------------------------------------------------------------------
# MAIN EXECUTION BLOCK
# ----------------------------------------------------------------------------
if __name__ == "__main__":

    prompt_text = "A cozy reading nook with warm lighting, watercolor style"

    # Call our function to generate the image
    generate_image(prompt_text, "out.png")

import torch
from transformers import pipeline


def main():
    text = "I've been waiting for a Hugging Face course my whole life."

    # Prefer GPU if available; otherwise use CPU
    device = 0 if torch.cuda.is_available() else -1


    clf = pipeline(
        "text-classification",
        model="distilbert-base-uncased-finetuned-sst-2-english",
        device=device,
    )

    print(f"Using device: {'cuda:0' if device == 0 else 'cpu'}")
    result = clf(text)
    print("Result:", result)


if __name__ == "__main__":
    main()
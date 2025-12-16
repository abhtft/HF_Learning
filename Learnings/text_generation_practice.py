"""
Hugging Face text-generation practice examples with inline explanations.

Covers:
- Quick pipeline usage
- Low-level generate() with decoding options
- Sampling vs. greedy/beam search
- Batching multiple prompts
- Forcing CPU/GPU selection


#generation learning and then fine tuning
Run:
    python Learnings/text_generation_practice.py
"""

import torch
from transformers import (
    AutoModelForCausalLM,
    AutoTokenizer,
    pipeline,
    set_seed,
)


# -----------------------------
# Config
# -----------------------------
MODEL_NAME = "gpt2"  # small, no auth needed
MAX_NEW_TOKENS = 50
DEVICE = 0 if torch.cuda.is_available() else -1  # 0 => first GPU, -1 => CPU


def demo_pipeline():
    """Quick generation via pipeline (simplest way to get text)."""
    gen = pipeline(
        "text-generation",
        model=MODEL_NAME,
        device=DEVICE,
    )
    prompt = "In a future where AI tutors guide every student,"
    outputs = gen(prompt, max_new_tokens=40, num_return_sequences=1)
    print("\n[pipeline] sample:")
    print(outputs[0]["generated_text"])


def demo_generate_greedy(tokenizer, model):
    """Deterministic greedy generation (takes the highest-prob token each step)."""
    prompt = "Space exploration is important because"
    inputs = tokenizer(prompt, return_tensors="pt").to(model.device)
    outputs = model.generate(
        **inputs,
        max_new_tokens=MAX_NEW_TOKENS,
        do_sample=False,  # greedy
    )
    text = tokenizer.decode(outputs[0], skip_special_tokens=True)
    print("\n[generate greedy] sample:")
    print(text)


def demo_generate_sampling(tokenizer, model):
    """Sampling with temperature + top-p (adds randomness)."""
    set_seed(42)
    prompt = "The secret to writing good code is"
    inputs = tokenizer(prompt, return_tensors="pt").to(model.device)
    outputs = model.generate(
        **inputs,
        max_new_tokens=MAX_NEW_TOKENS,
        do_sample=True,
        temperature=0.8,
        top_p=0.9,
        num_return_sequences=2,
    )
    print("\n[generate sampling] samples:")
    for i, out in enumerate(outputs, 1):
        print(f"{i}: {tokenizer.decode(out, skip_special_tokens=True)}")


def demo_generate_beam(tokenizer, model):
    """Beam search for more controlled completions (keeps multiple hypotheses)."""
    prompt = "A concise explanation of transformers is"
    inputs = tokenizer(prompt, return_tensors="pt").to(model.device)
    outputs = model.generate(
        **inputs,
        max_new_tokens=MAX_NEW_TOKENS,
        num_beams=4,
        early_stopping=True,
        no_repeat_ngram_size=2,
    )
    text = tokenizer.decode(outputs[0], skip_special_tokens=True)
    print("\n[generate beam search] sample:")
    print(text)


def demo_batch(tokenizer, model):
    """Generate for multiple prompts at once (padding handled automatically)."""
    prompts = [
        "Write a haiku about the ocean.",
        "Give a startup idea that uses computer vision.",
    ]
    inputs = tokenizer(prompts, return_tensors="pt", padding=True).to(model.device)
    outputs = model.generate(
        **inputs,
        max_new_tokens=30,
        do_sample=True,
        temperature=0.9,
        top_p=0.95,
    )
    print("\n[batch generation] samples:")
    for i, out in enumerate(outputs):
        print(f"- {tokenizer.decode(out, skip_special_tokens=True)}")


def main():
    print(f"Using device: {'cuda:0' if DEVICE == 0 else 'cpu'}")

    # Quick pipeline demo
    demo_pipeline()

    # Low-level generate demos
    tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)
    model = AutoModelForCausalLM.from_pretrained(MODEL_NAME)
    if DEVICE == 0:
        model = model.to("cuda")

    demo_generate_greedy(tokenizer, model)
    demo_generate_sampling(tokenizer, model)
    demo_generate_beam(tokenizer, model)
    demo_batch(tokenizer, model)


if __name__ == "__main__":
    main()


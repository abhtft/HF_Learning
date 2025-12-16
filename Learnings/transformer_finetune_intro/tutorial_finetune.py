"""
Minimal Hugging Face Transformers fine-tuning example (text classification).
Task: IMDb sentiment (binary)
Model: distilbert-base-uncased

Run:
    python tutorial_finetune.py

Results:
    - Prints eval accuracy
    - Saves model + tokenizer to ./saved-model
"""

import os
from dataclasses import dataclass
from typing import Dict, List, Union

import evaluate
import numpy as np
from datasets import load_dataset
from transformers import (
    AutoModelForSequenceClassification,
    AutoTokenizer,
    DataCollatorWithPadding,
    Trainer,
    TrainingArguments,
)


# ------------------------
# Config
# ------------------------
MODEL_NAME = "distilbert-base-uncased"
MAX_LENGTH = 256
OUTPUT_DIR = "./saved-model"


# ------------------------
# Data prep
# ------------------------
def load_and_prepare(tokenizer):
    """Load IMDb and tokenize."""
    raw_datasets = load_dataset("imdb")

    def tokenize_fn(batch):
        return tokenizer(
            batch["text"],
            truncation=True,
            padding=False,  # padding handled by data collator
            max_length=MAX_LENGTH,
        )

    tokenized = raw_datasets.map(tokenize_fn, batched=True, remove_columns=["text"])
    return tokenized


# ------------------------
# Metrics
# ------------------------
def build_compute_metrics():
    accuracy = evaluate.load("accuracy")

    def compute(eval_pred):
        logits, labels = eval_pred
        preds = np.argmax(logits, axis=-1)
        return accuracy.compute(predictions=preds, references=labels)

    return compute


# ------------------------
# Training
# ------------------------
def main():
    tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)
    tokenized = load_and_prepare(tokenizer)

    model = AutoModelForSequenceClassification.from_pretrained(
        MODEL_NAME, num_labels=2
    )

    data_collator = DataCollatorWithPadding(tokenizer=tokenizer)

    training_args = TrainingArguments(
        output_dir=OUTPUT_DIR,
        num_train_epochs=1,  # keep small for a quick demo
        per_device_train_batch_size=16,
        per_device_eval_batch_size=32,
        learning_rate=2e-5,
        weight_decay=0.01,
        evaluation_strategy="epoch",
        save_strategy="epoch",
        logging_steps=50,
        load_best_model_at_end=True,
        metric_for_best_model="accuracy",
        fp16=True if os.environ.get("USE_FP16", "1") == "1" else False,
        report_to="none",
    )

    trainer = Trainer(
        model=model,
        args=training_args,
        train_dataset=tokenized["train"],
        eval_dataset=tokenized["test"].select(range(2000)),  # subset for speed
        tokenizer=tokenizer,
        data_collator=data_collator,
        compute_metrics=build_compute_metrics(),
    )

    trainer.train()
    metrics = trainer.evaluate()
    print(f"Eval metrics: {metrics}")

    trainer.save_model(OUTPUT_DIR)
    tokenizer.save_pretrained(OUTPUT_DIR)
    print(f"Model saved to {OUTPUT_DIR}")


if __name__ == "__main__":
    main()


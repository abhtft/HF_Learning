# Hugging Face Transformers: Quickstart & Fine-Tuning Tutorial

This mini-tutorial walks you through:
- Installing prerequisites
- Loading a pretrained text-classification model
- Preparing a dataset
- Fine-tuning with `Trainer`
- Evaluating and exporting the model

## 1) Setup

```bash
# Activate your venv first
pip install transformers datasets accelerate evaluate
```

If you have a GPU and a compatible PyTorch/CUDA install, `accelerate` will detect it automatically. Otherwise training will run on CPU (slower, but works).

## 2) What you’ll build
- Model: `distilbert-base-uncased` (fast and light)
- Task: Binary sentiment classification (uses the built-in IMDb dataset)
- Script: `tutorial_finetune.py`

## 3) Run the tutorial

```bash
python tutorial_finetune.py
```

The script will:
1. Download IMDb (train/test).
2. Tokenize text.
3. Fine-tune for a small number of steps/epochs.
4. Evaluate on the test split.
5. Save the model and tokenizer to `./saved-model`.

## 4) Customize quickly

- Change the model: set `MODEL_NAME` (e.g., `bert-base-uncased`, `distilroberta-base`).
- Change dataset: swap `load_dataset("imdb")` to another text dataset (e.g., `ag_news`).
- Adjust training budget: tweak `num_train_epochs`, `per_device_train_batch_size`, or `max_steps`.

## 5) Tips for GPU vs CPU

- Use smaller batch sizes on CPU (default is modest).
- If you see CUDA errors about missing kernels, ensure your PyTorch + CUDA build matches your GPU.
- To force CPU: set `CUDA_VISIBLE_DEVICES=""` before running, or set `device_map=None` in the script.

## 6) Next steps

- Add hyperparameter search with `Trainer.hyperparameter_search`.
- Use PEFT/LoRA for faster fine-tuning on larger models.
- Try sequence-to-sequence tasks (`AutoModelForSeq2SeqLM`) or token classification.

Happy fine-tuning!


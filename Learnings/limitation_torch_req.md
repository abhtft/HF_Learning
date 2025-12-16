Great question — and **VERY important for production or Colab installs**.

Here is the **clear rule**:

---

# 🚫 **You CANNOT safely install CUDA PyTorch using requirements.txt directly.**

Why?

Because:

1. **PyPI does NOT host GPU (CUDA) wheels for torch.**
2. The correct installation requires a **custom index URL**, like:

```
--index-url https://download.pytorch.org/whl/cu121
```

If you write:

```
torch
```

in `requirements.txt` → it installs **CPU version only**.

If your project depends on GPU, this will break.

---

# ✅ **Correct way to install CUDA-enabled PyTorch in requirements.txt**

You MUST include the correct **index URL** inside requirements.txt.

Example for **CUDA 12.1**:

```
torch
torchvision
torchaudio
--extra-index-url https://download.pytorch.org/whl/cu121
```

Example for **CUDA 11.8**:

```
torch
torchvision
torchaudio
--extra-index-url https://download.pytorch.org/whl/cu118
```

This installs GPU-enabled PyTorch.

---

# 📌 **Important details**

### ✔ `--extra-index-url` means:

"First check PyPI, then also check this PyTorch server."

### ✔ You can also use:

```
--index-url https://download.pytorch.org/whl/cu121
```

But then ALL packages must come from that URL — not recommended.

---

# 🧠 **Full Example requirements.txt (Beginner-Friendly)**

### **For GPU CUDA 12.1**

```
torch
torchvision
torchaudio
--extra-index-url https://download.pytorch.org/whl/cu121

transformers>=4.57.3
datasets>=2.14.5
accelerate>=0.27.4
evaluate>=0.4.0
huggingface-hub[simple]>=0.16.4
```

### **For CPU only**

Just write:

```
torch
```

No index URL needed.

---

# 🔍 After pip install, verify PyTorch installed correctly:

```python
import torch
print(torch.__version__)
print(torch.cuda.is_available())
print(torch.version.cuda)
```

Expected for GPU:

```
True
12.1
```

Expected for CPU:

```
False
None
```

---

# ⚠ Common Mistakes Beginners Make

| Mistake                                            | Issue                             |
| -------------------------------------------------- | --------------------------------- |
| Writing only `torch` in requirements.txt           | CPU-only PyTorch gets installed   |
| Manually installing CUDA Toolkit                   | Causes version mismatch           |
| Using wrong CUDA version for your GPU driver       | CUDA error 1114 or import errors  |
| Using `--index-url` instead of `--extra-index-url` | Breaks installation of other libs |

---

# ⭐ BEST PRACTICE FOR PROJECTS (Recommended)

Add a comment on CUDA version:

```
# Install CUDA 12.1 PyTorch wheels
torch
torchvision
torchaudio
--extra-index-url https://download.pytorch.org/whl/cu121
```

Or provide two files:

* `requirements-gpu.txt`
* `requirements-cpu.txt`

---

# 🎯 Final Answer (Super Clear)

**If you put only `torch` inside requirements.txt, you will get CPU PyTorch, NOT CUDA PyTorch.**
To install CUDA version, you MUST add:

```
--extra-index-url https://download.pytorch.org/whl/cu121
```

---

If you want, tell me:

* Your GPU model
* Your CUDA version (from `nvidia-smi`)
* Your Python version

I will generate the **perfect requirements.txt** for your setup.

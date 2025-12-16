Here is a **clean, interview-oriented list of major PyTorch questions** that are commonly asked in **Data Science / ML Engineer** interviews.
I’ve grouped them into difficulty levels and added concise explanations so you can revise quickly.

---

# ✅ **BEGINNER-LEVEL PYTORCH QUESTIONS**

## **1. What is PyTorch? Why is it widely used?**

**Key points to answer:**

* Deep learning library based on *dynamic computation graphs*.
* Good for research and rapid prototyping.
* Strong GPU support, easy debugging, Pythonic.

---

## **2. What is a Tensor in PyTorch? How is it different from NumPy arrays?**

**Expected answer:**

* Multidimensional array similar to NumPy.
* **Differences:**

  * Supports **GPU acceleration** (CUDA).
  * Supports **autograd** (automatic differentiation).

---

## **3. How do you move a tensor to GPU?**

```python
x = x.to("cuda")
# or
x = x.cuda()
```

---

## **4. What is autograd? How does backpropagation work?**

**Key points:**

* PyTorch automatically builds a computation graph when operations are performed.
* `tensor.backward()` computes gradients.
* Gradients stored in `tensor.grad`.

---

## **5. How to prevent gradient tracking in PyTorch?**

* `with torch.no_grad():`
* `tensor.detach()`

Used in **inference** or when you don’t want gradients.

---

## **6. Explain `torch.nn.Module`. Why is it used?**

* Base class for all neural networks.
* You define:

  * `__init__()` → layers
  * `forward()` → forward pass computation

---

## **7. What is the difference between `model.train()` and `model.eval()`?**

* `train()` enables dropout & batchnorm updates.
* `eval()` disables dropout & uses running statistics for batchnorm.

---

## **8. What is a DataLoader?**

* Helps create batches, shuffling, multiprocessing workers.

```python
loader = DataLoader(dataset, batch_size=32, shuffle=True)
```

---

# ✅ **INTERMEDIATE PYTORCH QUESTIONS**

## **9. What is the difference between `torch.save(model)` and `torch.save(model.state_dict())`?**

* Saving **state_dict** is preferred (lightweight, portable).
* Saving entire model stores class structure + weights (not recommended).

---

## **10. Why do we use optimizers like Adam, SGD, RMSProp?**

* They update weights using gradients + momentum/learning rate strategies.
* PyTorch examples:

```python
optimizer = torch.optim.Adam(model.parameters(), lr=1e-3)
```

---

## **11. What is gradient explosion/vanishing? How to fix it in PyTorch?**

**Fixes include:**

* Gradient clipping:

```python
torch.nn.utils.clip_grad_norm_(model.parameters(), max_norm=1.0)
```

* Using skip connections, LayerNorm, better initialization.

---

## **12. What does `zero_grad()` do? Why is it required?**

* Clears old gradients to avoid accumulation from multiple backward passes.

```python
optimizer.zero_grad()
loss.backward()
optimizer.step()
```

---

## **13. Difference between `detach()` and `clone().detach()`**

* `detach()` shares underlying memory; no gradient.
* `clone().detach()` creates a copy; safe in training loops.

---

## **14. What is a custom Dataset class?**

Frequently asked, show this:

```python
class MyDataset(Dataset):
    def __init__(self, df):
        self.df = df

    def __len__(self):
        return len(self.df)

    def __getitem__(self, idx):
        x = self.df.iloc[idx, :-1]
        y = self.df.iloc[idx, -1]
        return torch.tensor(x).float(), torch.tensor(y).float()
```

---

## **15. What is the role of `requires_grad=True`?**

* Tells PyTorch to track operations for gradient computation.

---

# ✅ **ADVANCED PYTORCH QUESTIONS**

## **16. What are dynamic vs static computation graphs? Why is PyTorch dynamic?**

* Graph is built at runtime → flexible for loops, variable sequence lengths (NLP).
* Easier debugging.

---

## **17. How do you optimize GPU memory usage?**

Commonly asked for deep learning jobs:

* Use `with torch.no_grad()` during inference
* Use mixed precision:

```python
with torch.cuda.amp.autocast():
    output = model(input)
```

* Clear cache:

```python
torch.cuda.empty_cache()
```

* Reduce batch size.

---

## **18. What is Mixed Precision Training (AMP)?**

* Uses FP16 + FP32 → faster training, less memory.
* PyTorch API:

```python
scaler = torch.cuda.amp.GradScaler()
```

---

## **19. How to freeze layers while fine-tuning?**

```python
for param in model.layer.parameters():
    param.requires_grad = False
```

---

## **20. What is DDP (Distributed Data Parallel)?**

* Used for multi-GPU training.
* Better performance than DataParallel.

---

## **21. How to debug a PyTorch model?**

* Print shapes in the forward pass.
* Use `register_forward_hook`.
* Use anomaly detection:

```python
torch.autograd.set_detect_anomaly(True)
```

---

# 🎯 **MOST IMPORTANT PYTORCH CODING QUESTIONS**

### **1. Write a full training loop.**

They want clean code:

```python
for epoch in range(epochs):
    model.train()
    for x, y in train_loader:
        x, y = x.to(device), y.to(device)

        optimizer.zero_grad()
        preds = model(x)
        loss = criterion(preds, y)
        loss.backward()
        optimizer.step()
```

### **2. Write an evaluation loop.**

### **3. Implement Early Stopping.**

### **4. Implement a custom neural network with PyTorch nn.Module.**

---

# 🎯 If you want, I can prepare:

### ✔ A one-page PyTorch cheat sheet

### ✔ A set of PyTorch interview coding problems + solutions

### ✔ A mock interview for PyTorch

Would you like that?

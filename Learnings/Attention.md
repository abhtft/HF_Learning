Below is a **clean, interview-ready list of MAJOR QUESTIONS on Attention Mechanisms**, arranged from **basic → advanced**, with **crisp answers and key points** you can speak out loud.
This is exactly the depth expected for **ML / DL / NLP / GenAI interviews**.

---

# 1️⃣ Fundamentals of Attention (Must-Know)

### Q1. What is attention in neural networks?

**Answer:**
Attention allows a model to **focus on relevant parts of the input** while processing a token, instead of treating all tokens equally.

**One-liner:**

> Attention dynamically assigns importance weights to inputs.

---

### Q2. Why was attention introduced?

**Answer:**
To overcome limitations of RNNs:

* Fixed-size context vector
* Long-range dependency issues
* Vanishing gradients

---

### Q3. What problem does attention solve in Transformers?

**Answer:**
Transformers remove recurrence, so attention enables:

* Parallel processing
* Global context modeling
* Long-range dependency capture

---

### Q4. What are Query, Key, and Value?

**Answer:**

* **Query (Q):** What the current token is looking for
* **Key (K):** What each token offers
* **Value (V):** Information to be aggregated

---

### Q5. How is attention computed?

**Answer (formula):**
[
\text{Attention}(Q,K,V) = \text{softmax}\left(\frac{QK^T}{\sqrt{d_k}}\right)V
]

---

# 2️⃣ Self-Attention vs Cross-Attention

### Q6. What is self-attention?

**Answer:**
Q, K, and V all come from the **same sequence**.

---

### Q7. What is cross-attention?

**Answer:**
Q comes from the **decoder**, K and V come from the **encoder**.

---

### Q8. Where is self-attention used?

**Answer:**

* Encoder layers
* Decoder masked attention
* Decoder cross attention (query side)

---

# 3️⃣ Scaled Dot-Product Attention

### Q9. Why scale by √dk?

**Answer:**
To prevent dot-product values from becoming large, which would:

* Push softmax into saturation
* Reduce gradient effectiveness

---

### Q10. What happens if scaling is not used?

**Answer:**
Training becomes unstable due to:

* Very sharp softmax distributions
* Vanishing gradients

---

# 4️⃣ Multi-Head Attention (VERY IMPORTANT)

### Q11. Why multi-head attention?

**Answer:**
Multiple heads allow the model to:

* Capture different relationships
* Attend to different representation subspaces

---

### Q12. How does multi-head attention work?

**Answer:**

* Split embeddings into `h` heads
* Apply attention in parallel
* Concatenate results
* Project back to original dimension

---

### Q13. Is multi-head attention better than single-head?

**Answer:**
Yes — it improves expressiveness and learning stability.

---

# 5️⃣ Masking in Attention (Interview Favorite)

### Q14. What is attention masking?

**Answer:**
Masking prevents attention to certain positions.

---

### Q15. What is padding mask?

**Answer:**
Ensures padded tokens do not influence attention.

---

### Q16. What is causal (look-ahead) mask?

**Answer:**
Prevents tokens from attending to **future tokens**.

---

### Q17. Where is causal masking used?

**Answer:**
In **decoder self-attention** (GPT models).

---

# 6️⃣ Encoder vs Decoder Attention

### Q18. What types of attention exist in the encoder?

**Answer:**

* Self-attention only

---

### Q19. What types exist in the decoder?

**Answer:**

1. Masked self-attention
2. Cross-attention

---

### Q20. Why is decoder attention masked?

**Answer:**
To preserve **autoregressive generation**.

---

# 7️⃣ Attention Complexity & Scaling

### Q21. What is the time complexity of attention?

**Answer:**
[
O(n^2)
]
Where `n` = sequence length

---

### Q22. Why is attention expensive for long sequences?

**Answer:**
Every token attends to every other token.

---

# 8️⃣ Efficient Attention Variants (Advanced)

### Q23. What are some efficient attention mechanisms?

**Answer:**

* Sparse attention
* Linformer
* Performer
* Longformer
* FlashAttention

---

### Q24. What is FlashAttention?

**Answer:**
A memory-efficient attention algorithm that:

* Avoids storing attention matrices
* Improves GPU utilization

---

# 9️⃣ Positional Information & Attention

### Q25. Why is positional encoding needed?

**Answer:**
Attention alone is permutation-invariant.

---

### Q26. How does RoPE relate to attention?

**Answer:**
RoPE injects position info directly into **Q and K vectors**.

---

# 🔟 Attention in GPT-style Models

### Q27. What attention does GPT use?

**Answer:**

* Decoder-only
* Masked self-attention
* No cross-attention

---

### Q28. Why GPT does not need encoder?

**Answer:**
Because it is trained for **autoregressive generation**.

---

# 1️⃣1️⃣ Loss & Attention Relationship

### Q29. Does attention affect loss directly?

**Answer:**
No — attention affects **representations**, which affect predictions and loss indirectly.

---

# 1️⃣2️⃣ Conceptual / Tricky Questions

### Q30. Is attention interpretable?

**Answer:**
Partially — attention weights give insight, but not full explainability.

---

### Q31. Can attention replace recurrence?

**Answer:**
Yes — Transformers eliminated recurrence entirely.

---

### Q32. Is attention always better?

**Answer:**
No — for very short sequences or small models, simpler methods may suffice.

---

# 1️⃣3️⃣ One-Minute Interview Summary (Memorize)

> Attention allows models to dynamically weight input tokens based on relevance using query, key, and value projections. Scaled dot-product attention with softmax ensures stable gradients, and multi-head attention captures diverse relationships. Masking enforces causality and padding handling. Modern transformers rely entirely on attention to model long-range dependencies efficiently.

---

If you want next:

* Diagram-based attention explanation
* Whiteboard-style derivation
* Attention vs CNN vs RNN comparison
* Attention trick questions with answers

Just say 👍

## Chapter Summary

### Key Points

**The central idea of machine learning**
- Machine learning relies on induction. As the story of Russell’s turkey illustrates, past patterns may fail under new conditions.
- The four approaches below differ in the feedback they use.

**Supervised learning**
- A model learns from labeled examples. Reliable labels can be costly.
- Classification predicts a category. Regression estimates a quantity.

**Unsupervised learning**
- Clustering groups similar examples. Dimensionality reduction represents them with fewer variables. Anomaly detection flags unusual cases.
- All three can work with unlabeled data.

**Reinforcement learning**
- An agent learns from rewards and penalties as it interacts with its environment.
- Delayed rewards make it hard to tell which actions helped.
- Reinforcement learning from human feedback (RLHF) helped ChatGPT respond more naturally.

**Self-supervised learning**
- The data supplies the labels. This lets researchers pretrain models on large amounts of unlabeled text.
- GPT predicts the next token. BERT predicts masked tokens.

### Comparing the Four Paradigms

| Paradigm | Data | How it learns | Typical applications |
|------|------|----------|----------|
| Supervised learning | Labeled | Learns from examples | Classification, regression |
| Unsupervised learning | Unlabeled | Discovers patterns | Clustering, dimensionality reduction |
| Reinforcement learning | Generated through interaction | Learns by trial and error | Games, control |
| Self-supervised learning | Raw data | Predicts parts of the data from other parts | Language models, pretraining |

### Further Questions

1. If machine learning (induction) can never predict the future with perfect accuracy, why are we willing to let AI drive cars?

2. Why has reinforcement learning seen such success in games while its commercial applications remain relatively limited?

3. How does self-supervised learning reduce dependence on labeled data? What does this mean for the development of AI?

### Next Chapter

Chapter 5 examines how neural networks learn and compares CNNs, RNNs, and Transformers.

---

> **Found an error or have a suggestion?** [Open an issue](https://github.com/yeasy/ai_beginner_guide/issues) or [submit a pull request](https://github.com/yeasy/ai_beginner_guide/pulls).

## Chapter Summary

**Machine learning infers patterns from data. The four approaches differ mainly in where their feedback comes from. The patterns come from the past, so they may fail under new conditions.**

### Key Points

- **Induction.** Conclusions can be wrong, as Russell’s turkey shows.
- **Supervised learning.** A model learns from labeled data. Classification selects a category, and regression estimates a quantity. Labels are often costly, and results must be checked on data the model has not seen.
- **Unsupervised learning.** It needs no labels. Common uses are clustering, dimensionality reduction, and anomaly detection.
- **Reinforcement learning.** An agent adjusts its strategy based on rewards and penalties. Delayed rewards make it hard to tell which actions helped, and a poorly designed reward invites reward hacking.
- **RLHF.** Human preferences train a reward model, which then guides adjustments to the language model.
- **Self-supervised learning.** The data supplies the labels. BERT fills in blanks and GPT predicts the next token, so large amounts of unlabeled text can be used for pretraining.

### Further Questions

1. If machine learning (induction) can never predict the future with perfect accuracy, why are we willing to let AI drive cars?

2. Why has reinforcement learning seen such success in games while its commercial applications remain relatively limited?

3. How does self-supervised learning reduce dependence on labeled data? What does this mean for the development of AI?

### Next Chapter

Chapter 5 covers deep learning. It explains how neural networks work, how they are trained, and how CNNs, RNNs, and Transformers differ.

---

> **Found an error or have a suggestion?** [Open an issue](https://github.com/yeasy/ai_beginner_guide/issues) or [submit a pull request](https://github.com/yeasy/ai_beginner_guide/pulls).

## Chapter Summary

**Deep learning uses networks with many layers to learn from data, and gradient descent steadily reduces the loss. It can handle complex data such as images and language, but it is costly, hard to explain, and prone to error.**

### Key Points

- **Neural networks.** Each neuron computes a weighted sum, adds a bias, and applies an activation function. Nonlinear activation functions let a network with many layers represent complex relationships.
- **Training.** Gradient descent updates parameters in the downhill direction, and the learning rate sets the step size. When validation loss stops improving, stop early to limit overfitting.
- **Architectures.** CNNs detect local patterns in images. RNNs process data in order but struggle with distant connections. Transformers use attention to link positions directly and can be trained in parallel.
- **Limits.** Decisions are hard to explain, training consumes large amounts of energy and data, new tasks can erase old skills, and language models can hallucinate.
- **The mathematics.** Backpropagation uses the chain rule to compute the gradients of all parameters in one backward pass.

### Next Chapter

Chapter 6 introduces the large language models behind ChatGPT and Claude. It covers the Transformer architecture, pretraining, and fine-tuning.

---

> **Found an error or have a suggestion?** [Open an issue](https://github.com/yeasy/ai_beginner_guide/issues) or [submit a pull request](https://github.com/yeasy/ai_beginner_guide/pulls).

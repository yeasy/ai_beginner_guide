## Chapter Summary

### Key Points

**Neural Network Basics**
- An artificial neuron computes a weighted sum, adds a bias, applies an activation function, and passes on the result.
- Depth refers to the number of layers. Successive layers can represent increasingly abstract features.
- Activation functions such as ReLU introduce nonlinearity, allowing networks to model complex phenomena.
- Networks of simple units can exhibit abilities beyond those of any one unit. This is known as emergence.

**Training Deep Learning Models**
- Gradient descent adjusts parameters in the direction of steepest descent.
- The learning rate scales each step. Large steps can cause oscillation, while small ones slow progress. Gradually lowering the rate can help.
- Stochastic updates and momentum can help the model escape shallow local minima. Adam uses momentum and adaptive step sizes.

**Major Architectures**
- Convolutional neural networks (CNNs) recognize local patterns in images.
- Recurrent neural networks (RNNs) process sequences but can struggle with long-range dependencies.
- Transformers use attention to connect related positions and can process many inputs in parallel.

**Limitations of Deep Learning**
- Limited interpretability can create compliance risks in sensitive fields.
- Training large models requires substantial computing power and energy.
- High-quality examples can be scarce, particularly when experts must label them.
- Learning a new task may impair an earlier skill, a problem known as catastrophic forgetting.
- Language models can produce plausible but false answers, known as hallucinations.

### Next Chapter

Chapter 6 introduces the large language models behind ChatGPT and Claude. It covers the Transformer architecture, pretraining, and fine-tuning.

---

> **Found an error or have a suggestion?** [Open an issue](https://github.com/yeasy/ai_beginner_guide/issues) or [submit a pull request](https://github.com/yeasy/ai_beginner_guide/pulls).

## Chapter Summary

**Longer content and larger models need more computation and memory. Each method in this chapter saves part of that cost, and each has a price of its own.**

- **8.1 Quadratic complexity**: A Transformer can compare any two words. Doubling the length of the content makes the number of comparisons about 4 times as large.
- **8.2 State space models**: They update a fixed-size “note card” as they read. This saves effort but may lose details.
- **8.3 Hybrid architectures**: Most layers keep the note card, and a few look back precisely. Jamba and Bamba both work this way.
- **8.4 Long contexts**: AI can read a whole book at once, but content that fits is not always read accurately. A long window lasts for one conversation. Persistent memory is stored separately by the product.
- **8.5 DeepSeek**: The company releases model weights and also offers hosted services, so users can choose between control and convenience.
- **8.6 MLA and MoE**: MLA compresses the model’s notebook and saves GPU memory. MoE uses only some of the parameters and saves computation.
- **8.7 DeepSeek-R1**: A downloadable reasoning model trained further from V3. Ordinary personal computers can run its distilled versions.

### Key Concepts

| Term | Meaning |
| --- | --- |
| Quadratic complexity, O(N²) | When content becomes 10 times as long, about 100 times as many comparisons are needed |
| Context window | The most content a model can see at one time |
| KV cache | The model’s “notebook,” a record of what it has read, kept in GPU memory |
| State space model (SSM) | A model that summarizes earlier content in a fixed-size state, such as Mamba |
| Hybrid architecture | Attention and state space models combined in one model |
| Multi-head latent attention (MLA) | Compresses several records into one short shared record |
| Mixture-of-experts (MoE) model | A model that uses only some of its parameters each time |
| Distillation | Teaching a smaller model with content written by a larger one |
| Open weights | Model parameters published for download, not necessarily with the training data |

### Try It Yourself

1. Give AI a document of more than twenty pages. Ask three questions whose answers appear near the beginning, middle, and end, and check whether it gets them right.
2. Open your usual AI assistant and see whether it has a memory feature and what it has recorded. Delete anything you do not want kept.
3. Find a news story about the cost of training an AI model. Does it say what the figure includes and excludes?

Chapter 9 moves beyond text to multimodal AI, which can interpret images, listen to audio, and generate pictures and video.

---

> 📝 **Found an error or have a suggestion?** Open an [issue](https://github.com/yeasy/ai_beginner_guide/issues) or submit a [PR](https://github.com/yeasy/ai_beginner_guide/pulls).

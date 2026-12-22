# Chapter 8. New Architectures and Case Studies in Innovation

> The longer the content, the more compute AI needs. How have engineers brought the cost down?

---

Give an AI assistant a 300-page contract, and it often needs more than ten times the compute of a 30-page one. The reason lies in the Transformer, the architecture behind most major models. When it processes text, it compares each word with the others, and the number of comparisons grows faster than the text itself.

Engineers have attacked the problem from two directions. One is a different way of reading, as in state space models (SSMs) and the hybrid architectures that combine them with Transformers. The other keeps the Transformer and makes each part of it more economical. DeepSeek is a well-known example.

The first half of this chapter covers ways to process very long content. The second half uses DeepSeek to show how large models can be trained and run with fewer resources. You do not need to memorize any formulas. Focus on what each method saves and what it gives up.

## Chapter Contents

**Part A: Processing Very Long Content**

- **[8.1 The Root of the Problem](8.1_transformer_limitation.md)**: Why Transformers struggle as content grows
- **[8.2 Introduction to State Space Models](8.2_ssm_basics.md)**: Another way to read, taking notes along the way
- **[8.3 The Future of Hybrid Architectures](8.3_hybrid_architectures.md)**: Both ways of reading in one model
- **[8.4 Long Contexts and Persistent Memory](8.4_long_context.md)**: What longer reading means for ordinary users

**Part B: The DeepSeek Case Study**

- **[8.5 What Is DeepSeek?](8.5_deepseek_story.md)**: The company, its products, and its choices
- **[8.6 MLA and MoE](8.6_mla_moe_innovation.md)**: Two designs that save resources
- **[8.7 DeepSeek-R1](8.7_deepseek_r1.md)**: What a downloadable reasoning model changed

# Chapter 8 New Architectures and Case Studies in Innovation

> How much work does a model need to process a long document?

---

Full attention in a Transformer compares pairs of tokens. For a sequence of length N, the work grows as O(N²). This makes long documents expensive to process. By 2024, state space models (SSMs) such as Mamba and hybrid architectures such as Jamba offered alternatives.

DeepSeek approached the cost problem through model design and engineering. It reported a cost of about $5.6 million for one training run. The figure excludes the rest of its research and development expenses.

The first part of this chapter compares ways to process long sequences. The second examines the engineering choices behind DeepSeek.

## Chapter Contents

**Part A: Beyond the Transformer**

- **[8.1 The Transformer’s Quadratic Complexity](8.1_transformer_limitation.md)**. Understand the fundamental bottleneck in attention.
- **[8.2 Introduction to State Space Models](8.2_ssm_basics.md)**. Learn how SSMs work through beginner-friendly analogies.
- **[8.3 The Future of Hybrid Architectures](8.3_hybrid_architectures.md)**. See how Jamba, Bamba, and Titans combine the strengths of both approaches.
- **[8.4 Long Context and Persistent Memory](8.4_long_context.md)**. Explore the far-reaching implications of new architectures for AI applications.

**Part B: A Closer Look at DeepSeek**

- **[8.5 The DeepSeek Story](8.5_deepseek_story.md)**. How research and engineering shaped the company’s model releases.
- **[8.6 MLA Architecture and MoE Innovations](8.6_mla_moe_innovation.md)**. How multi-head latent attention and mixture of experts improve efficiency.
- **[8.7 The DeepSeek-R1 Reasoning Model](8.7_deepseek_r1.md)**. Why DeepSeek can compete with o1 on reasoning tasks.

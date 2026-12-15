# Chapter 7 Reasoning Models and Inference-Time Compute

> When is a better answer worth waiting for?

---

By late 2024, a new approach to language modeling was gaining ground. A model could **spend more computation on a difficult question before answering**. This extra work at the time of a request is called inference-time compute.

OpenAI developed its approach through the o-series, GPT-5, and later models. Anthropic introduced Extended Thinking and later Adaptive Thinking in models such as Claude Fable 5.2 and Claude Sonnet 5.5. DeepSeek-R1 showed how to train an open-weight reasoning model. For availability, see [Appendix F](../appendices/appendix_f_volatile_facts.md).

## In This Chapter

- **7.1 Two Ways of Thinking: System 1 vs. System 2**: Understand why some situations call for a quick response and others require careful thought
- **7.2 How Reasoning Models Work**: Explore how models “think,” from OpenAI’s o-series through GPT-5 and its successors to Claude with Extended Thinking
- **7.3 Inference-Time Compute**: Learn how this new computing paradigm works
- **7.4 Comparing Major Reasoning Models**: Examine the key differences among DeepSeek-R1, OpenAI’s approach to reasoning, and Claude’s Extended Thinking and Adaptive Thinking
- **7.5 Limitations and Costs of Reasoning Models**: Understand the cost of thinking

## Why This Chapter Matters

As reasoning models became more widely available in 2025 and 2026, both developers and users faced the same choice. How much time and money should a model spend on each request?

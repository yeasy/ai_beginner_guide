# Chapter 7. Reasoning Models and Inference-Time Compute

> When is a better answer worth waiting for?

---

Ask an AI assistant which snacks Chengdu is famous for, and it can answer at once. Now ask it to plan two days in Chengdu with two elderly travelers who must reach the airport by 5 p.m. on the second day. A rushed answer can easily miss one of those conditions.

**Reasoning models** are built for the second kind of request. They break a problem down, work through it, and check the result before answering. That makes them more reliable on difficult questions, and also slower and more expensive. OpenAI released a preview of o1 in September 2024, and other companies followed. Newer models such as Claude Sonnet 5.6 can also decide for themselves whether to think and for how long. For specific models, see [Appendix F](../appendices/appendix_f_volatile_facts.md).

This chapter starts with two modes of human thinking to show what problem reasoning models solve. It then explains how they work and why the extra effort helps, compares several approaches, and closes with their limits and costs.

## In This Chapter

- **7.1 Two Ways of Thinking: System 1 vs. System 2**: Which questions allow a quick reply, and which need careful thought
- **7.2 How Reasoning Models Work**: What a model does with the extra time
- **7.3 Inference-Time Compute**: Why spending more compute on each answer can improve AI
- **7.4 An In-Depth Comparison of Leading Reasoning Models**: What OpenAI, Claude, DeepSeek-R1, and Gemini Deep Research are each good for
- **7.5 Limitations and Costs of Reasoning Models**: The price of thinking longer, and the problems it cannot solve

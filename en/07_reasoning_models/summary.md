## Chapter Summary

**Reasoning models spend more time and money to give more reliable answers to complex questions. Whether that is worthwhile depends on how difficult the question is and how much a mistake would cost.**

- **7.1 Two ways of thinking**: Answering directly resembles System 1. Drafting and checking first resembles System 2.
- **7.2 How reasoning models work**: Reinforcement learning teaches them to work in steps and check the results. Longer thinking does not guarantee a correct answer, and the reasoning they display is not proof.
- **7.3 Inference-time compute**: Training resembles studying for an exam, and inference-time compute resembles thinking time during it. Both can improve AI.
- **7.4 Leading approaches**: OpenAI and Claude build reasoning into general-purpose models. Claude Sonnet 5.6, for example, decides for itself how long to think. DeepSeek-R1 has open weights. Gemini Deep Research gathers sources and writes reports. For current models, see [Appendix F](../appendices/appendix_f_volatile_facts.md).
- **7.5 Limitations and costs**: Waits are longer and bills are higher, and missing facts still have to be looked up.

### Key Concepts

| Term | Meaning |
| --- | --- |
| System 1 / System 2 | Fast, automatic thinking / slow, effortful thinking |
| Chain of thought (CoT) | Having a model write out intermediate steps before its answer |
| Reasoning model | A model trained to think before it answers |
| Reasoning tokens (thinking tokens) | Tokens a model uses for its draft, usually billed as output |
| Inference-time compute | Compute spent while a model answers a question |
| Adaptive thinking | A model’s ability to decide whether to think, and for how long, based on the question |

### Try It Yourself

1. Find a question with at least three conditions whose answer you know. Ask it once in regular mode and once in thinking mode. Record whether each answer was correct and how long you waited.
2. Sort ten questions you often ask AI into “answer directly” and “worth more thought.” Write down your reasons.

The next chapter turns to the internal structure of models. Why is it expensive to process very long content, and how have engineers reduced the cost?

---

> 📝 **Found an error or have a suggestion?** Open an [issue](https://github.com/yeasy/ai_beginner_guide/issues) or submit a [PR](https://github.com/yeasy/ai_beginner_guide/pulls).

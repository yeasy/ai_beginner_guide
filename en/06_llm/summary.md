## Chapter Summary

This chapter explained the technology behind large language models, from their historical development and core mechanisms to training methods and major model families.

### Key Takeaways

**How the technology evolved**
- Early days: ELIZA (1966) matched patterns and filled in response templates
- Statistical era: Siri (2011) used statistical patterns to infer intent
- Language model era: GPT (2018 onward) learned patterns through large-scale pretraining

**How language models work**
- An LLM’s core task is next-token prediction
- A tokenizer splits text into units that may be shorter or longer than a word
- The temperature parameter controls randomness. Lower temperatures favor likely tokens. Higher temperatures allow more variety

**Training approaches**
- Pretraining (“college”): Learns language and knowledge from vast amounts of data at very high cost
- Supervised fine-tuning, or SFT (“job training”): Uses question-and-answer pairs to teach the model to follow instructions at relatively low cost
- RLHF (“internship”): Uses human preference rankings to align the model with human values
- Faster paths to deployment: RAG (retrieval-augmented generation), tool use, and workflow orchestration are usually faster to implement than fine-tuning

**Major models**
- Three leading closed-source providers: OpenAI (GPT), Anthropic (Claude), and Google (Gemini)
- Open-weight models: Llama, Qwen, Mistral, Gemma, and other model families
- Intense competition in China: Qwen, ERNIE, DeepSeek, and Kimi each have distinct strengths

**Putting models into production (inference)**
- **Inference**: Running a trained model to produce a result, locally or in the cloud.
- **Compute vs. GPU memory**: Reading long texts requires substantial compute. Generating tokens one at a time demands GPU memory capacity and bandwidth.
- **KV cache**: Storing earlier keys and values saves computation but can limit how many concurrent requests fit in GPU memory.

### Coming Up Next

The next chapter introduces reasoning models and inference-time compute. It explores how models solve complex problems through explicit reasoning, search, tool use, and larger computational budgets.

---

> 📝 **Found an error or have a suggestion?** Please submit an [Issue](https://github.com/yeasy/ai_beginner_guide/issues) or [PR](https://github.com/yeasy/ai_beginner_guide/pulls).

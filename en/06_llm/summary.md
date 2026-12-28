## Chapter Summary

**A large language model writes by predicting the next token. Attention lets it use context, pretraining gives it knowledge, and fine-tuning and human feedback teach it to be an assistant.**

- **6.1 The evolution of language models**: ELIZA followed hand-written rules, Siri used statistics to infer intent, and GPT is pretrained on vast amounts of text.
- **6.2 How language models work**: Text is split into tokens, which the model then predicts one at a time. Temperature controls how random the choice is. It does not guarantee a correct answer.
- **6.3 Attention**: Each word draws on other words in the context according to how well they match. Distant content is only one step away, but the number of pairwise comparisons grows with the square of the length.
- **6.4 Pretraining and fine-tuning**: Pretraining costs the most. Supervised fine-tuning learns from examples, and RLHF learns people’s preferences. To let AI work with company documents, try RAG, tool use, and workflows first.
- **6.5 Major models**: Closed models are used through products or APIs. Open-weight models can be hosted on your own machines. Choose by task, cost, and compliance. Rankings matter less.
- **6.6 Deployment and inference**: Reading a prompt is limited mainly by compute, and writing an answer mainly by memory bandwidth. The KV cache grows with the length of the content and the number of users.

The next chapter turns to reasoning models. When is it worth waiting while AI thinks before it answers?

---

> 📝 **Found an error or have a suggestion?** Please submit an [Issue](https://github.com/yeasy/ai_beginner_guide/issues) or [PR](https://github.com/yeasy/ai_beginner_guide/pulls).

# Chapter 12. Advanced Prompting and Context Engineering

> How can we make a response easier to verify and reuse?

---

A customer asks an online store’s chatbot, “Why hasn’t my order shipped yet?” If the chatbot cannot look up the order, no wording of the prompt will produce the reason. A useful answer depends on clear instructions and on the information the model has.

This chapter first shows how to write prompts whose answers are easy to check and reuse. It then turns to **context engineering**, the practice of deciding what information the model needs and how to supply it.

## Chapter Contents

**Advanced Prompting**

- **[12.1 Chain-of-Thought Prompting](12.1_chain_of_thought.md)**: Ask the model for intermediate steps you can check
- **[12.2 Structured Output](12.2_structured_output.md)**: Get answers as tables or JSON
- **[12.3 Iterative Refinement](12.3_iterative.md)**: Add requirements round by round, based on what each draft gets wrong
- **[12.4 Advanced Prompting Techniques](12.4_advanced_techniques.md)**: Role reversal, self-consistency, and acceptance criteria

**Context Engineering**

- **[12.5 Context Engineering](12.5_context_engineering.md)**: Choose information for the model and learn what RAG and MCP do

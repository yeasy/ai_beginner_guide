## Chapter Summary

### Review of Key Concepts

See [Appendix F](../appendices/appendix_f_volatile_facts.md) for model availability and supported thinking modes.

#### Main Ideas

1. **From System 1 to System 2**
   - Conventional LLMs resemble human System 1 thinking (fast intuition).
   - Reasoning models resemble System 2 thinking (deliberate thought).
   - The two systems provide an analogy for comparing model behavior.

2. **How Reasoning Models Work**
   - They improve on conventional LLMs by reasoning more extensively before answering.
   - Some products also show users a summary of the reasoning, an explanation of the steps, or intermediate checks.
   - Four prominent approaches use different techniques (reinforcement learning, internal state management, RL + distillation, and search integration).

3. **Inference-Time Compute**
   - Training establishes the model’s general capabilities.
   - A model can spend additional computation on a difficult request before returning an answer.
   - Some models adjust that effort to the complexity of the problem.

4. **Four Major Approaches to Reasoning Models**
   - **OpenAI.** GPT-6.3 Astra, GPT-6.2 Sol, GPT-6.1 Terra, and GPT-6 Luna are recommended for different workloads. GPT-5.6 and GPT-5.5 remain available. OpenAI integrated reasoning into the main GPT family, with particular strengths in logic and coding.
   - **Claude’s thinking approach**. Claude Fable 5.2, Opus 5.5, **Claude Sonnet 5.5**, and Haiku 5.5 all use Adaptive Thinking. Fable 5.2 is widely available, while access to Mythos 5.2 is restricted.
   - **DeepSeek-R1 (January 20, 2025).** A low-cost option that also supports local deployment.
   - **Gemini Deep Research.** A workflow that searches for information and combines findings from multiple sources.

5. **Limitations and Costs of Reasoning Models**
   - They typically take longer to respond (a few seconds or more).
   - Knowledge limits still apply. Models can organize what they know but cannot create facts out of thin air.
   - Whether costs rise significantly depends on the model, cache hit rate, and task.
   - Reasoning models are unsuitable for some creative and real-time tasks.
   - They may overthink a problem and waste resources.

### Glossary of Key Concepts

| Term | Definition |
|------|------|
| System 1 | Fast, automatic, effortless thinking |
| System 2 | Slow, deliberate thinking that requires concentration |
| Chain of thought (CoT) | A technique that prompts a model to write out its reasoning steps explicitly |
| Inference-time compute | Computing resources allocated to reasoning when a user asks a question |
| Reasoning tokens (thinking tokens) | Tokens used for thinking rather than the final response, billed as output tokens |
| Thinking budget | The maximum number of reasoning tokens a model can use before answering |
| Adaptive Thinking | A reasoning mode used by newer models, including Claude Fable 5.2 and Opus 5.5 (always on) and Claude Sonnet 5.5. For the exact support matrix, see Appendix F. |
| Knowledge distillation | Transferring a large model’s capabilities to a smaller model |
| Multipath exploration | Trying several approaches during reasoning and choosing the best one |

### Key Figures and Comparisons

```text
Interpreting the comparisons:

- **Speed**: Reasoning models are usually slower, but the slowdown can vary by orders of magnitude from one problem to another.
- **Cost**: Whether they cost more depends on provider pricing, whether reasoning mode is enabled, the cache hit rate, and output length.
- **Accuracy**: They often perform better on complex math, coding, and planning tasks, but the gain may not justify the cost for simple queries.
- **Use cases**: Conventional models handle a wider range of everyday interactions. Reasoning models are better suited to complex, high-value problems.
```

### Key Takeaways

#### What Beginners Need to Understand

1. **Reasoning models are a different kind of LLM, not inherently better LLMs**
   - They do not outperform conventional models on every task.
   - They specialize in particular kinds of problems.

2. **Time and cost are key trade-offs**
   - Speed and accuracy involve a trade-off.
   - The right choice depends on your needs.

3. **A mix of models is often the best choice**
   - Solve simple problems quickly.
   - Give complex problems more thought.
   - Choose the level of effort for each request.

4. **Open source has changed the competitive landscape**
   - DeepSeek-R1 increased price competition.
   - Small businesses and individual developers now have access to reasoning capabilities.

#### Topics for Further Study

1. **Inference-time compute vs. parameter scaling**
   - Parameter scaling increases model size, which raises training and deployment costs.
   - Inference-time compute keeps model size fixed and allocates compute as problems arise.
   - Inference-time compute offers more flexibility to adapt to different problems. Work continues on both approaches.

2. **Knowledge imposes a fundamental limit**
   - Even the most sophisticated reasoning cannot go beyond the underlying knowledge.
   - That is why reasoning models need to work with search, RAG, and other tools.

3. **Human vs. AI reasoning**
   - Human reasoning draws on emotion, intuition, and experience.
   - A model can follow formal steps yet miss an intuitive or creative solution.

### Connections to Other Chapters

- **Chapter 6 (Large Language Models)**. Reasoning models represent the next stage in the evolution of LLMs.
- **Chapters 11–12 (Prompt Engineering)**. Reasoning models call for different prompting strategies.
- **Chapter 14 (Agents)**. Reasoning is critical in multi-agent systems.
- **Chapter 15 (AI Ethics, Safety, and the Future)**. Inference-time compute is an important direction for AI development.

### Questions for Reflection and Discussion

1. **Deeper understanding**
   - How would you choose a strategy for using reasoning models for different types of users?
   - How does reasoning in these models resemble human “thinking,” and how does it differ?

2. **Practical applications**
   - Which tasks in your work or studies could benefit from reasoning models?
   - How would you balance cost and quality?

3. **Looking ahead**
   - How far will the cost of reasoning models fall over the next five years?
   - What new applications might emerge that we have yet to imagine?

4. **Ethical questions**
   - If AI systems can “think” deeply about a problem, should we give them more authority and responsibility?
   - Are errors by an AI model that thinks systematically more serious than errors by one that responds quickly?

### Recommended Reading and Further Study

- **In-depth study**. Read OpenAI’s documentation on GPT-5, its subsequent versions, and the o-series to trace the development of foundation models and reasoning models.
- **Hands-on experience**. Try Claude Extended Thinking and DeepSeek-R1 to see how their approaches to thinking differ.
- **Theoretical foundations**. Read Daniel Kahneman’s *Thinking, Fast and Slow* to understand the psychological basis of System 1 and System 2.
- **Future directions**. Follow Google’s latest research on combining inference-time compute with search.

### Practical Exercises

#### Beginner

1. **Compare models**. Give a conventional LLM and a reasoning model the same moderately complex problem. Compare response quality and processing time.
2. **Calculate costs**. Estimate how much more your application would cost if you switched entirely to reasoning models.

#### Intermediate

3. **Analyze model selection**. Develop strategies for using reasoning models in different applications (chatbots, research assistants, and code debugging).
4. **Optimize prompts**. Design prompts specifically for reasoning models to make full use of their reasoning capabilities.

#### Advanced

5. **Design a hybrid architecture**. Design a system that can determine when to use a reasoning model and when to use a fast model.
6. **Optimize costs**. Investigate how businesses can use open-source reasoning models such as DeepSeek-R1 to reduce costs.

### Chapter Assessment

You should now be able to:

- [ ] Explain what System 1 and System 2 mean in AI.
- [ ] Describe the fundamental differences between reasoning models and conventional LLMs.
- [ ] Explain what inference-time compute is and why it matters.
- [ ] Compare the characteristics of the four major reasoning models and the criteria for choosing among them.
- [ ] Recognize the limitations of reasoning models and use them appropriately in applications.
- [ ] Analyze the costs and benefits of reasoning models.
- [ ] Choose an appropriate model for a given situation.

Review any example you found difficult before moving on.

---

**Further study**
- Chapter 8: Beyond the Transformer—New Architectures and Case Studies in Innovation
- Or skip to Chapter 14 to learn how to use reasoning capabilities in agent systems.

---

> 📝 **Found an error or have a suggestion?** Open an [issue](https://github.com/yeasy/ai_beginner_guide/issues) or submit a [PR](https://github.com/yeasy/ai_beginner_guide/pulls).

## Chapter Summary

### Review of Key Points

1. **Chain of Thought (CoT)**:
   - Key phrase: `Let's think step by step`.
   - Purpose: Guide the AI to provide key steps or intermediate results you can check. This often makes complex reasoning and calculations more consistent, but you still need to verify the conclusions.

2. **Structured Output**:
   - Technique: Specify a Markdown table, JSON, or CSV.
   - Purpose: Turn unstructured AI responses into data and code you can use directly.

3. **Iterative Refinement**:
   - Principle: Good prompts come from revision.
   - Technique: V1 -> Observe -> Give feedback -> V2. Ask the AI to help refine your prompt.

4. **Advanced Techniques**:
   - Role reversal (the AI quizzes you), self-consistency (solve the problem from multiple angles), and stronger constraints (make goals and acceptance criteria explicit).

### Next Chapter

[Chapter 10](../10_ai_tools/README.md) introduced the tools. Chapters 11 and 12 showed how to specify a task and supply its context.

Chapter 13 applies these techniques to weekly reports, travel planning, English practice, and presentations.

### Extended Review: Context Engineering

#### Review of Core Concepts

##### What Is Context Engineering?

**Prompt engineering** refines the current request. **Context engineering** selects and organizes the information available to the model, including earlier messages, relevant documents, and results from external tools.

##### The Three Levels of Context

1. **Conversation Context**
   - The AI remembers what came up earlier in the conversation.
   - The history available to the model depends on the application and context window.
   - Purpose: Resolve references and maintain continuity.

2. **Knowledge Base Context (RAG)**
   - A vector database stores and retrieves information.
   - The AI can retain access to your proprietary knowledge.
   - Purpose: Familiarize the AI with your company, projects, and style.

3. **System Integration Context (MCP)**
   - The AI gets real-time access to external systems.
   - The AI can check calendars, send email, and query databases.
   - Purpose: Let the AI “see” beyond what it already “knows.”

#### Key Figures

| Approach | Typical result | Cost |
| --- | --- | --- |
| Ask directly | Usable but generic | Lowest |
| Refine the prompt | Clearer format, role, and requirements | A little time |
| Add a RAG knowledge base | More reliable on internal material | Material must be organized and updated |
| Full context engineering | Combines material, tools, and history | Highest cost and upkeep |

Judge whether it is worthwhile by accuracy, rework, and human review. A larger context window is not always better either. The more you put in, the more it costs, the longer it takes, and the more carefully you must select.

#### Practical Advice

##### When Is Context Engineering Worthwhile?

✓ Essential when:
- You have substantial proprietary knowledge or code the AI needs to understand.
- Your work requires ongoing AI assistance beyond a single question and answer.
- You need the AI to maintain a particular style or standard.

✗ Unnecessary for:
- One-off questions
- General knowledge the AI already has
- Tasks with modest quality requirements

##### Getting Started

1. **Assess Your Needs**
   - What information does the AI need to understand to help you?
   - Is that information available in a document or system?

2. **Choose Your Tools**
   - RAG: Milvus and Weaviate (open source, self-hostable), Pinecone (closed source, managed, with a free tier)
   - MCP: Claude Desktop, OpenAI Platform
   - Enterprise use: LangChain and LlamaIndex frameworks

3. **Start Small**
   - Test the results with a knowledge base of just a few MB.
   - See whether the results justify expanding it.

#### Common Misconceptions

**Misconception 1: “More context is always better.”**
- Fact: Too much context can distract the AI.
- Recommendation: Choose the most relevant information carefully (quality > quantity).

**Misconception 2: “Context engineering is only for large companies.”**
- Fact: Individuals and small teams can use it, too.
- Example: Students can substantially improve results by giving the AI their course materials.

**Misconception 3: “Once you set it up, you’re done.”**
- Fact: Context engineering requires ongoing refinement.
- Recommendation: Regularly check which context helps and which doesn’t.

#### Recommended Learning Resources

**Technical Concepts**:
- Vector databases: Pinecone’s official documentation, available free
- RAG frameworks: LangChain documentation, with many examples on GitHub
- MCP: Anthropic’s official documentation, updated regularly

**Hands-On Projects**:
- Build a company knowledge base: 3–5 days
- Integrate a calendar system: 1–2 days
- Integrate multiple systems: 1–2 weeks

**Cost Estimates**:
- Small prototypes: May fit within a free or developer tier, subject to limits on storage, request volume, number of indexes, and other resources
- Managed production projects: Typically involve a monthly minimum or usage-based billing. Check the provider’s pricing page.
- Large-scale applications: May require dedicated clusters, private networking, backups, support contracts, or self-hosting

#### How Context Engineering Relates to Other Technologies

##### How It Differs from Fine-Tuning

| | Fine-tuning | Context engineering |
| --- | --- | --- |
| What changes | The model itself | The information given to the model |
| Cost | Higher, with training data and computing power | Lower, mainly organizing and retrieving material |
| Best for | A consistent way of speaking, such as a fixed format, tone, or industry phrasing | Facts the model does not know, such as current data and internal documents |

Try context engineering first. Consider fine-tuning only when it falls short.

First decide **whether you want to change how the model responds or what information it can use**. A few hundred to a few thousand carefully selected examples can sometimes establish a style or format. The brand copy example in [Section 11.5](../11_prompt_basics/11.5_when_prompting_fails.md) used just over 1,000 examples. In another comparison, 1,000 carefully selected examples outperformed 52,000. These counts are examples, not minimum requirements.

If the task depends on unfamiliar or changing facts, consider supplying the material directly or retrieving it with RAG.

##### How It Relates to Agents

An agent combines context engineering, tool calling, and planning. Context tells the AI about the situation, tools let it act, and planning lets it decide what to do first. Understanding context engineering is therefore a foundation for learning about agents.

#### Next Steps

##### If You Want to Start Right Away

1. Pick a tool you use often, such as one you use to write reports.
2. Gather all the background information the task requires.
3. Try using conversation context in Claude or ChatGPT.
4. See whether the results improve.

##### If You Want to Go Deeper

1. Learn how vector databases work.
2. Build a small RAG system with Pinecone or Weaviate.
3. Test it with your own data and evaluate the results.

##### If You Want to Become an Expert

1. Learn MCP.
2. Try integrating external systems such as Google Calendar and Gmail.
3. Build a complete AI assistant application.

#### Final Thoughts

Start with a task and a way to judge success. Supply the information the model needs, organize it clearly, and remove material that adds little within the available context window.

---

> **Found an error or have a suggestion?** [Open an issue](https://github.com/yeasy/ai_beginner_guide/issues) or [submit a pull request](https://github.com/yeasy/ai_beginner_guide/pulls).

## Chapter Summary

An agent can use the results of one action to choose the next.

### Key Points

1. **Tools** let an agent gather information and perform authorized actions.
2. **ReAct** organizes these steps into a cycle of reasoning, action, and observation.
3. **Multi-agent systems** divide work among specialists, such as a product manager, developer, and tester.
4. **Harness engineering** provides the environment and safeguards an agent needs. Evaluations and monitoring help identify failures before and after deployment.
5. **Visual platforms** such as Coze and Dify let users build workflows without writing code.

### Next Chapter

What happens when an AI system behaves in ways its users did not intend?

- Will AI take my job?
- Will AI-generated fake videos (deepfakes) make it impossible to tell what's true?
- Could Skynet from *The Terminator* become a reality?

Chapter 15 examines the ethical and safety questions behind these concerns.

---

> **Found an error or have a suggestion?** [Open an issue](https://github.com/yeasy/ai_beginner_guide/issues) or [submit a pull request](https://github.com/yeasy/ai_beginner_guide/pulls).

---

### Further Review: Collaborative Multi-Agent Systems

#### Core Concepts

##### What Is a Multi-Agent System?

A multi-agent system divides complex tasks among AI agents that work together in different roles.

Key points:
- The system consists of several specialized AI agents rather than one powerful AI.
- Agents check and complement each other's work.
- For tasks that lend themselves to division and review, multiple agents may be more reliable than a single AI.

##### When Might Multiple Agents Outperform a Single AI?

Limitations of a single AI:
- No one challenges it → It may make mistakes without realizing it.
- Limited specialization → It does a little of everything but excels at nothing.
- Limited capacity → It breaks down beyond a certain level of complexity.

Advantages of multiple agents:
- Cross-checking → Agents may catch more omissions, but evaluations must confirm the benefit.
- Specialization → Each agent is an expert in its field.
- Combined capabilities → The system is better suited to problems that involve multiple steps or perspectives and can be divided into parts.

##### Comparing Results

```text
Quality:
- Humans: Depends on individual experience and time invested.
- Single AI: Good for quick drafts, but the work often goes unreviewed.
- Multiple agents: Good for tasks that require division of labor, cross-checking, and evaluation from several perspectives.

Time:
- Simple tasks: A single AI is usually faster.
- Complex tasks: Multiple agents may reduce rework but take more time to coordinate.

Cost:
- Multiple agents increase the cost of API calls, orchestration, and debugging.
- To determine whether they're worth the cost, measure quality, elapsed time, rework rates, and the results of human acceptance reviews.
```

#### 4 Collaboration Patterns

##### 1. Sequential Pipeline

```text
Task → AI1 → AI2 → AI3 → Result

How it works: Agents run in sequence, each handling one stage.
Best for: Well-defined workflows (writing, development, design).
Time: Takes 3 times as long because the agents run in sequence.
```

##### 2. Parallel Execution

```mermaid
graph TD
    A["Task"]
    B["AI1"]
    C["AI2"]
    D["AI3"]
    E["Combine outputs"]
    F["Result"]

    A --> B & C & D
    B & C & D --> E --> F

    note1["How it works: Agents run simultaneously, then combine their outputs.<br/>Best for: Evaluations that require multiple perspectives.<br/>Time: Takes only 1× as long because agents run simultaneously."]
    style note1 fill:#FFF9E6
```

##### 3. Debate

```mermaid
graph TD
    A["AI arguing for"]
    B["AI arguing against"]
    C["AI arbitrator"]
    D["Final recommendation"]

    A & B --> C --> D

    note1["How it works: Agents explore opposing views in depth.<br/>Best for: Decisions that require weighing pros and cons.<br/>Time: Takes 2× as long because discussion takes time."]
    style note1 fill:#FFF9E6
```

##### 4. Hierarchical Decision-Making

```mermaid
graph TD
    A["Decision-making AI"]
    B["Analysis AI"]
    C["Coding AI"]
    D["Operations AI"]

    A --> B & C & D

    note1["How it works: Agents follow a clear hierarchy.<br/>Best for: Large, complex organizations.<br/>When to use it: Many departments require multiple levels of management."]
    style note1 fill:#FFF9E6
```

#### The Agent-to-Agent Protocol

##### Why Do We Need A2A?

```text
Without A2A:
- Claude wants to use JSON.
- GPT-4 wants to use XML.
- An open-source model wants to use plain text.
- Result: They can't understand each other.

With A2A:
- A common communication standard.
- All AI agents use the same format.
- Result: They work together seamlessly.
```

##### Key Elements of A2A

```text
1. A common message format
{
  "from": "Analysis AI",
  "to": "Critic AI",
  "message_type": "request_review",
  "content": "...",
  "context": {...}
}

2. Explicit role declarations
{
  "agent_name": "Coding AI",
  "capabilities": ["coding", "testing"],
  "constraints": ["No security reviews"]
}

3. A standard feedback format
{
  "verdict": "accepted_with_changes",
  "issues": [...],
  "suggestions": [...]
}
```

#### Practical Applications

##### 1. Business Decision Analysis

- Framework AI: Applies analytical frameworks such as SWOT and Porter's Five Forces.
- Research AI: Collects and verifies data.
- Analysis AI: Conducts in-depth analysis.
- Critic AI: Challenges assumptions and identifies risks.
- Result: A more complete basis for decisions, still subject to review by the person responsible.

##### 2. Software Development

- Architecture AI: Designs the system.
- Coding AI: Implements the code.
- Testing AI: Verifies quality.
- Security AI: Conducts security reviews.
- Result: A more complete draft implementation that still requires human review, automated tests, and security checks.

##### 3. Content Creation

- Research AI: Gathers source material.
- Outline AI: Plans the structure.
- Writing AI: Drafts the content.
- Editing AI: Refines the language.
- Fact-checking AI: Verifies accuracy.
- Result: A draft closer to publication, though a person still needs to verify the facts, check copyright issues, and assess the tone.

##### 4. Customer Service

- Intent AI: Identifies what the customer needs.
- Knowledge AI: Searches relevant knowledge bases.
- Recommendation AI: Proposes solutions.
- Validation AI: Checks that the solution works.
- Result: A more consistent response process, though high-risk tickets still require escalation to a human.

#### Design Principles

##### 1. Define Roles Clearly

```text
✓ Good: The coding AI handles only implementation and testing.
✗ Bad: The coding AI does everything.
```

##### 2. Define Interfaces Explicitly

```text
Define the following for each AI agent:
- Input: What format does it expect?
- Output: What format does it produce?
- Responsibilities: Which tasks fall within its scope?
- Failure handling: What should it do when something goes wrong?
```

##### 3. Build Incrementally

```text
Don't start with 5 AI agents at once.
Instead:
1. Build a system with 2 agents and verify that it works.
2. Add a 3rd agent and test again.
3. Gradually expand to 5 agents.
```

#### Cost Analysis

##### Comparing Costs per Task

```text
Scenario: A business analysis task

Costs to compare:
- Human time: Clarifying requirements, verifying sources, and reviewing the final result.
- API calls: More roles consume more tokens.
- Orchestration: Dividing tasks, passing context, and retrying failed operations.
- Quality costs: Errors, omissions, and rework.

Conclusion: Multi-agent systems aren't inherently cheaper. They're worth adopting only when specialization and review substantially reduce rework, omissions, or risk.
```

##### When Are Multiple Agents Worth Using?

```text
✓ Worth considering:
- High quality standards
- Complex tasks with multiple steps
- A need for quality control
- Tasks performed many times

✗ Unnecessary:
- Simple, one-time tasks
- Modest quality requirements
- Very tight deadlines
- Very limited budgets
```

#### Implementation Techniques

##### Available Tools

```text
Open source:
- LangChain: The most mature option and easy to learn.
- AutoGen (Microsoft): Designed specifically for multi-agent systems.
- Crew AI: A newer, rapidly evolving option.
- OpenAI Agents SDK: OpenAI's official multi-agent framework (replaced the experimental Swarm in 2025-03).

Commercial:
- Claude Agent SDK (Anthropic): The official SDK for building and running Claude agents.

Custom:
- Direct API calls + Redis queues
```

##### Quick Start (3 Steps)

```text
Step 1: Define roles
→ Analysis AI, coding AI, testing AI, security AI

Step 2: Define communication
→ Specify who sends what messages to whom.

Step 3: Implement the system
→ Build the system with the tools.
→ Test it with examples.
→ Refine it incrementally.
```

#### Comparison with Other Approaches

##### Multiple Agents vs. Fine-Tuning

```text
Fine-tuning: Changes the model itself.
- Cost: High (requires GPUs and time).
- Results: Depend on data quality, task scope, and evaluation methods.
- Time: A few hours to several days.

Multiple agents: Change how you use the model.
- Cost: Low (requires only API access).
- Results: Depend on how well the task lends itself to division, collaboration, and cross-checking.
- Time: A few minutes to several hours.

Recommendation: Establish a baseline with the simplest viable single-agent workflow. Introduce multiple agents only when the task calls for parallel execution, review by several roles, or a division of responsibilities for tool use.
```

##### Multiple Agents vs. a Single LLM

```text
Single LLM:
- One model does everything.
- Simple and inexpensive.
- Limited quality.

Multiple agents:
- Several models divide the work.
- More complex and slightly more expensive.
- May substantially reduce omissions in tasks that lend themselves to division and review.
```

#### Key Points

1. **Multiple agents suit complex tasks that can be divided and need review. They don't automatically outperform a single AI.**
   - The work must lend itself to division, cross-checking, and combining results.
   - Costs may be no lower. Measure them in practice.

2. **A standardized protocol is available (A2A).**
   - It lets different AI agents work together.
   - Standards are still evolving. Before deployment, check the current specification and the maturity of available implementations.

3. **There are four main patterns.**
   - Pipeline, parallel, debate, and hierarchical.
   - Choose the pattern that fits your task.

4. **Multi-agent collaboration is an engineering approach worth learning.**
   - It suits complex, high-risk tasks that require review.
   - Establish a single-agent baseline before deciding whether you need multiple agents.

#### Learning Resources

##### Technical Documentation

- Official AutoGen documentation: Multi-agent architectures
- LangChain Docs: Implementing multi-agent systems
- OpenAI Agents SDK: The official agent framework and practical examples

##### Hands-On Projects

- Build a simple system with 2 AI agents: 1–2 hours
- Expand it to 3–4 agents: 2–4 hours
- Apply it to a real project: 1–2 weeks

##### Learning Path

```text
1. Understand the concepts (this chapter).
2. Try a simple system with 2 AI agents.
3. Learn the A2A protocol.
4. Implement your first production system.
5. Optimize and scale it.
```

#### Questions for Reflection

1. **Which complex task in your work could benefit substantially from multiple agents?**
   - Hint: Think of tasks that require several steps or perspectives.

2. **What's the hardest part of designing a multi-agent system?**
   - Hint: The challenge is organizational rather than technical. How do you define AI roles clearly and help agents work together efficiently?

3. **What would happen if A2A became an industry standard?**
   - Hint: Consider the API ecosystem, AI marketplaces, enterprise procurement...

#### Next Steps

- [ ] Understand the basics of multi-agent systems.
- [ ] Understand the four collaboration patterns.
- [ ] Implement a simple system with AutoGen or LangChain.
- [ ] Try it in your own project.

---

> **Found an error or have a suggestion?** [Open an issue](https://github.com/yeasy/ai_beginner_guide/issues) or [submit a pull request](https://github.com/yeasy/ai_beginner_guide/pulls).

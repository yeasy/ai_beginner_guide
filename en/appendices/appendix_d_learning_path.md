# Appendix D. Learning Paths

> Choose a starting point, set a practical goal, and decide how to assess your progress.

---

Tracks A and B specify where to begin, what to produce, and how to assess the result. The three stages that follow outline a longer course of study. If you don’t program yet, you can leave Track B until you have learned Python in Stage 3.

## Learning Agreement for Tracks A and B

### Track A: Basic Users

**Prerequisites**

- No programming or advanced math background required
- Access to a browser and any conversational AI tool
- A real task that involves no sensitive information

**Deliverables**

- A record of three rounds of prompt refinement
- A fact-checking checklist
- A workflow card for your chosen task that lists its steps, which ones AI handles, and how you check the results

**Completion Criteria**

- Explain the differences among AI, machine learning, and deep learning in your own words
- Compare the outputs from all three rounds and explain why you made each change
- Cite sources for key facts and flag uncertainties
- Recognize risks involving privacy, hallucinations, and automated actions that exceed authorized limits

### Track B: Advanced Skills for Engineers

**Prerequisites**

- Meet the Track A completion criteria or have equivalent knowledge and skills
- Python 3.11+
- Ability to run Python files from the command line
- A computer that can run computations on its CPU

**Deliverables**

- Five experiment result dictionaries and accompanying self-assessments
- A record of one failure and the steps you took to troubleshoot it
- A minimal AI workflow design

**Completion Criteria**

- Reproduce the experiments using the fixed inputs and obtain results within the expected ranges
- Explain why each check passed or failed
- Complete all five experiments without online APIs or API keys
- Relate the evaluation results to the core concepts in the corresponding chapters

### Track B: Five Experiments and Their Corresponding Chapters

| Experiment | Chapter or Section | Required Results | Automated Check |
| --- | --- | --- | --- |
| `01_ml_basics.py` | Chapter 4 | Linear regression metrics report | `evaluate()` returns `passed=True` |
| `02_structured_output.py` | Section 12.2 | Validation results for three structured outputs | `evaluate()` returns `passed=True` |
| `03_dl_overfitting.py` | Chapter 5 | Training and validation losses and the early stopping point | `evaluate()` returns `passed=True` |
| `04_rag_minimal.py` | Section 12.5 | Retrieval hits, context, and answer | `evaluate()` returns `passed=True` |
| `05_agent_evals.py` | Chapter 14 | Agent evaluation report covering two cases | `evaluate()` returns `passed=True` |

All five experiments use fixed inputs and run locally on the CPU alone. For expected ranges, troubleshooting instructions, and the self-assessment rubric, see [Appendix E](../labs/README.md).

## Three Stages of Development

The times below are rough estimates based on about five hours of study a week. They will vary with your background and pace.

### Stage 1: AI User

**Goal**: Use AI tools for everyday tasks and check the results.
**Time**: 1–2 weeks
**Topics**:
1. **Learning the tools**: Choose one or two conversational AI tools from [Appendix B](appendix_b_tools.md). Learn to ask questions, upload files, and check answers.
2. **Prompting basics**: Use the [BROKE framework](../11_prompt_basics/11.2_principles.md) to spell out the background, role, objectives, and key results.
3. **Everyday applications**: Try using AI to write weekly reports, translate articles, and plan trips.
4. **Images and video**: Generate a few images with Jimeng and a short video with Kling.

**Milestone**: You can decide when to use a search engine and when to use AI, and you verify the key facts AI gives you.

### Stage 2: AI Power User

**Goal**: Understand the basics of how AI works, solve more complex problems, and build automated workflows.
**Time**: 1–3 months
**Topics**:
1. **Advanced prompting**: Learn techniques such as [chain-of-thought (CoT) prompting](../12_prompt_advanced/12.1_chain_of_thought.md), [structured output](../12_prompt_advanced/12.2_structured_output.md), and iterative refinement.
2. **Building a knowledge base**: Use a [low-code platform](../14_agents/14.3_no_code_platform.md) to build a knowledge base so that AI consults the materials you provide before answering. The underlying technique, retrieval-augmented generation (RAG), is covered in [Section 12.5](../12_prompt_advanced/12.5_context_engineering.md).
3. **Workflow automation**: Use Dify or Zapier to bring AI into your daily work. One example is “fetch news automatically → summarize it with AI → send the summary to your phone.”
4. **Underlying concepts**: Read Chapters 4 through 6 to understand [Transformers](../05_deep_learning/5.3_architectures.md), tokens, and overfitting.

**Milestone**: You have built an agent or workflow that colleagues use.

### Stage 3: AI Developer

**Goal**: Build AI-powered products or fine-tune models.
**Time**: 3–6 months or more
**Topics**:
1. **Programming basics**: Learn enough Python to write and debug small programs on your own.
2. **API development**: Learn to call a large language model API and add AI capabilities to a website or app.
3. **Development frameworks**: Get to know frameworks such as LangChain and LlamaIndex.
4. **Model fine-tuning**: This step is optional. Fine-tune a small open-weight model on a specific dataset.

**Milestone**: You have released an AI application or contributed code to an open-source project on GitHub.

## Advice for Most People

For most people, Stage 2 is enough. Go on to Stage 3 if you want to develop AI applications yourself.

## A Final Word

AI can turn data into a chart or an idea into a first draft. What the chart should show and whether the draft is right are still for you to judge.

## What Should You Do Next?

1. **Try a real task**: Choose a tool from Appendix B and use it for something you already need to do.
2. **Fill in the gaps**: If the answers aren’t good enough, consult the official prompting guides in Appendix C. To connect to an API, learn the basics of Python.
3. **Repeat the test**: When a tool is updated, try the same task again and compare the results.

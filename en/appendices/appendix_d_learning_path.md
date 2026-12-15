# Appendix D. Learning Paths

> Choose a starting point, set a practical goal, and decide how to assess your progress.

---

Tracks A and B specify where to begin, what to produce, and how to assess the result. The three stages that follow outline a longer course of study.

## Learning Agreement for Tracks A and B

### Track A: Basic Users

**Prerequisites**

- No programming or advanced math background required
- Access to a browser and any conversational AI tool
- A real task that involves no sensitive information

**Deliverables**

- A record of three rounds of prompt refinement
- A fact-checking checklist
- A workflow card for one of your own use cases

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

All five experiments use fixed inputs and run locally on the CPU alone. For expected ranges, troubleshooting instructions, and the self-assessment rubric, see [`labs/README.md`](../labs/README.md).

## Three Stages of Development

## Stage 1: AI User

**Goal**: Become proficient with mainstream AI tools and use them to work more efficiently at home and on the job.
**Time**: 1–2 weeks
**Topics**:
1. **Tool proficiency**: Sign up for conversational AI tools such as ChatGPT, Claude, and Kimi and learn to use them confidently.
2. **Prompting basics**: Learn to structure a basic prompt around a role, background information, and constraints.
3. **Everyday applications**: Try using AI to write weekly reports, translate articles, and plan trips.
4. **Multimodal AI**: Try generating a few images with Midjourney or Kling AI to get a feel for AI art.

**Milestone.** You can decide when to use a search engine such as Baidu and when an AI assistant is more suitable.

## Stage 2: AI Power User

**Goal**: Understand how AI works, solve complex problems, and build automated workflows.
**Time**: 1–3 months
**Topics**:
1. **Advanced prompting**: Master techniques such as [chain-of-thought (CoT) prompting](../12_prompt_advanced/12.1_chain_of_thought.md), [structured output](../12_prompt_advanced/12.2_structured_output.md) (specifying the output format), and iterative refinement.
2. **Building a knowledge base**: Learn to build a knowledge base with a [low-code platform](../14_agents/14.3_no_code_platform.md) so AI can answer questions using your private data. The underlying technique is retrieval-augmented generation (RAG), covered in [Section 12.5](../12_prompt_advanced/12.5_context_engineering.md). In simple terms, the AI consults the materials you provide before answering.
3. **Workflow automation**: Start using Coze and Zapier to integrate AI into your daily workflows (for example, fetch news automatically -> summarize it with AI -> send the summary to your phone).
4. **Underlying concepts**: Read the first half of this book to understand [Transformers](../05_deep_learning/5.3_architectures.md), tokens, and overfitting.

**Milestone.** You have built a custom GPT or agent that colleagues can use.

## Stage 3: AI Developer

**Goal**: Build AI-powered products or fine-tune models.
**Time**: 3–6 months or more
**Topics**:
1. **Programming basics**: Learn enough Python to make API calls. You don’t need to go much deeper.
2. **API development**: Learn to call the OpenAI API and integrate AI capabilities into your website or app.
3. **Development frameworks**: Learn to use frameworks such as LangChain and LlamaIndex.
4. **Model fine-tuning**: Try fine-tuning an open-source model such as LLaMA on a specific dataset.

**Milestone.** You have released an AI application or contributed code on GitHub.

## Advice for Most People

**Stage 2** covers most everyday and professional needs. Stage 3 is for readers who want to develop AI applications themselves.

## A Final Word

In *The Matrix*, Morpheus offers Neo a choice between two pills, one revealing the truth and the other preserving an illusion. The choices you make with AI are more practical. You can turn data into a chart or develop a first idea into a draft. In either case, you decide what the result should convey and how to check it.

## What Should You Do Next?

1. **Try a real task.** Select a tool from Appendix B and use it to complete a task you already need to do.
2. **Build your skills**: If the quality of AI-generated output becomes a bottleneck in your workflow, consult the official prompting guides recommended in Appendix C or learn enough Python to connect to an API.
3. **Keep experimenting.** As tools change, revisit the same task and compare the results.

# AI for Beginners

Learn how AI works and how to use it in everyday life. No programming experience required.

**[Read online](https://baohua.ai/books/ai_beginner_guide/en/)** · [Chinese edition](https://baohua.ai/books/ai_beginner_guide/) · [GitBook (Chinese)](https://yeasy.gitbook.io/ai_beginner_guide/di-yi-bu-fen-ai-ji-chu-ru-men/01_ai_intro)

[Contents on GitHub](https://github.com/yeasy/ai_beginner_guide/blob/main/en/SUMMARY.md) · [English PDF preview](https://github.com/yeasy/ai_beginner_guide/releases/download/preview-pdf/ai_beginner_guide-en.pdf) · [Chinese PDF preview](https://github.com/yeasy/ai_beginner_guide/releases/download/preview-pdf/ai_beginner_guide.pdf) · [PDF releases](https://github.com/yeasy/ai_beginner_guide/releases/latest)

<img src="../cover.jpg" width="210" alt="Cover of the Chinese edition of AI for Beginners">

## About This Book

Artificial intelligence (AI) powers voice assistants and chatbots. It also helps cars navigate traffic and clinicians diagnose disease.

How does deep learning differ from other forms of machine learning? How do tools such as ChatGPT, Claude, and Gemini work? Which tasks can they help you complete more efficiently?

This book assumes no prior knowledge of AI. It uses familiar examples to explain the underlying technology, then shows how to apply it at work and at home.

## Where to Start

- **AI fundamentals.** Start with [Chapter 1](01_ai_intro/README.md) to see what different kinds of AI can do.
- **Practical exercise.** Ask an AI assistant to plan a weekend trip. Use the [BROKE framework](11_prompt_basics/11.2_principles.md) to specify your budget, available time, and destination. Check the revised itinerary against each requirement.
- **Programming exercise.** If you know the basics of AI and can run Python scripts, read [Machine Learning](04_machine_learning/README.md) and try the [linear regression lab](labs/README.md).

[Appendix D](appendices/appendix_d_learning_path.md) lists prerequisites, exercises, and ways to assess your progress for both the general and engineering tracks.

<details>

<summary>Reading paths by interest</summary>

- **Humanities and workplace applications.** Read Chapters 1–3, then practice using tools and writing prompts, starting with [Chapter 10](10_ai_tools/README.md). Finish with selected sections of [Chapter 15](15_ethics_future/README.md).
- **AI products.** Read Chapters 1–3 and 10–13, paying particular attention to the [examples in Chapter 13](13_scenarios/README.md).
- **Management and decision-making.** Read Chapters 1–3, then continue with [Chapter 14](14_agents/README.md) for an overview of agents, risks, and technology trends.

</details>

## How the Book Is Organized

- **[Part I](01_ai_intro/README.md), Chapters 1–3.** The basic concepts, history, and applications of AI.
- **[Part II](04_machine_learning/README.md), Chapters 4–9.** Machine learning, deep learning, large language models, and multimodal AI.
- **[Part III](10_ai_tools/README.md), Chapters 10–13.** AI tools, prompt design, and context engineering.
- **[Part IV](14_agents/README.md), Chapters 14–16.** Agents, safety, ethics, AI hardware, and quantum computing.

## Further Reading

- [Prompt Engineering Guide](https://baohua.ai/books/prompt_engineering_guide/en/) covers task decomposition and prompt design.
- [Agentic AI Guide](https://baohua.ai/books/agentic_ai_guide/en/) examines agent architectures and collaboration.
- [LLM Internals](https://baohua.ai/books/llm_internals/en/) explains the Transformer, training, and inference.

<details>

<summary>More books in the series</summary>

- [Context Engineering Guide](https://baohua.ai/books/context_engineering_guide/en/)
- [Claude Technical Guide](https://baohua.ai/books/claude_guide/en/)
- [AI Security Guide](https://baohua.ai/books/ai_security_guide/en/)
- [OpenClaw Guide](https://baohua.ai/books/openclaw_guide/en/)
- [Harness Engineering Guide](https://baohua.ai/books/harness_engineering_guide/en/)

</details>

## Feedback and Contributions

[Report an error or suggest a change](https://github.com/yeasy/ai_beginner_guide/issues) on GitHub, or [submit a pull request](https://github.com/yeasy/ai_beginner_guide/pulls).

<details>

<summary>Preview the book locally</summary>

Install [mdPress](https://github.com/yeasy/mdpress) and run the following command from the repository root. Open `http://localhost:9000` to switch between English and Chinese. The command was tested with mdPress 0.23.1.

```bash
mdpress serve
```

For the same version installed via the Homebrew cask `mdpress-cli`, use `mdpress-cli serve`.

Both PDF previews track the default branch. The releases page lists published editions.

</details>

## License

This book is licensed under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).

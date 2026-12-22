# 附录 C：推荐阅读与学习资源

> 想继续深入，可以从这里的官方文档、论文和课程中挑选。

---

## 官方文档

查询产品的最新功能、限制和示例，先看官方文档。

- **[OpenAI Prompt Engineering Guide](https://developers.openai.com/api/docs/guides/prompt-engineering)**：OpenAI 官方的提示词教程，部分示例需要懂一点编程。
- **[Claude Cookbooks](https://github.com/anthropics/claude-cookbooks)**：Claude 官方的代码示例合集（Jupyter Notebook 形式），覆盖工具调用、RAG、多模态、提示词缓存等常见做法。
- **[Hugging Face LLM Course](https://huggingface.co/learn/llm-course)**：免费的大语言模型课程（原名 NLP Course），需要熟练使用 Python，最好先学过深度学习入门课。

## 经典论文

想深入理解技术原理，可以读以下几篇论文：

1. **[Attention Is All You Need](https://arxiv.org/abs/1706.03762) (2017)**
   - 提出了 [Transformer](../05_deep_learning/5.3_architectures.md) 架构，今天的大模型大多以它为基础。
2. **[Language Models are Few-Shot Learners](https://arxiv.org/abs/2005.14165) (2020)**
   - GPT-3 的论文。它表明，扩大模型规模后，只需在提示词中给出几个示例，模型就能较好地完成许多任务。
3. **[Chain-of-Thought Prompting Elicits Reasoning in Large Language Models](https://arxiv.org/abs/2201.11903) (2022)**
   - 提出了[思维链](../12_prompt_advanced/12.1_chain_of_thought.md)提示，改善了大模型在算术、常识和符号推理任务上的表现。
4. **[Shaping AI's Impact on Billions of Lives](https://arxiv.org/abs/2412.02730) (2024)**
   - 由 Mariano-Florentino Cuéllar、Jeff Dean、David Patterson 等作者撰写，提出了把 AI 研究引向公共利益的一组原则和 18 个具体里程碑。

## 课程与教程

- **[DeepLearning.AI](https://www.deeplearning.ai/)**（吴恩达）：
  - 《[AI for Everyone](https://www.coursera.org/learn/ai-for-everyone)》：面向非技术人员的 AI 入门课，适合零基础读者。
  - 《[ChatGPT Prompt Engineering for Developers](https://www.deeplearning.ai/courses/chatgpt-prompt-eng)》：免费短课，约 1 小时 40 分钟，需要基本的 Python 知识。
  - 《[Deep Learning Specialization](https://www.coursera.org/specializations/deep-learning)》：系统的深度学习系列课程，需要编程基础。
- **[李宏毅（台大）](https://www.youtube.com/@HungyiLeeNTU)**：
  - 用中文讲授机器学习，常以宝可梦等例子解释概念，适合初学者。
- **[Andrej Karpathy](https://karpathy.ai/)**：
  - OpenAI 创始成员、前特斯拉 AI 总监。“[Deep Dive into LLMs like ChatGPT](https://www.youtube.com/watch?v=7xTGNNLPyMI)”面向大众讲解大模型的原理；“[Let's build GPT](https://www.youtube.com/watch?v=kCc8FmEb1nY)”带着观众用代码实现一个小型 GPT。
- **[Fast.ai](https://www.fast.ai/)**：
  - 杰瑞米·霍华德（Jeremy Howard）主讲，先动手做出应用，再讲原理，适合有一些编程经验的人。
- **[《动手学深度学习》](https://zh.d2l.ai)**（亚历山大·斯莫拉；第一版与阿斯顿·张、李沐等合著）：
  - 免费在线阅读，用可运行的代码讲解经典模型，适合会编程的读者。

## 研究博客

1. **[OpenAI Research](https://openai.com/research)**
   - 发布 GPT 系列等模型的研究进展。
2. **[Anthropic Research](https://www.anthropic.com/research)**
   - 关注 AI 安全、可解释性和 Claude 的研究进展。
3. **[Google DeepMind](https://deepmind.google/discover/blog/)**
   - 介绍 Gemini、AlphaFold 等模型和科学研究，技术性较强。
4. **[Meta AI](https://ai.meta.com/blog/)**
   - 发布 Llama、Muse 等系列模型的进展。
5. **[Microsoft Research](https://www.microsoft.com/en-us/research/blog/)**
   - 内容从基础理论到实际应用都有涉及。

## 工具箱

- **[Hugging Face Papers](https://huggingface.co/papers/trending)**：查看热门论文和对应的代码实现。Papers with Code 停止运营后，其域名也跳转到此页。
- **[Product Hunt](https://www.producthunt.com/topics/artificial-intelligence)**：浏览每天新发布的 AI 产品。

**选课提醒**：

警惕承诺几天速成、渲染焦虑的付费课。先看官方文档和免费试听内容，再判断课程是否适合自己。

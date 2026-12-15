## Chapter Summary

### Core Concepts

#### Three Types of AI Chips

| Chip Type | Performance | Power Consumption | Cost | Main Uses |
|---------|------|------|------|---------|
| GPU (H100/B200) | Top-tier | 700W (H100) / 1000W (B200) | $25k–40k per unit (H100) | Training, cloud inference |
| TPU (v5/v6) | Top-tier | Lower (official per-chip power figures unavailable) | Cloud usage | Training, inference |
| NPU (phones/laptops) | Moderate | A few watts | Amortized | Local inference |

No single chip is best for every application. The right choice depends on the workload.

#### Three Key Concepts in Quantum Computing

1. **Superposition**: A qubit can be in a superposition of 0 and 1. Multiple qubits can represent a high-dimensional state space. This parallelism yields a practical advantage only when an algorithm can use interference to amplify the correct answer.

2. **Entanglement**: Two qubits can become entangled, producing measurement results with strong correlations that have no classical equivalent. These correlations cannot transmit information faster than light. Many quantum algorithms rely on entanglement for their advantage.

3. **Interference**: Quantum states can reinforce or cancel each other. Algorithms use this property to cancel out incorrect answers and amplify correct ones.

#### Problems Quantum Computers Handle Well

✓ **Factoring**: Shor's algorithm can theoretically speed up the factoring of large integers, but practical codebreaking still depends on the scale of fault-tolerant quantum computing
✓ **Molecular simulation**: Quantum computing may offer advantages for certain quantum chemistry and materials simulation tasks
✓ **Optimization**: Quantum computing may offer advantages for problems with suitable structures, but it cannot accelerate every optimization problem
✓ **Quantum machine learning**: Research remains largely exploratory. Practical advantages need to be verified for each task and data structure

✗ **General AI**: NLP and visual recognition (no significant advantage)

### The State of the Field in 2026

#### Hardware Advances

- GPUs: The H100 and B200 dominate, but Chinese chips are catching up
- Qubits: Counts have reached 1000+, but error rates still need to fall
- Timeline: General-purpose, fault-tolerant quantum computing still depends on breakthroughs in error correction, logical qubits, and systems engineering. It's too early to give a firm date

#### Industry Landscape

- United States: Leads in GPUs and quantum computing
- China: Catching up quickly, especially in quantum theory
- Intense competition: Whoever achieves the first breakthrough in quantum error correction wins

### What This Means for You

#### Short Term (2026–2028)

- GPUs will continue to dominate AI
- Quantum computing will remain largely confined to research and specialized experiments
- **What to do:** Focus on GPU optimization and cloud deployment

#### Medium Term (2028–2032)

- Quantum computing may begin to prove useful in specific areas of simulation, optimization, or cryptanalysis research
- GPUs and quantum computers will coexist
- **What to do:** If your work involves optimization or simulation, start learning quantum computing

#### Long Term (2032+)

- Hybrid computing will become widespread
- The next generation of AI may require knowledge of quantum computing
- **What to do:** Keep learning, but there's no need to specialize

### Learning Path

**For most AI engineers:**
1. Understand the trade-offs among GPUs, TPUs, and NPUs
2. Know when to choose each type of chip
3. Learn the basic concepts of quantum computing.

**For those who want to go deeper:**
1. Learn Qiskit or Cirq for quantum programming
2. Read quantum ML papers on arXiv
3. Experiment on the IBM Quantum Platform

### Answers to Key Questions

**Q: Will quantum computing replace AI?**
A: Classical and quantum hardware are likely to complement each other. Quantum processors may accelerate particular steps while classical hardware handles most of the work.

**Q: Do I need to learn quantum computing now?**
A: A grasp of the basic concepts is sufficient for most readers. Practical programming matters more for those working directly in the field.

**Q: Can China catch up with the United States in AI chips?**
A: China may achieve breakthroughs in specific areas of quantum computing. Catching up in GPUs is harder because it involves manufacturing processes, supply chains, and software ecosystems. Progress will continue in 2026–2030, but quantum breakthroughs have no firm timetable.

**Q: Which investment has the most potential, GPUs, TPUs, or quantum computing?**
A: For application developers, GPUs have a wider range of immediate uses. Quantum computing offers longer-term research opportunities.

### Lessons from This Chapter

1. **Hardware shapes software design.** The available chips constrain the size, speed, and cost of AI applications.

2. **Different forms of computing can coexist.** Classical, quantum, and hybrid systems suit different workloads.

3. **China’s position varies by field.** Progress in quantum computing and the gap in GPU performance need separate assessments.

4. **Demand for quantum computing skills** may grow over the next five to ten years as research moves into applications.

### Further Questions for Review

1. **Cost analysis:** If training a model on H100 GPUs costs $1 million, would Google Cloud TPUs be cheaper? (Hint: It depends on training time.)

2. **Potential applications:** If you had access to a working quantum computer, what would you use it for?

3. **Competitive landscape:** How do you think the market shares of GPUs, TPUs, and NPUs will change over the next 5 years?

4. **Ethics:** If quantum computing could break all existing encryption, what would that mean for privacy and security?

---

> **Found an error or have a suggestion?** [Open an issue](https://github.com/yeasy/ai_beginner_guide/issues) or [submit a pull request](https://github.com/yeasy/ai_beginner_guide/pulls).

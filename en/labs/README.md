# Appendix E. Lab Code for Engineers

The [labs directory](https://github.com/yeasy/ai_beginner_guide/tree/main/labs) contains five reproducible experiments for Track B. They use fixed inputs, run on the CPU alone, and require no online APIs or API keys. The Python 3.11+ standard library is all you need. Each file exposes two stable entry points. `run_experiment()` returns serializable results, and `evaluate(result)` returns an evaluation report with an overall `passed` flag and individual `checks`.

## Requirements for Track B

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

## Five Experiments and Their Corresponding Chapters

| Experiment | Chapter or Section | Required Results | Automated Check |
| --- | --- | --- | --- |
| `01_ml_basics.py` | Chapter 4 | Linear regression metrics report | `evaluate()` returns `passed=True` |
| `02_structured_output.py` | Section 12.2 | Validation results for three structured outputs | `evaluate()` returns `passed=True` |
| `03_dl_overfitting.py` | Chapter 5 | Training and validation losses and the early stopping point | `evaluate()` returns `passed=True` |
| `04_rag_minimal.py` | Section 12.5 | Retrieval hits, context, and answer | `evaluate()` returns `passed=True` |
| `05_agent_evals.py` | Chapter 14 | Agent evaluation report covering two cases | `evaluate()` returns `passed=True` |

## Fixed Inputs, Expected Ranges, and Troubleshooting

| Experiment | Fixed Inputs | Expected Range | Common Failures and Troubleshooting |
| --- | --- | --- | --- |
| 01 Linear regression | Random seed 42, 100 synthetic home prices, 80/20 split | Slope 4.5–5.5, RMSE 20–70, R² > 0.9 | If the results change, check that the seed, sample count, and split order are unchanged. |
| 02 Structured output | One valid object, one object with extra fields, and one malformed JSON input | Booleans `true / false / false`, in that order. Integers 1 and 0 fail. | If the object with extra fields passes, check that the validator still rejects extra fields. |
| 03 Overfitting | Random seed 42, 12 noisy training samples and 81 noisy validation samples, 4000 epochs of training a high-capacity model | Best epoch < 4000, final validation loss higher than the best value | If validation loss never rises again, check whether the noise, learning rate, or validation set has changed. |
| 04 Minimal RAG | A fixed local corpus and the question “How does RAG relate to context engineering?” | The top hit contains RAG. The context lists all hits. The answer quotes them in order, with no additions or omissions. | If there are no hits, check the tokenization rules and confirm that the corpus still contains RAG. |
| 05 Agent evaluation | Two fixed questions, three answers per question | Average relevance ≥ 0.8 across six answers. Every answer is grounded. Token sets match across the three answers to each question. | Check relevance, faithfulness, and consistency on the same batch to locate an outlier. |

## Running the Experiments

Run any of the following experiments from the repository root:

```bash
python3 labs/01_ml_basics.py
python3 labs/02_structured_output.py
python3 labs/03_dl_overfitting.py
python3 labs/04_rag_minimal.py
python3 labs/05_agent_evals.py
```

Run all automated checks at once:

```bash
python3 -m unittest -v tests.test_labs
```

If a script won’t start, first run `python3 --version` to confirm that you have Python 3.11 or later. Then check that you ran the command from the repository root. The experiments don’t read account, network, or model service settings. Keep API keys out of the code and your troubleshooting notes.

## Self-Assessment Rubric

Score each experiment from 0 to 3 using the rubric below. Include one sentence of supporting evidence for each score.

- **0 points**: The script didn’t run, and you have no record of a reproducible error.
- **1 point**: The script runs, but `evaluate()` fails. You’ve saved the failed results and recorded your hypotheses about the cause.
- **2 points**: `evaluate()` passes, and you can describe the inputs, metrics, and expected ranges.
- **3 points**: You can vary one factor while preserving the fixed baseline, explain how the results change, and restore the baseline.

You must score at least 2 points on each of the five experiments to complete the Track B labs. Keep separate records of any explorations for 3 points. Do not overwrite the fixed baseline or relax the thresholds for automated checks.

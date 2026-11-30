# Week 03 – Prompting

Topic: prompt frameworks (RTF, ICIO, CoT, ReAct) and evaluating LLM outputs.

- Task 1: prompts per framework (`*_prompt.txt`) plus outputs and a comparison report.
- Tasks 2–4: datasets and evaluation scripts live in each task's `data/` folder:
  - `Task_2/data/evaluate_retrieval_predictions.py` scores restaurant retrieval predictions.
  - `Task_3/data/calculate_row_f1.py` computes row-level F1.
  - `Task_4/data/analyze_frameworks.py` compares the frameworks.
- Run scripts from inside their `data/` folder. They use the standard library only.
- Prediction CSVs belong in the task's `data/` folder. Stray copies exist in the repo root.

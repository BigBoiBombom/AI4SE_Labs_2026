# Week 06 – Implementation

Topic: building a small RAG pipeline over a code repository.

- Task 1: `AI4SE_Playground/` is a cloned sample Python package (`playground`) with `unittest` tests.
  It is the corpus for later tasks. Don't refactor it.
- Pipeline: Task 2 `chunk_repository.py` writes `repository_chunks.json`. Task 3 `create_embeddings.py`
  writes `chunk_embeddings.json`. Task 4 `retrieve_chunks.py` handles retrieval. Task 5
  `rag_coding_agent.py` is the agent and writes `task5_run.json`.
- Each step reads the previous step's JSON. Re-run downstream steps after changing an upstream one.
- `missing_code.json` (in `Assignments/`) lists the code the agent must fill in.
- Task 5 needs `pip install -r requirements.txt` and an API key in `Task_5/.env`. Never expose the key.

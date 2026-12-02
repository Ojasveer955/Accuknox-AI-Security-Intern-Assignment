# AccuKnox AI Security Engineer Assignment

Submission repository for the **AccuKnox AI Security Engineer** assignment. Every question document and script is linked below, with runtime prerequisites and assumptions documented explicitly.

---

## Repository Structure

```text
.
├── README.md
├── problem-statement-1/
│   ├── q1_books_api.md
│   ├── q1_books_api.py
│   ├── q2_scores_chart.md
│   ├── q2_scores_chart.py
│   ├── q3_csv_to_sqlite.md
│   ├── q3_csv_to_sqlite.py
│   ├── q4_complex_python.md
│   └── q5_complex_database.md
├── problem-statement-2/
│   ├── q1_skill_ratings.md
│   ├── q2_llm_chatbot_architecture.md
│   └── q3_vector_databases.md
└── problem-statement-3/
    └── proud_project.md
```

---

## Assignment Index

### Problem Statement 1: Data Retrieval, Visualization, SQLite & Complex Code

| Question | Topic | Document | Script / External Source |
| :--- | :--- | :--- | :--- |
| **Q1** | API Data Retrieval & Storage | [q1_books_api.md](problem-statement-1/q1_books_api.md) | [q1_books_api.py](problem-statement-1/q1_books_api.py) |
| **Q2** | Data Processing & Visualization | [q2_scores_chart.md](problem-statement-1/q2_scores_chart.md) | [q2_scores_chart.py](problem-statement-1/q2_scores_chart.py) |
| **Q3** | CSV Data Import to SQLite | [q3_csv_to_sqlite.md](problem-statement-1/q3_csv_to_sqlite.md) | [q3_csv_to_sqlite.py](problem-statement-1/q3_csv_to_sqlite.py) |
| **Q4** | Most Complex Python Code | [q4_complex_python.md](problem-statement-1/q4_complex_python.md) | [`src/acsrf/orchestrator/nodes.py`](https://github.com/Ojasveer955/Agentic-Cloud-Security-and-Remediation-Framework/blob/main/src/acsrf/orchestrator/nodes.py) |
| **Q5** | Most Complex Database Code | [q5_complex_database.md](problem-statement-1/q5_complex_database.md) | [`src/acsrf/graph/ingest_real.py`](https://github.com/Ojasveer955/Agentic-Cloud-Security-and-Remediation-Framework/blob/main/src/acsrf/graph/ingest_real.py) |

---

### Problem Statement 2: Self-Rating, LLM Chatbot Architecture & Vector Databases

| Question | Topic | Document |
| :--- | :--- | :--- |
| **Q1** | Technical Self-Assessment (LLM, DL, AI, ML) | [q1_skill_ratings.md](problem-statement-2/q1_skill_ratings.md) |
| **Q2** | LLM Chatbot Architecture & Security | [q2_llm_chatbot_architecture.md](problem-statement-2/q2_llm_chatbot_architecture.md) |
| **Q3** | Vector Databases Deep Dive & Selection | [q3_vector_databases.md](problem-statement-2/q3_vector_databases.md) |

---

### Problem Statement 3: Project Showcase

| Question | Document | Featured Repository | Summary |
| :--- | :--- | :--- | :--- |
| **Featured Project & 3 Lines on Why It's Hard** | [proud_project.md](problem-statement-3/proud_project.md) | [`Agentic-Cloud-Security-and-Remediation-Framework` (ACSRF)](https://github.com/Ojasveer955/Agentic-Cloud-Security-and-Remediation-Framework) | An original research on a Deterministic approach to agentic discovery and remediation of cloud misconfigurations (presented at a international cybersecurity conference, c0c0n 2026, in the technical & research track), detailing the three core engineering challenges across graph ingestion, bounded multi-turn correlation, and dependency-safe Terraform remediation. |

---

### Running the Scripts

Run each script from inside `problem-statement-1/`:

```bash
cd problem-statement-1
python q1_books_api.py
python q2_scores_chart.py
python q3_csv_to_sqlite.py
```

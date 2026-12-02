# Question 2: Key Architectural Components of an LLM-Based Chatbot

**Question:**
> "What are the key architectural components to create a chatbot based on LLM? Please explain the approach on a high-level"

---

## High-Level Approach

On its own, an LLM is stateless, lacks access to private company data, and mixes trusted instructions with untrusted user text in a single token stream. A production chatbot therefore separates offline data preparation from live request handling and continuous logging/evaluation:

```mermaid
flowchart TB
    subgraph Offline["Offline Data Ingestion Pipeline"]
        direction LR
        DS[Internal Docs / DBs / APIs] --> ING[Parser & PII Scrubber]
        ING --> CHK[Chunking & Metadata + ACL Tagging]
        CHK --> EMB[Embedding Model]
        EMB --> VDB[(Vector DB + Keyword Index)]
    end

    subgraph Online["Online Inference & Request Pipeline"]
        direction TB
        U[User / Client UI] --> GW[API Gateway<br/>AuthN/AuthZ, Rate Limits, Token Quotas]
        GW --> IG[Input Guardrails<br/>Prompt Injection, Jailbreak & PII Filter]
        IG --> ORCH[Orchestration Engine<br/>Memory, Prompt Assembly & Tool Router]

        ORCH <--> MEM[(Conversation Store<br/>Short-Term + Summarized Memory)]
        ORCH <--> TOOLS[Sandboxed Tools / APIs<br/>Least-Privilege Execution]
        ORCH --> RET[Retrieval Layer<br/>Hybrid Search + RBAC Pre-Filter + Reranker]
        RET <--> VDB

        ORCH --> LLM[LLM Inference Layer<br/>Model Router, System Prompt Isolation, Streaming]
        LLM --> OG[Output Guardrails<br/>Hallucination Check, Secret/PII Redaction]
        OG --> U
    end

    subgraph Ops["Observability & Governance"]
        direction LR
        LOG[Audit Logs & Traces]
        EVAL[Offline/Online Evals & Feedback]
    end

    IG -.-> LOG
    ORCH -.-> LOG
    LLM -.-> LOG
    OG -.-> LOG
    LOG --> EVAL
```

---

## Key Components

### 1. Offline Data Ingestion Pipeline
- **Sources & Parsing (`DS` → `ING`)**: Pulls internal wikis, DBs, and APIs incrementally, preserving structure (headings, tables, code) and stripping PII/secrets *before* embedding so sensitive values never end up inside shared vectors.
- **Chunking & ACL Tagging (`CHK`)**: Splits docs along logical sections and tags every chunk with provenance and access metadata (`tenant_id`, allowed roles, timestamp).
- **Embedding & Indexing (`EMB` → `VDB`)**: Uses a pinned embedding model (matching the online query encoder) and indexes both dense vectors and keywords (BM25/sparse) so queries match both paraphrased intent and exact strings like error codes or CVE IDs.

### 2. Online Inference & Request Pipeline
- **API Gateway (`GW`)**: Verifies caller identity (`AuthN`/`AuthZ` via JWT/OIDC) and enforces rate limits and token quotas. Permissions always come from the gateway token, never the prompt.
- **Input Guardrails (`IG`)**: Filters prompt injections/jailbreaks upfront and masks sensitive data (like pasted API keys or PII) before hitting orchestration or external models.
- **Orchestration Engine (`ORCH`)**: Assembles prompts with clear boundaries between system instructions and untrusted retrieved text, loads recent + summarized history from **Conversation Store (`MEM`)** to cap context growth, and dispatches schema-validated calls to **Sandboxed Tools (`TOOLS`)** running under the user's least-privilege permissions (with confirmation gates on write actions).
- **Retrieval Layer (`RET` ↔ `VDB`)**: Runs hybrid search with **RBAC pre-filtering** inside the index lookup (so unauthorized docs never reach the prompt), then uses a reranker to keep only the top few relevant chunks.
- **LLM Inference (`LLM`) & Output Guardrails (`OG`)**: Routes simple queries to smaller/faster models and complex ones to stronger models while streaming responses. `OG` checks claims against retrieved context and runs a final PII/secret redaction scan before returning output to `U`.

### 3. Observability & Governance
- **Audit Logs & Evals (`LOG` → `EVAL`)**: Logs redacted traces across `IG`, `ORCH`, `LLM`, and `OG` (latency, tokens, doc IDs, guardrail hits) to power regression/prompt-injection eval suites and user feedback loops.

---

## Security Controls Summary

| Risk | Primary Enforcement & Control |
| :--- | :--- |
| **Prompt Injection** | `IG` screens obvious payloads, `ORCH` isolates system instructions from retrieved text, and `TOOLS` enforces strict argument schemas. |
| **Unauthorized RAG Access** | `CHK` attaches ACL tags, `GW` establishes verified identity, and `RET` applies RBAC pre-filters inside `VDB` before ranking. |
| **PII / Secret Leakage** | `ING` scrubs docs pre-embedding, `IG` masks user inputs, `OG` scans final output, and `LOG` redacts telemetry. |
| **Over-Privileged Tools** | `TOOLS` executes in sandboxes using user-delegated least-privilege tokens and human confirmation for state changes. |
| **Hallucinations & Token Abuse** | `RET` reranking + `OG` citation checks curb fabrication; `GW` quotas, `MEM` summarization, and `ORCH` step caps prevent cost spikes. |

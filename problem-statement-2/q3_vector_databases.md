# Question 3: Vector Databases and Selection for a Hypothetical Problem

**Question:**
> "Please explain vector databases. If you were to select a vector database for a hypothetical problem (you may define the problem) which one will you choose, and why?"

---

## 1. Vector Databases vs. Traditional Databases

Relational DBs use B-trees for exact matches and ranges (`WHERE tenant_id = 'acme'`), and full-text engines (BM25/Lucene) match exact tokens. Neither handles meaning when phrasing differs: searching *"block public bucket reads"* misses a doc titled *"Enforcing S3 BlockPublicAcls"* if those exact words do not overlap.

A **vector database** indexes dense embeddings ($\mathbf{v} \in \mathbb{R}^d$, typically 384–3072 dims) and retrieves nearest neighbors by geometric distance (Cosine, Dot Product, or $L_2$) combined with metadata filtering.

| Aspect | Relational DB (B-Tree) | Full-Text Engine (BM25) | Vector Database (ANN + Payload Index) |
| :--- | :--- | :--- | :--- |
| **Lookup** | Exact values & ranges | Keyword frequency | Geometric proximity in $\mathbb{R}^d$ + metadata filters |
| **Best At** | ACID data & joins | Exact IDs, CVEs, keywords | Semantic intent & unstructured text |
| **Gap** | No semantic ranking | Misses synonyms/paraphrases | Blurs exact tokens; approximate recall at scale |

### How It Works & Key Failure Modes
- **ANN Indexing & Quantization**: Scanning every vector ($O(N \cdot d)$) is too slow past a few million rows, so vector DBs use approximate indexes like **HNSW** (multi-layer proximity graphs tuned via `M`, `efConstruction`, `efSearch`) or **IVF** ($k$-means clusters). Quantization (`int8` scalar for ~4× RAM savings, or PQ/BQ with full-precision `mmap` rescoring on disk) keeps memory costs bounded.
- **Security & Retrieval Pitfalls**:
  1. *Post-filter recall collapse*: Filtering by `tenant_id` *after* global top-$k$ drops results to zero for small tenants.
  2. *Multi-tenant leaks (BOLA)*: Relying on app-only or LLM-supplied filters risks cross-tenant exposure.
  3. *Pre-embedding leaks*: Embeddings can leak sensitive terms via inversion, so PII/secrets must be stripped before indexing.

---

## 2. Hypothetical Problem & Selection: Qdrant

- **Problem**: A **Multi-Tenant Cloud Security & Policy Copilot** indexing **20M–50M chunks** (CIS/SOC 2 baselines, tenant IAM/K8s manifests, sensitivity-tiered runbooks) with strict `tenant_id` + `clearance_level` isolation, mixed natural-language + exact CVE/IAM queries (`s3:GetObject`, `CVE-2024-3094`), and a **<100ms p95** retrieval budget.
- **Why Qdrant**:
  1. **Filterable HNSW**: Payload indexes (`create_payload_index` on `tenant_id`, `clearance_level`) build filter-aware edges into HNSW so narrow tenant slices keep high recall and sub-50ms latency.
  2. **Single-Call Hybrid Search**: Stores dense + sparse (BM25/SPLADE) vectors in one collection with RRF fusion in a single `query_points` call, catching both intent and exact CVEs/IAM actions without syncing a separate search cluster.
  3. **RBAC & Tenant Isolation**: `jwt_rbac: true` enforces collection-scoped `access` and `value_exists` token revocation. Because Qdrant v1.16.0 deprecated inline JWT `payload` filters, shared collections enforce gateway-built `Filter(must=[...])` from verified OIDC claims (or separate collections for strict compliance tenants).
  4. **Resource Footprint**: Written in Rust with `int8` quantization (~4× RAM cut, shrinking 50M × 1536 vectors from ~307 GB to ~77 GB) and NVMe `mmap` rescoring, avoiding Kafka/etcd operational overhead.

---

## 3. Comparison With Alternatives

| Dimension | **Qdrant** *(Selected)* | **PostgreSQL + `pgvector` (0.8+)** | **Milvus** |
| :--- | :--- | :--- | :--- |
| **Filtered ANN** | Filterable HNSW + payload indexes | HNSW/IVFFlat + `hnsw.iterative_scan` | Partitioned HNSW / DiskANN + bitset masks |
| **Hybrid Search** | Native dense + sparse with RRF | SQL CTEs (`<=>` + `tsvector`/BM25) | Native dense + sparse with RRF |
| **Access Control** | `jwt_rbac: true` + gateway `Filter` / silo collections | Native `FORCE ROW LEVEL SECURITY` | Collection/partition RBAC |
| **ACL Sync** | Eventual (via CDC/API upserts) | **Zero-lag ACID** with relational ACLs | Eventual (segment flushes) |
| **Best Fit** | 1M–100M+ vectors, filtered hybrid RAG | <10M–50M vectors already on Postgres | 100M–1B+ vectors (K8s, etcd, Pulsar/S3) |

- **`pgvector` (0.8+) wins** below ~10M–50M chunks if you already run Postgres and need same-transaction ACID ACL revocation (`FORCE ROW LEVEL SECURITY` + `hnsw.iterative_scan`). **Milvus wins** past hundreds of millions of vectors needing disaggregated K8s storage/compute.

---

## 4. Secure Retrieval Flow

```mermaid
flowchart LR
    USR["Authenticated User"] --> AUTH["Auth Service: Issues Scoped JWT (tenant_id, clearance)"]
    AUTH -->|"User Query + Scoped JWT"| EMB["Query Embedder: Dense + Sparse Vectors"]

    subgraph QDR["Qdrant Engine (jwt_rbac: true)"]
        direction TB
        RBAC["JWT Access Verification & Mandatory Filter (tenant_id, clearance)"]
        HNSW["Filterable HNSW Traversal (Payload Indexes: tenant_id, doc_type)"]
        SPARSE["Sparse Lexical Index (Exact CVEs, IAM Actions, ARNs)"]
        RRF["Reciprocal Rank Fusion (Single-Call Hybrid Scoring)"]
        RBAC --> HNSW
        RBAC --> SPARSE
        HNSW --> RRF
        SPARSE --> RRF
    end

    EMB -->|"Dense/Sparse Query + JWT"| RBAC
    RRF -->|"Authorized Top-K Chunks"| RERANK["Cross-Encoder Reranker"]
    RERANK -->|"Top-N Grounded Context"| LLM["LLM Inference Layer"]
```

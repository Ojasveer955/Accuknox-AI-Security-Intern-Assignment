# Q4: Most Complex Python Code

## Prompt Question

> Send a link to the most complex Python code you have written

## Submission Link

- **File:** [`src/acsrf/orchestrator/nodes.py`](https://github.com/Ojasveer955/Agentic-Cloud-Security-and-Remediation-Framework/blob/main/src/acsrf/orchestrator/nodes.py)

## Technical Summary

`nodes.py` defines LangGraph orchestrator node functions operating over `ACSRFState`, returning partial state updates merged by the state graph.

### Pipeline Nodes

| Node | Documented Role / Mechanism |
| --- | --- |
| `enumerate_node` | Enumeration stage node in the orchestration pipeline |
| `ingest_node` | Validates Cypher labels using `validate_label` during ingestion |
| `graph_summary_node` | Computes entity/security statistics and enforces token-budget gating (`estimated_tokens < 100000`) for deep analysis |
| `graph_scan_node` | Runs deterministic BFS/shortest-path Cypher scan and CVSS scoring seeded at cycle `0` |
| `correlate_node` | Runs the multi-turn investigation loop |
| `iam_agent_node` | Performs specialized IAM privilege-escalation verification |
| `human_escalation_node` | Human escalation node in the orchestration pipeline |
| `hitl_gate_node` | Provides the `interrupt_before` human approval gate |
| `remediate_node` | Runs 3-stage Neo4j hydration and Pass-2 entity-grouped batching (up to 5 findings per Terraform `.tf` patch) |

### `remediate_node` Hydration & Batching

- **3-Stage Neo4j Hydration:**
  - Policy lookup tiers with shared/AWS-managed policy checks
  - Neighbor dependency discovery
  - Category-specific `SG` / `EC2` / `S3` context enrichment
- **Pass-2 Batching:**
  - Entity-grouped batching covering up to `5` findings per Terraform (`.tf`) patch

### Cross-Cutting Controls

- **`_check_cancel`:** Cooperative cancellation across orchestration steps.
- **`audit_log`:** Per-node execution tracing.
- **Error Handling:** Isolated error-phase routing.

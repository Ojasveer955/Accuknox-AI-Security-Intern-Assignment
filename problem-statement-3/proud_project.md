# Project Showcase

## Question 1: One link of your project you built that you're proud of.

https://github.com/Ojasveer955/Agentic-Cloud-Security-and-Remediation-Framework

Agentic Cloud Security and Remediation Framework (ACSRF) — presented on the c0c0n 2026 technical & research track on a deterministic approach to agentic discovery and remediation of cloud misconfigurations.

## Question 2: 3 lines on why it's hard.

1. Transforming messy, nested AWS IAM, EC2/network, and S3 telemetry into an idempotent Neo4j attack graph (`MERGE`/`UNWIND`) requires deterministic permission-to-edge semantics—such as flattening S3 public access flags and expanding actions into `CAN_READ_BUCKET`, `CAN_WRITE_BUCKET`, and `CAN_ADMIN_BUCKET`—without losing policy nuance.
2. Preventing attack-path hallucinations by keeping path-existence judgments out of the LLM and enforcing them deterministically in the Neo4j graph DB via Cypher queries (paired with BFS pre-scans, IAM escalation verification, and loop/token guards), meaning an attack path only exists if a query actually returns it.
3. Generating production-safe Terraform remediation patches that avoid breaking live dependencies requires running multi-tier Neo4j policy hydration, shared/AWS-managed policy detection, and neighbor dependency discovery behind a mandatory human-in-the-loop approval gate.

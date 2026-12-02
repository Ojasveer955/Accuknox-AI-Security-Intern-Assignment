# Q5: Most Complex Database Code

## Prompt Question

> Send a link to the most complex database code you have written

## Submission Link

- **File:** [`src/acsrf/graph/ingest_real.py`](https://github.com/Ojasveer955/Agentic-Cloud-Security-and-Remediation-Framework/blob/main/src/acsrf/graph/ingest_real.py)

## Technical Summary

`ingest_real.py` implements idempotent, `MERGE`-only Neo4j Cypher batch ingestion (`UNWIND`) driven by `ingest_real_enum(driver, enum_data)`.

### Node Ingestion & Account Linking

Resources are ingested across the following node labels and linked to their accounts via `IN_ACCOUNT`:

| Node Labels | Account Link Relationship |
| --- | --- |
| `Account`, `IAMRole`, `IAMUser`, `IAMPolicy`, `EC2Instance`, `SecurityGroup`, `S3Bucket`, `Internet` | `IN_ACCOUNT` |

### Schema Adaptation & Deduplication

- **`_merge_s3_buckets_batch`:** Adapts nested data for Neo4j property constraints by flattening nested `publicAccessBlock` dicts into explicit booleans (`blockPublicAcls`, `ignorePublicAcls`, `blockPublicPolicy`, `restrictPublicBuckets`).
- **Serialization:** Serializes nested values to JSON strings.
- **`_dedupe_pairs`:** Deduplicates edge pairs before batch relationship ingestion.

### Deterministic Security-Relationship Expansion

- `HAS_POLICY`
- `ATTACHED_TO`
- `CAN_REACH` (with `fromPort`, `toPort`, `proto` properties)
- `CAN_ACCESS_BUCKET`
- Cypher `FOREACH` action-to-edge projections:
  - `CAN_READ_BUCKET`
  - `CAN_WRITE_BUCKET`
  - `CAN_ADMIN_BUCKET`

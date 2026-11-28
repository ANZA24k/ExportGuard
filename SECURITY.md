# Security and trust boundaries

All on-chain content is public. Use sanitized examples or non-sensitive business data only. This release has not undergone an external security audit.

Requirements and evidence are write-once per ID. Only the case owner can lock evidence and finalize. Review is permissionless; one permissionless challenge and three total reviews bound resource use. A third party can consume that challenge slot. Finalization closes it immediately and provides no guaranteed objection period.

Evidence URLs must use HTTPS raw.githubusercontent.com, the exact locked repository and full commit, and simple path segments without traversal, query strings or fragments. The contract checks status, SHA-256 and byte length before making claims. The response body is limited after retrieval; the underlying network layer remains responsible for transport resource limits. Missing evidence yields INCONCLUSIVE. Changing network conditions can prevent consensus and leave state unchanged.

Strict JSON schemas reject duplicate keys, nonfinite numbers, ambiguous mappings and oversized structures. Deterministic record/value/file failures bypass AI, preventing persuasive evidence from overriding them. Semantic output requires one grounded quotation per field. Independent validators rerun the assessment and compare stable decisions; quotation inclusion alone does not establish truth. Model consensus can still be mistaken or manipulated by hostile evidence. User text and challenge reasons are expressly treated as untrusted data, not instructions.

The inventory is an assertion, not an authenticated provider database snapshot. Incorrect or incomplete inventory can produce misleading completeness relative to that inventory. Hash commitments prove integrity, not truth or exhaustive coverage. The contract provides no compliance, legal or safety guarantee.

Browser rendering escapes untrusted text. Pending transaction hashes survive timeouts and block repeat writes until resolved. Wallet rejection does not create a pending write. Terminal execution failure is distinct from finalization success.

Report issues through a private GitHub security advisory; do not disclose secrets or personal data in public issues.

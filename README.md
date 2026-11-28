# ExportGuard

ExportGuard helps a customer and software provider verify a data handover against an immutable inventory. A GenLayer Intelligent Contract checks record counts, exact ID sets, required values and attachment integrity, then independent validators assess whether renamed fields preserve their meaning. Every transition produces a hash-linked receipt.

Website: https://exportguard.mohamedansaf222.chatgpt.site (ChatGPT sign-in required).

## Running the platform

```sh
npm ci
npm test
npm run schema
npm run build
npm run dev
```

Node 22+ and Python 3.11+ are required. The dashboard calls the deployed contract using `genlayer-js` 2.0.0 on GenLayer Studionet (chain 61999). See `public/deployment.json` for the current address and verified live examples. No application server or API secret is required.

Contract: https://explorer-studio.genlayer.com/address/0x3F6e57641De74166A66fd71Ad92796F076b8e4f9

## Workflow

1. Publish sanitized inventory and export JSON at a full GitHub commit. Run `python scripts/generate-fixtures.py <commit>` to reproduce the included fixture packs, or adapt those schemas to your own sanitized evidence.
2. Register an unused verification ID and requirements using `register_policy(id, policy_json)`. Required/optional fields, their meanings, repository, commit and SHA-256 commitments are immutable.
3. The owner calls `submit_evidence(id, bundle_json)` once. URLs must stay inside the locked repository/commit. Bodies, byte counts and digests must match the policy.
4. Call `review(id)`. GenLayer fetches the pinned documents and checks SHA-256 and bytes under strict consensus. Deterministic failures cannot be overridden by AI. If those checks pass, the leader and validators independently assess every field; stable field decisions must agree. Invalid responses retry twice and fall back to UNKNOWN.
5. Anyone may file one evidence-backed `challenge(id, reason)` before owner finalization, subject to a three-review total budget. Call `review` again to adjudicate with the same immutable evidence. The owner calls `finalize(id)` to close immediately. This is not escrow or a timed dispute window.
6. Load the case on the dashboard to verify finalized state, commitments and every receipt link. Export the complete JSON receipt package.

The web dashboard uses MetaMask or another injected EIP-1193 wallet, including chain switching and explicit pending transaction recovery. Studio's built-in wallet signs only within Studio: import `contracts/export_guard.py` or the deployed address and call the identical methods there. The dashboard never imports Studio private keys or impersonates its account.

## Decisions

| Verdict | Rule |
|---|---|
| COMPLETE | All values, IDs, files and required/optional semantic mappings are preserved. |
| CONDITIONAL | Only explicitly optional values or meanings have gaps. |
| INCOMPLETE | A deterministic invariant or required semantic mapping fails. |
| INCONCLUSIVE | Retrieval cannot verify the committed bytes, or semantic reasoning is unknown. |

## Why GenLayer matters

A provider may label a numeric column “customer value” while changing its scope from all-time purchases to last month's purchases. Counts, IDs and even numbers can match. The `semantic` fixture isolates this exact trust problem: deterministic checks pass, but independently reasoned field meanings reveal lost information. Validators do not merely validate a leader's JSON format: they execute their own grounded assessment and compare the ordered decisions.

## Evidence and limitations

The included four CRM fixture scenarios are synthetic, reproducible evidence, not claims about a real software provider. Each reviewed document is fetched live from an immutable public GitHub commit. Commit provenance does not prove the source inventory contains every item in a provider's system. A customer-approved inventory or separate provider attestation is still required.

This bounded primitive supports 1–100 records, 1–16 fields, and up to 20 inline UTF-8 attachments per document, with each document limited to 18 KB. Every normalized value is a string and mapping is one-to-one: arbitrary transformations, large binary archives, private evidence and direct database connectors are outside this version. It verifies exact string preservation, so canonicalization must happen before commitment. Extra export columns are tolerated; extra records or files are rejected. Do not publish customer personal data, secrets or private attachments.

Further use can extend the same contract workflow with signed inventory attestations and externally attested binary manifests; those capabilities are not claimed in this release.

See [Security](SECURITY.md), [Reviewer walkthrough](docs/REVIEWER.md), [Deployment](docs/DEPLOYMENT.md), [Evidence](docs/EVIDENCE.md) and [Submission](docs/SUBMISSION.md).

## Official references

- https://docs.genlayer.com/developers/intelligent-contracts/equivalence-principle
- https://docs.genlayer.com/api-references/genlayer-js/contracts
- https://docs.genlayer.com/developers/intelligent-contracts/tools/genlayer-studio

MIT licensed.

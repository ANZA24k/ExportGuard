# Reviewer walkthrough

Open the dashboard, choose Verification desk and inspect the four evidence packs. They are generated from the versioned `fixtures` documents at commit `09ef9968fa8eaf556c7948ac4f6a9d8a0e509962`.

| Pack | Expected verdict | Distinguishing check |
|---|---|---|
| complete | COMPLETE | Every required and optional field, record and attachment preserved |
| missing | INCOMPLETE | One customer removed; ID set/count mismatch |
| semantic | INCOMPLETE | Values unchanged, lifetime scope changed to last month |
| conditional | CONDITIONAL | One explicitly optional note missing |

Use a new unique case ID for writes. Connect an injected wallet or open the deployed contract in Studio and use its inbuilt account. Register policy JSON, submit bundle JSON and call review. Read finalized `get_audit(id)` and each `get_receipt(id, sequence)`. A successful transaction is not itself proof of COMPLETE: inspect the stored verdict.

The evidence page reads the contract and validates hashes locally; it does not substitute fixtures for contract results. Without a wallet, finalized state is still readable. No MetaMask extension is installed in the test browser, so its signing path must be distinguished from actual Studio wallet testing.

For challenge testing, call challenge with a concrete mapping objection, review again, then owner finalize. Source policy and evidence remain unchanged. Export receipts and independently recompute canonical JSON SHA-256 to verify the chain and current state.

Run `npm test` for 27 Python cases at mocked external boundaries and five JavaScript tests for canonicalization, receipt tampering and transaction recovery. These local tests are not live consensus evidence. See EVIDENCE.md for live results and limitations.

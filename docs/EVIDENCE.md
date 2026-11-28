# Live verification evidence

Verified on 28 November 2026 using GenLayer Studionet (chain 61999), Normal / Full Consensus mode and Studio's built-in account `0xcD72fA5B6A496d84B4A10bCFF31D3B7c12346a9e`.

Contract: https://explorer-studio.genlayer.com/address/0x3F6e57641De74166A66fd71Ad92796F076b8e4f9

Deployed source SHA-256: `36597fd4a78c09cf4de96d0c7db1de5f115e8f037725ab6d2ec07cbbd86742a5`. The verification script compares the full deployed source with `contracts/export_guard.py` before reading state.

| Case | Live outcome | Evidence |
|---|---|---|
| EG-LIVE-COMPLETE | COMPLETE | Same records, values, attachments and semantic meanings. Challenge and adjudication exercised. |
| EG-LIVE-SEMANTIC | INCOMPLETE | Deterministic checks pass. Independent semantic consensus identifies lifetime value replaced by last month's subtotal. |

These outcomes come from real finalized contract reads, not local fixture simulation. `verification.json`, case records and receipts contain independently recomputable state, evidence, policy, result and receipt commitments. The source evidence is synthetic CRM data, fetched live from GitHub commit `09ef9968fa8eaf556c7948ac4f6a9d8a0e509962`; no claim is made that it came from a production provider.

## Transactions

| Operation | Transaction |
|---|---|
| Deploy | [Explorer](https://explorer-studio.genlayer.com/transactions/0xe605e52e6f3f1626f64f1231c044e10e3cd2520745bd34d1a259cfd92e3778b4) |
| Register complete case | [Explorer](https://explorer-studio.genlayer.com/transactions/0x06df5bdb5334797f1dd56640b7189df86f5c62f92d594bd8974001a4f7eaea1d) |
| Lock complete evidence | [Explorer](https://explorer-studio.genlayer.com/transactions/0xf88c1562dad5485f1ccdad4991ed9f1127787752edd960b8f809d61a64d8ff66) |
| Review complete case | [Explorer](https://explorer-studio.genlayer.com/transactions/0x7a760299bdc16950f9b0fdb9ab7cc7154f5051ce90bf6f16f3e9c90e2b167bae) |
| Register semantic case | [Explorer](https://explorer-studio.genlayer.com/transactions/0x01982a632760e30ef53849380728bb4b4faf65f6163488da357f4e14414d6a74) |
| Lock semantic evidence | [Explorer](https://explorer-studio.genlayer.com/transactions/0x44b76299ac03142058f544caa4900f9eb5694eb22eedd763da90011076560ae9) |
| Review semantic case | [Explorer](https://explorer-studio.genlayer.com/transactions/0x0805321b158713cf96fbd4de579387c84fe989e97281d7c9185e40ed44b0cb72) |
| Challenge complete case | [Explorer](https://explorer-studio.genlayer.com/transactions/0xa8d1df994c0faecadb47192bc5e02be49037c1c8169a54233254b7bf91e72e81) |
| Finalize complete case | [Explorer](https://explorer-studio.genlayer.com/transactions/0x736deffa11ff86cd6ffada43f4ad129b4718d982cd6f2b37b1fa6400b1f30b6e) |
| Adjudicate complete case | [Explorer](https://explorer-studio.genlayer.com/transactions/0x786bbacc8fbee30d2d907feb91a8afc434ed3cfe45397afb2c8159744c48d930) |

`live-transactions.json` contains compact RPC receipts with execution status, consensus mode and validator rounds. Use `node scripts/inspect-tx.mjs <hash>` to retrieve a full raw response locally; large raw transaction responses are excluded from Git.

## Local and browser checks

32 automated tests pass (27 contract tests with mocked external boundaries, 5 JavaScript tests). The hosted GenVM schema compiler accepts all eight public methods. The production Vite build passes.

Browser QA checked the dashboard layout, navigation, evidence scenario switching, missing-wallet feedback, finalized contract reads, semantic findings and local receipt-chain verification. No MetaMask extension is installed in the browser. Live signing therefore used Studio's built-in account; an actual MetaMask approval was not tested. This distinction is intentional and must remain clear in submission claims.

The missing-record and optional-gap cases have local automated coverage; their expected results must not be represented as live transactions unless separately executed. No public social post or narrated video was published as part of this release.

# Deployment

Network: GenLayer Studionet, chain 61999.

Contract: `0x3F6e57641De74166A66fd71Ad92796F076b8e4f9`.

Deployment transaction: `0xe605e52e6f3f1626f64f1231c044e10e3cd2520745bd34d1a259cfd92e3778b4`.

Deploy the exact `contracts/export_guard.py` in GenLayer Studio using its built-in account and Normal (Full Consensus) mode. No constructor inputs. A dependency marker pins py-genlayer. Run `npm run schema` against the current Studio RPC before deployment. Do not use Leader Only mode as consensus evidence.

Copy the final contract address into `public/deployment.json`, compare `getContractCode` with the local source and execute the fixture lifecycle. Record transaction hashes and finalized reads. `node scripts/inspect-tx.mjs <hash>...` saves receipts. `npm run verify -- <case-id>...` checks deployed source, finalized records and receipt commitments.

The Vite app builds to `dist`. It can be served on a static host; `netlify.toml` contains build configuration. All RPC endpoints come from the pinned SDK chain preset. This release has no backend signing service, private keys, API tokens or wallet proxy. The Studio wallet remains confined to Studio.

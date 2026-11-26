# Which blockchains do financial institutions use for tokenized deposits?

Independent research, 26 November 2026. See the [research website](https://glimorr.github.io/rayls-tokenized-deposits-research/).

## Evidence boundary

Two issuer-linked JPMD contracts were read at finalized blocks using two providers each. This demonstrates deployed contract code and readable state, not customer activity or bank liabilities. The local experiment compiles unmodified upstream native ProductionErc20Token and RaylsAccessManagerV1, using the upstream mock endpoint and registry on Ganache. It is not a full Rayls Sovereign network, a production deployment, a security audit or a real bank deposit. No cross-chain transfer or fiat redemption was tested.

## Verify

Final read-only audit: `python3 research/final_audit.py local` checks exact transaction inputs, senders, revert selectors, events and state, including six synthetic in-memory evidence mutations. `python3 research/final_audit.py public --live` rechecks both public networks, reports unavailable endpoints and requires two matching providers per chain with no observed mismatch. Original provider identities remain in the original captures. No Docker required.

From this repository, run `python3 research/verify.py` for archived receipt and response consistency. Run `python3 research/verify.py --live` for fresh read-only historical-block RPC checks on both public networks. This does not authenticate local receipts against a public chain. Provider history availability may change.

To reproduce the local experiment, use a separate copy (the script creates new evidence):
```sh
git clone https://github.com/Glimorr/rayls-tokenized-deposits-research.git replay
cd replay
mkdir -p upstream
git clone https://github.com/raylsnetwork/rayls-sovereign-contracts.git upstream/sovereign-contracts
git -C upstream/sovereign-contracts checkout ed8863885c8ed5d5d317d47a34c063907192687a
cd research
npm ci
node local.mjs
python3 verify.py
```
Node 22, Solidity 0.8.24, Ganache 7.9.2; optimizer 50, Paris EVM. The upstream mock registry is configurable, not actual network governance. A replay creates fresh local blocks and receipts; compare operations and balances, not transaction hashes. Public RPC checks are read-only and no credentials are needed. Public snapshot collector `public.py` expects the issuer product HTML saved locally as `jpm-product.html`; fetch the official page yourself before running it on a separate copy.

- [Issuer-linked contract evidence](evidence/issuer-links.json)
- [Base raw responses](evidence/base.json)
- [Ethereum raw responses](evidence/ethereum.json)
- [Local receipts and state](evidence/local.json)
- [Verification output](evidence/verification.txt)
- [Recording instructions](recording.md)


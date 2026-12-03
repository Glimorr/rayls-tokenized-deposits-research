# Which blockchains do financial institutions use for tokenized deposits?

Independent research, 26 November 2026. See the [research website](https://glimorr.github.io/rayls-tokenized-deposits-research/).

## Short answer

Financial institutions use both public blockchains and private permissioned networks for tokenized deposits. J.P. Morgan offers JPM Coin on Base and Ethereum, Citi operates its own private blockchain, and HSBC demonstrated a specific Canton settlement pilot; Rayls Sovereign provides documented institution-controlled deposit infrastructure rather than evidence of live bank adoption.

### Selected institutional examples (26 November 2026)

| Institution / platform | Network | Use case | Adoption status |
| --- | --- | --- | --- |
| J.P. Morgan | Base and Ethereum | JPM Coin USD deposit token for institutional clients | [Institutional offering](https://www.jpmorgan.com/kinexys/jpm-coin); [Ethereum announcement](https://www.jpmorgan.com/payments/newsroom/jpm-coin-live-on-ethereum) |
| Citi | Citi-operated private permissioned blockchain | Token Services for Cash, payments and liquidity | [Commercial service](https://www.citigroup.com/global/news/press-release/2024/citi-token-services-marks-new-milestone) |
| HSBC | Canton Network | Uber liquidity and settlement pilot | [Specific pilot](https://www.about.us.hsbc.com/newsroom/press-releases/uber-completes-pilot-of-a-first-ever-on-chain-liquidity-and-settlement-solution-on-a-public-network) |
| Rayls Sovereign | Institution-controlled ledgers | Tokenised deposit management | [Documented infrastructure](https://docs.rayls.com/docs/rayls-node-use-cases-tokenised-deposit?utm_source=github&utm_medium=community&utm_campaign=the_rail&utm_content=glimor); not established production bank adoption |

### Independent evidence

- Two issuer-linked contracts on Base and Ethereum were read at finalized blocks with two RPC providers per network. This establishes deployed code and readable state, not customer adoption or bank liabilities. See [issuer links](evidence/issuer-links.json), [Base responses](evidence/base.json) and [Ethereum responses](evidence/ethereum.json).
- Seven local operations using upstream Rayls token and access-manager contracts matched expectations; four rejected operations left balances and supply unchanged. This was a Ganache test with upstream mocks, not real deposits, cash redemption or production behavior. See [local receipts](evidence/local.json) and [verification output](evidence/verification.txt).

Read the [original published Deep Answer](https://medium.com/@Glimor/blockchains-tokenized-deposits-7732a2b18d8b) and [interactive research website](https://glimorr.github.io/rayls-tokenized-deposits-research/).

Documentation update, 4 December 2026: this summary and site metadata improve discoverability; the original evidence, scripts and reviewed release are preserved at [the original commit](https://github.com/Glimorr/rayls-tokenized-deposits-research/tree/b0aeab709b1a2a6321f284124e7798f06e2ffeef). The current manifest describes the updated presentation.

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


# Recording instructions

Use the published repository or local E:\Rayls-Nov-Week4\release. Record only read-only commands. No private keys or wallets needed.

## Video 1 — Checking JPM Coin on Base and Ethereum (60–90 seconds)
Ubuntu:
```sh
cd /mnt/e/Rayls-Nov-Week4/release
python3 research/final_audit.py public --live
```
Show both LIVE_PINNED_BLOCK_PASS lines and the named matching endpoints. If an endpoint is unavailable, retain the line and distinguish it from a data mismatch; do not record a PASS unless two endpoints match per network. Then open the issuer's [product page](https://www.jpmorgan.com/kinexys/jpm-coin), [BaseScan](https://basescan.org/token/0x7e0aedc93d9f898be835a44bfca3842e52416b82) and [Etherscan](https://etherscan.io/address/0xb2906cCED1b2c8330480414CeFA1eb52bDBd73A3). Show the address, not current market data.

Narration: "The research started from J.P. Morgan's own JPM Coin page, not a third-party token listing. On November 26, we checked the two linked contracts at finalized blocks on Base and Ethereum. Two RPC providers per chain returned matching code and token metadata. This read-only verifier repeats those exact block queries. Both deployments report JPMD with two decimals. That verifies contract state, not customer activity or bank liabilities."

## Video 2 — Testing deposit-token controls in native Rayls contracts (90–120 seconds)
```sh
cd /mnt/e/Rayls-Nov-Week4/release
python3 research/final_audit.py local
```
Show the seven local results slowly, then the published research site's lifecycle figure. Do not label archived local receipts as live chain verification. The underlying experiment ran on Ganache with native token and access-manager contracts plus upstream mock endpoint and registry.

Narration: "For the Rayls part, the research compiled native token and access-manager contracts at a pinned revision. This is a local contract test with mock network components, not a full Sovereign network or real deposits. The issuer minted one thousand simulated units, and customer A transferred two hundred fifty to B. Unauthorized minting and burning, insufficient balance and a frozen-node status each rejected the tested operation without changing balances. The issuer then burned one hundred units. The remaining balances were seven hundred fifty and one hundred fifty, matching the nine hundred unit supply. The saved receipt checker verifies callers, calldata, revert selectors and accounting, and detects six deliberate mutations of copies of the evidence."

YouTube: upload as public with these titles, the respective narration as a description or caption transcript, and links to the research repo and website. Embed video 1 after the public-chain check section, video 2 after the Rayls lifecycle section. Figures: use the PNG versions in figures/ if generated; otherwise the site can display SVGs. Disclose AI assistance as required by Medium; revise draft to reflect your own actual participation and review.


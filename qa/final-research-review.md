# Final pre-recording research audit

26 November 2026.

Original capture and local test files are unchanged. The additional verifier checks the exact caller and calldata, receipt-to-transaction and block associations, original expected status, revert selector, event amount and addresses, prior-state continuity and all measured balances. All seven archived operations passed. Six deliberately corrupted copies were rejected. These are consistency/tamper-detection tests of saved evidence, not proof of historical local consensus or an audit of protocol security.

The live pinned-block audit matched both original Base endpoints. Ethereum publicnode returned HTTP 403; dRPC and the additional Blast endpoint matched all queried values. The original provider identity remains in the original evidence. The recording script requires at least two complete matches per chain and does not ignore a returned mismatch. A provider error is reported as unavailable rather than evidence of a chain failure. Endpoint availability may change.

The issuer-linked addresses were also checked against the preserved issuer page digest. The pinned upstream source revision was checked. No Docker service is required for the Ganache contract-level setup or read-only recording verifier.

The article uses selected examples, separates commercial availability from pilot and documented capability, identifies the local EVM and upstream mocks, and does not assert real bank liabilities or full network operation. The optional Kansas City Fed reference was removed from the article because the workstation could not confirm access; it remains an optional site reference and is publicly indexed. The Medium article is a review draft until the author personally checks the evidence, records the demonstrations, edits the prose and publishes it with accurate AI assistance disclosure. No external RP score is asserted.

# nekofumi-kun

A personal agentic trading assistant project. The initial planned broker
integration is Alpaca; Interactive Brokers support may follow later.

## Status

This repository is at the planning stage. It does not contain a trading bot,
broker integration, or executable strategy yet. No installation or trading
setup is available.

## Direction

The project aims to explore an assistant that can help with trading workflows
through broker integrations. The intended development order is:

1. Design the assistant and its safety controls.
2. Prototype and test against Alpaca's paper-trading environment.
3. Evaluate Interactive Brokers integration after the Alpaca workflow is
   established.

These are plans, not implemented features. Any future live-trading capability
will require careful testing, monitoring, and explicit risk controls.

## Security and risk

Do not commit API credentials, private keys, account data, or trading records.
Keep secrets out of the repository and use paper trading for early experiments.
Automated trading can lose money through software errors or broker/API failures.
Read the [financial disclaimer](DISCLAIMER.md) before using any future trading
functionality.

## License

Licensed under the [Apache License, Version 2.0](LICENSE). The disclaimer
provides risk information; it does not change the license terms.

# nekofumi-kun

A personal agentic trading assistant project. The initial planned broker
integration is Alpaca; Interactive Brokers support may follow later.

## Status

This repository is at the planning stage. It contains Python dependency and
test configuration, but no trading bot, broker integration, or executable
strategy yet.

## Development setup

Install [uv](https://docs.astral.sh/uv/) (see the pinned version in the
[CI workflow](.github/workflows/code-quality.yml)), then run:

```sh
uv sync --locked
uv run --no-sync pytest -q
uv run --no-sync ruff check .
uv run --no-sync ruff format --check .
```

uv installs the Python version in `.python-version` if needed. The dependencies
are pinned in `pyproject.toml` and resolved in `uv.lock`: `alpaca-py` for future
broker/data access, `requests` for future HTTP data sources, and `pytest` for
tests. The initial smoke test only checks that these libraries can be imported;
it does not connect to a broker or place trades.

The Code Quality Checks workflow lints and checks Python formatting with Ruff
and lints all Markdown with markdownlint-cli2. It also checks Python syntax
and runs pytest on Ubuntu x64, Ubuntu ARM64, and macOS ARM64 for pull requests
to `main` and pushes to `main`. Ubuntu ARM64 checks the architecture used by
64-bit Raspberry Pi OS, but is not a substitute for testing on Raspberry Pi
hardware. Failed checks fail the workflow. Blocking merges also requires
the `lint and format` check and all three `test` matrix checks to be required
in the repository branch rules.

Renovate proposes updates to Python dependencies, the uv lockfile, and GitHub
Actions on pull requests. It also refreshes transitive dependencies in the lock
file. Patch updates get separate pull requests that Renovate merges after all
checks pass. Minor, major, and lockfile-only updates still need manual review.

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

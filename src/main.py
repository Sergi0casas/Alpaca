"""Command-line entry point for the agent."""

import argparse

from src.config import Settings
from src.strategy import decide


def check_config() -> int:
    settings = Settings()
    print(f"Paper trading: {settings.alpaca_paper}")
    print(f"Symbol: {settings.symbol}")
    print(f"Credentials configured: {settings.credentials_are_configured()}")
    if not settings.alpaca_paper:
        print("ERROR: This starter project must run in paper mode.")
        return 1
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="SPY Spread Sentinel")
    parser.add_argument("command", choices=("check-config", "decide"))
    args = parser.parse_args()

    if args.command == "check-config":
        return check_config()

    print(decide())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

"""Run secvul_agent.py with an OpenAI-compatible provider from Kimi config.toml."""
from __future__ import annotations

import argparse
import os
import sys
import tomllib
from pathlib import Path

HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

import secvul_agent  # noqa: E402


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--kimi-config", type=Path, required=True)
    parser.add_argument("--kimi-provider", default="opencode-go")
    args, runner_args = parser.parse_known_args()
    with args.kimi_config.open("rb") as handle:
        config = tomllib.load(handle)
    provider = config.get("providers", {}).get(args.kimi_provider)
    if not isinstance(provider, dict):
        parser.error(f"provider not found: {args.kimi_provider}")
    api_key = provider.get("api_key")
    if not isinstance(api_key, str) or not api_key.strip():
        parser.error(f"provider has no usable API key: {args.kimi_provider}")
    env_name = "OPENCODE_API_KEY"
    os.environ[env_name] = api_key.strip()
    argv = list(runner_args)
    if not any(a == "--base-url" or a.startswith("--base-url=") for a in argv):
        argv += ["--base-url", provider.get("base_url", "")]
    if not any(a == "--api-key-env" or a.startswith("--api-key-env=") for a in argv):
        argv += ["--api-key-env", env_name]
    for name, value in (provider.get("custom_headers") or {}).items():
        flag = f"{name}={value}"
        if flag not in argv and name not in " ".join(argv):
            argv += ["--header", flag]
    return secvul_agent.main(argv)


if __name__ == "__main__":
    raise SystemExit(main())

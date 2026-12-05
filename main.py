# Keep the output byte-for-byte stable across runs.
from pathlib import Path

TAGLINE = "Nightshift counts each payment in the real x402 agent-payments economy on-chain—correcting publicly"


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(TAGLINE, encoding="utf-8")


if __name__ == "__main__":
    main()

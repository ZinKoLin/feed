"""Build dist/*.json feeds. Usage: python tools\\build_feed.py [--out DIR]"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from app.config import Config  # noqa: E402
from app.publisher import build_and_publish  # noqa: E402


def main() -> int:
    parser = argparse.ArgumentParser(description="Build SK Live own feed JSON")
    parser.add_argument("--out", default=None, help="output dir (default: dist/)")
    parser.add_argument("--timeout", type=int, default=25)
    args = parser.parse_args()

    cfg = Config.from_env()
    cfg = Config(out_dir=Path(args.out) if args.out else cfg.out_dir,
                 sources_dir=cfg.sources_dir, timeout=args.timeout)
    index = build_and_publish(cfg)
    for name, info in sorted(index["feeds"].items()):
        print(f"{name:<10} {info['count']:>6} channels -> {info['file']}")
    for name, err in index["errors"].items():
        print(f"WARNING {name}: {err}", file=sys.stderr)
    print(f"index: generated_at={index['generated_at']} out={cfg.out_dir}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

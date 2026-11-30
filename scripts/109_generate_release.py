#!/usr/bin/env python3
"""Single mixed-generation driver for the A-line release (P0-1 / W1 X-12).

The release font is not the product of one command: `data/release-a.json` records a
primary GAN checkpoint (ep090), a hard-tail fill-in checkpoint (ep080), per-model
thresholds, `res` and `simplify`.  Historically the shipped `work/generated.jsonl`
mixed several parameter combinations and the recorded `reproduce` line did not include
`10_generate` at all.  This driver is the single entry point:

  * read the operating point from data/release-a.json (single source),
  * verify both checkpoint sha256 before doing anything,
  * print the exact argv (dry run by default),
  * with --confirm, run 10_generate and verify the synthetic row count.

It does NOT claim the historical 19,317-row file can be byte-reproduced; that file was
built across versions.  This is the reproducible path for the NEXT build.

    python3 scripts/109_generate_release.py                 # dry run
    python3 scripts/109_generate_release.py --confirm       # actually run
"""
from __future__ import annotations

import argparse
import hashlib
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def sha256(p: Path) -> str:
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--release-json", default=str(ROOT / "data" / "release-a.json"))
    ap.add_argument("--out", default=str(ROOT / "work" / "generated_release.jsonl"))
    ap.add_argument("--fallback-json", default=str(ROOT / "work" / "gan_fallback_release.json"))
    ap.add_argument("--workers", type=int, default=8, choices=range(1, 9))
    ap.add_argument("--limit", type=int, default=0, help="debug: only first N chars")
    ap.add_argument("--confirm", action="store_true", help="actually run (default: dry run)")
    ap.add_argument("--allow-overwrite", action="store_true",
                    help="allow --out to exist or be work/generated.jsonl")
    args = ap.parse_args()

    rel = json.loads(Path(args.release_json).read_text())
    gen = rel.get("generator", {})
    counts = rel.get("counts", {})
    required = ("primary_ckpt", "primary_threshold", "hardtail_ckpt", "hardtail_threshold",
                "res", "simplify")
    miss = [k for k in required if k not in gen]
    if miss:
        raise SystemExit(f"ABORT: release-a.json missing generator fields: {miss}")

    ck_primary = ROOT / gen["primary_ckpt"]
    ck_hard = ROOT / gen["hardtail_ckpt"]
    for label, path, key in (("primary", ck_primary, "primary_ckpt_sha256"),
                             ("hardtail", ck_hard, "hardtail_ckpt_sha256")):
        if not path.is_file():
            raise SystemExit(f"ABORT: {label} checkpoint missing: {path}")
        want = gen.get(key, "")
        got = sha256(path)
        if want and got != want:
            raise SystemExit(f"ABORT: {label} checkpoint sha256 {got[:16]} != recorded {want[:16]}")

    out = Path(args.out)
    if out.exists() and not args.allow_overwrite:
        raise SystemExit(f"ABORT: {out} exists; pass --allow-overwrite to replace")
    if out.resolve() == (ROOT / "work" / "generated.jsonl").resolve() and not args.allow_overwrite:
        raise SystemExit("ABORT: refusing to overwrite work/generated.jsonl without --allow-overwrite")

    cmd = [
        sys.executable, str(ROOT / "scripts" / "10_generate.py"),
        "--method", "gan",
        "--ckpt", str(ck_primary),
        "--ckpt-hardtail", str(ck_hard),
        "--threshold", str(gen["primary_threshold"]),
        "--hardtail-threshold", str(gen["hardtail_threshold"]),
        "--res", str(gen["res"]),
        "--simplify", str(gen["simplify"]),
        "--workers", str(args.workers),
        "--out", str(out),
        "--fallback-json", str(args.fallback_json),
    ]
    if args.limit:
        cmd += ["--limit", str(args.limit)]

    plan = {
        "release": rel.get("version"),
        "checkpoints": {"primary": gen["primary_ckpt"], "hardtail": gen["hardtail_ckpt"]},
        "sha256_16": {"primary": sha256(ck_primary)[:16], "hardtail": sha256(ck_hard)[:16]},
        "op_point": {k: gen[k] for k in ("primary_threshold", "hardtail_threshold", "res", "simplify")},
        "expected_synthetic": counts.get("synthetic"),
        "out": str(out),
        "fallback_json": args.fallback_json,
        "argv": cmd,
        "mode": "confirm" if args.confirm else "dry-run",
    }
    print(json.dumps(plan, ensure_ascii=False, indent=1))
    if not args.confirm:
        print("\nDRY-RUN: add --confirm to execute")
        return

    rc = subprocess.run(cmd, cwd=str(ROOT)).returncode
    if rc != 0:
        raise SystemExit(f"ABORT: 10_generate exit {rc}")
    n = sum(1 for _ in open(out, encoding="utf-8"))
    expected = counts.get("synthetic")
    if expected is not None and n != int(expected) and not args.limit:
        raise SystemExit(f"ABORT: generated {n} rows, expected synthetic={expected}")
    print(f"generated {n} rows -> {out} (expected synthetic={expected})")


if __name__ == "__main__":
    main()

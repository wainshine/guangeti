#!/usr/bin/env python3
"""E39/E40 evidence audit (W1 X-21): fall back to the retained JSONL generations.

E39 (complexity-weighted ep090) and E40 (hybrid ep090 + ep080 fill-in) are release
decisions whose numbers previously lived only in prose.  Two v1.6.x generations are
still on disk (`generated_v163.jsonl` = E39 final, `generated_v164.jsonl` = E40 hybrid),
so the composition and set differences can be recomputed without rerunning the models.

Writes:
  work/e39_e40_metrics.json   counts / rates / set diffs / provenance reconciliation
  work/guard_log.jsonl        per-char guard status reconstructed from the final src
                              (gen=primary pass, gen80=hardtail pass, base=both failed)

This does NOT recover the original guard reason codes (empty/ink/components); those were
never persisted.  The log is a status reconstruction and says so.

  python3 scripts/108_e39_e40_metrics.py
"""
from __future__ import annotations

import argparse
import collections
import datetime
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def load_src(path: Path) -> dict[str, str]:
    out: dict[str, str] = {}
    with open(path, encoding="utf-8") as fh:
        for line in fh:
            row = json.loads(line)
            out[row["char"]] = row.get("src", "")
    return out


def counts(m: dict[str, str]) -> dict[str, int]:
    return dict(collections.Counter(m.values()))


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--work", default=str(ROOT / "work"))
    ap.add_argument("--release-a", default=str(ROOT / "data" / "release-a.json"))
    ap.add_argument("--provenance", default=str(ROOT / "release" / "provenance.json"))
    ap.add_argument("--out", default="")
    ap.add_argument("--guard-log", default="")
    args = ap.parse_args()
    wd = Path(args.work)
    p163 = wd / "generated_v163.jsonl"
    p164 = wd / "generated_v164.jsonl"
    pcur = wd / "generated.jsonl"
    for p in (p163, p164):
        if not p.is_file():
            raise SystemExit(f"ABORT: missing {p}")

    m163 = load_src(p163)
    m164 = load_src(p164)
    cur = load_src(pcur) if pcur.is_file() else m164

    base163 = {c for c, s in m163.items() if s == "base"}
    base164 = {c for c, s in m164.items() if s == "base"}
    gen163 = {c for c, s in m163.items() if s != "base"}
    gen164 = {c for c, s in m164.items() if s != "base"}

    # E40 rule: primary pass -> gen; else hardtail pass -> gen80; else ribbon base.
    rule_violations = []
    for c, s in m164.items():
        if s not in ("gen", "gen80", "base"):
            rule_violations.append((c, f"unknown src {s}"))
        elif s == "gen" and m163.get(c) == "base":
            rule_violations.append((c, "gen in v164 but base in v163"))
        elif s == "gen80" and m163.get(c) != "base":
            rule_violations.append((c, "gen80 in v164 but not base in v163"))
        elif s == "base" and m163.get(c) != "base":
            rule_violations.append((c, "base in v164 but not base in v163"))
    if rule_violations:
        raise SystemExit(f"ABORT: E40 hybrid rule violated: {rule_violations[:8]}")

    if cur != m164:
        raise SystemExit("ABORT: generated.jsonl differs from generated_v164.jsonl")

    prov = json.loads(Path(args.provenance).read_text())
    prov_counts = dict(collections.Counter(prov.values()))
    release_a = json.loads(Path(args.release_a).read_text())
    rel_counts = release_a.get("counts", {})
    n_total = len(m164)

    # release provenance replaces 586 real_single chars with real glyphs:
    # raw v164 gen/gen80/base minus provenance gan_ep90/gan_ep80/ribbon_fb == 586.
    delta = {
        "gen": counts(m164).get("gen", 0) - prov_counts.get("gan_ep90", 0),
        "gen80": counts(m164).get("gen80", 0) - prov_counts.get("gan_ep80", 0),
        "base": counts(m164).get("base", 0) - prov_counts.get("ribbon_fb", 0),
    }
    delta_sum = sum(delta.values())
    real_delta = prov_counts.get("real", 0) - 1675
    if delta_sum != real_delta:
        raise SystemExit(f"ABORT: provenance reconciliation {delta_sum} != {real_delta}")

    metrics = {
        "generated_at": datetime.datetime.now().astimezone().isoformat(timespec="seconds"),
        "inputs": {
            "v163": {"path": str(p163), "bytes": p163.stat().st_size},
            "v164": {"path": str(p164), "bytes": p164.stat().st_size},
            "generated": {"path": str(pcur), "bytes": pcur.stat().st_size if pcur.is_file() else None},
            "provenance": str(args.provenance),
            "release_a": str(args.release_a),
        },
        "e39": {
            "rows": len(m163),
            "src": counts(m163),
            "fallback": len(base163),
            "fallback_rate": round(len(base163) / max(1, len(m163)), 4),
            "note": "E39 final = complexity-weighted ep090; baseline v1.6.2 fallback 1,833 (9.49%) is documented, not recomputed here",
        },
        "e40": {
            "rows": len(m164),
            "src": counts(m164),
            "fallback": len(base164),
            "fallback_rate": round(len(base164) / max(1, len(m164)), 4),
            "primary_pass": len(gen163 & gen164),
            "hardtail_rescued": len(base163 - base164),
            "fallback_still_failed": len(base164),
            "set_checks": {
                "base163_superset_of_base164": base164 <= base163,
                "gen80_is_subset_of_old_fallback": (gen164 - gen163) == (base163 - base164),
                "no_primary_pass_regressed_to_fallback": not (gen163 & base164),
            },
            "note": "v164 base is a strict subset of v163 base; every rescued char is gen80 and every base char was base before",
        },
        "provenance": {
            "counts": prov_counts,
            "release_a_counts": rel_counts,
            "raw_minus_provenance": delta,
            "delta_sum": delta_sum,
            "real_single": real_delta,
            "note": "difference = 586 real_single chars promoted from synthetic to real in v1.7.3",
        },
        "rule_violations": 0,
        "limitations": [
            "original guard reason codes (empty/ink/component diff) were never persisted; guard_log is reconstructed from final src",
            "pre-E39 generated JSONL (v1.6.2 baseline with 1,833 fallbacks) is not retained; its 9.49% comes from docs/EXPERIMENTS.md",
            "E39 '150 fallback chars 115->56' check needs rerunning the old checkpoint and is not recomputed",
        ],
    }
    out = Path(args.out) if args.out else wd / "e39_e40_metrics.json"
    out.write_text(json.dumps(metrics, ensure_ascii=False, indent=1))

    glog = Path(args.guard_log) if args.guard_log else wd / "guard_log.jsonl"
    with open(glog, "w", encoding="utf-8") as fh:
        for c in sorted(m164):
            s = m164[c]
            fh.write(json.dumps({
                "char": c,
                "src": s,
                "primary_ok": s != "base",
                "hardtail_tried": s != "gen",
                "final_fallback": s == "base",
                "v163_base": c in base163,
            }, ensure_ascii=False) + "\n")

    print(json.dumps({k: metrics[k] for k in ("e39", "e40", "provenance")},
                     ensure_ascii=False, indent=1))
    print(f"-> {out}\n-> {glog}")


if __name__ == "__main__":
    main()

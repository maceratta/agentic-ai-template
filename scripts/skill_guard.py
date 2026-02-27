#!/usr/bin/env python3
import argparse
import json
import re
from pathlib import Path

SEV_ORDER = {"low": 1, "medium": 2, "high": 3}


def load_rules(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def is_text_file(path: Path):
    try:
        with path.open("rb") as f:
            chunk = f.read(2048)
        return b"\x00" not in chunk
    except Exception:
        return False


def scan_file(path: Path, patterns, severity):
    findings = []
    try:
        text = path.read_text(encoding="utf-8", errors="ignore")
    except Exception:
        return findings

    lines = text.splitlines()
    for idx, line in enumerate(lines, start=1):
        for rx in patterns:
            if re.search(rx, line):
                findings.append(
                    {
                        "file": str(path),
                        "line": idx,
                        "severity": severity,
                        "pattern": rx,
                        "snippet": line[:240],
                    }
                )
    return findings


def should_skip(path: Path, cfg):
    if path.suffix.lower() in set(cfg.get("excludeExtensions", [])):
        return True
    parts = set(path.parts)
    return any(d in parts for d in cfg.get("excludeDirs", []))


def main():
    ap = argparse.ArgumentParser(description="Skill security guard scanner")
    ap.add_argument("--workspace", default=".")
    ap.add_argument("--rules", default="config/security/skill-guard-rules.json")
    ap.add_argument("--only", default="", help="Optional subpath under workspace to scan")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()

    ws = Path(args.workspace).resolve()
    rules_path = (ws / args.rules).resolve()
    cfg = load_rules(rules_path)

    roots = [ws / r for r in cfg.get("scanRoots", ["skills"])]
    if args.only:
        roots = [(ws / args.only).resolve()]

    findings = []
    high = cfg.get("highRiskPatterns", [])
    medium = cfg.get("mediumRiskPatterns", [])

    for root in roots:
        if not root.exists():
            continue
        for p in root.rglob("*"):
            if not p.is_file() or should_skip(p, cfg) or not is_text_file(p):
                continue
            findings.extend(scan_file(p, high, "high"))
            findings.extend(scan_file(p, medium, "medium"))

    threshold = cfg.get("severityThreshold", "medium")
    tr = SEV_ORDER.get(threshold, 2)

    blocked = [f for f in findings if SEV_ORDER.get(f["severity"], 0) >= tr]

    if args.json:
        print(json.dumps({"findings": findings, "blocked": blocked}, indent=2))
    else:
        print("SKILL GUARD REPORT")
        print("==================")
        print(f"Workspace: {ws}")
        print(f"Rules: {rules_path}")
        print(f"Findings: {len(findings)} | Blocking: {len(blocked)} (threshold={threshold})")
        for f in blocked[:200]:
            rel = Path(f["file"]).resolve().relative_to(ws)
            print(f"- [{f['severity']}] {rel}:{f['line']}  /{f['pattern']}/")
            print(f"    {f['snippet']}")

    raise SystemExit(1 if blocked else 0)


if __name__ == "__main__":
    main()

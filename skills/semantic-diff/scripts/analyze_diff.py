#!/usr/bin/env python3
"""
analyze_diff.py - Deterministic Git Diff Analyzer for Semantic Diff

Extracts high-signal structural changes from git diff:
- Categorizes touched files (Public Seams, Core Domain, Infra, Tests, Docs, Noise)
- Extracts changed symbols/functions from hunk headers
- Flags deterministic risks (empty catches, removed assertions, TODOs)
- Outputs a compact summary optimized for LLM semantic synthesis
"""

import sys
import os
import subprocess
import re
import argparse
from typing import List, Dict, Any

CATEGORY_RULES = [
    ("test", re.compile(r"(test|spec|mock|fixture|__tests__)", re.I)),
    ("doc", re.compile(r"(\.md|\.txt|docs?/)", re.I)),
    ("seam", re.compile(r"(api/|interface|route|schema|controller|endpoint|types/|\.proto|\.graphql)", re.I)),
    ("core", re.compile(r"(domain|model|service|usecase|rule|workflow)", re.I)),
    ("infra", re.compile(r"(migration|db/|repository|adapter|client|infra|sql)", re.I)),
    ("noise", re.compile(r"(package-lock\.json|yarn\.lock|pnpm-lock\.yaml|Cargo\.lock|\.gitignore|\.eslintrc|dist/|build/)", re.I)),
]

RISK_PATTERNS = [
    ("Swallowed Exception", re.compile(r"^\+\s*(except\s*.*:\s*pass|catch\s*\([^)]*\)\s*\{\s*\})")),
    ("Disabled/Removed Assertion", re.compile(r"^-\s*(assert|expect\b|assertEquals|should\b)")),
    ("Bypassed Check / Marker", re.compile(r"^\+\s*.*(TODO|FIXME|@ts-ignore|noqa|skipTest)", re.I)),
]

def classify_path(path: str) -> str:
    for cat, pattern in CATEGORY_RULES:
        if pattern.search(path):
            return cat
    return "other"

def run_git(args: List[str]) -> str:
    try:
        res = subprocess.run(["git"] + args, capture_output=True, text=True, check=True)
        return res.stdout
    except subprocess.CalledProcessError as e:
        sys.stderr.write(f"Git command failed: {' '.join(args)}\n{e.stderr}\n")
        return ""

def determine_diff_target(user_args: List[str]) -> List[str]:
    if user_args:
        return user_args
    # Check if there are staged changes
    staged = run_git(["diff", "--cached", "--name-only"]).strip()
    if staged:
        return ["--cached"]
    return ["HEAD"] if not run_git(["status", "--porcelain"]).strip() else []

def analyze_diff(diff_args: List[str]):
    # Get numstat for exact file changes
    stat_out = run_git(["diff", "--numstat"] + diff_args)
    if not stat_out.strip():
        print("No changes found in diff target.")
        return

    files_stat = []
    categories = {"seam": [], "core": [], "infra": [], "test": [], "doc": [], "other": [], "noise": []}

    for line in stat_out.strip().split("\n"):
        parts = line.split("\t")
        if len(parts) >= 3:
            add_s, del_s, path = parts[0], parts[1], parts[2]
            adds = int(add_s) if add_s.isdigit() else 0
            dels = int(del_s) if del_s.isdigit() else 0
            cat = classify_path(path)
            entry = {"path": path, "adds": adds, "dels": dels, "cat": cat}
            files_stat.append(entry)
            categories[cat].append(entry)

    # Get raw unified diff with function context
    raw_diff = run_git(["diff", "-U1"] + diff_args)
    
    # Extract hunk headers (modified functions/classes) and risks
    modified_symbols = {}
    detected_risks = []
    current_file = None

    for line in raw_diff.split("\n"):
        if line.startswith("+++ b/"):
            current_file = line[6:]
        elif line.startswith("@@"):
            # e.g., @@ -10,5 +10,6 @@ def my_func(a, b):
            hunk_match = re.search(r"@@\s+[^@]+\s+@@\s*(.*)", line)
            if hunk_match and current_file:
                symbol = hunk_match.group(1).strip()
                if symbol:
                    modified_symbols.setdefault(current_file, []).append(symbol)
        elif line.startswith("+") or line.startswith("-"):
            for risk_title, pattern in RISK_PATTERNS:
                if pattern.search(line):
                    detected_risks.append((current_file or "unknown", risk_title, line.strip()))

    # Output Deterministic Markdown Summary
    print("### Deterministic Diff Inventory\n")
    print(f"**Target:** `git diff {' '.join(diff_args) if diff_args else '(unstaged)'}`")
    
    total_adds = sum(f["adds"] for f in files_stat if f["cat"] != "noise")
    total_dels = sum(f["dels"] for f in files_stat if f["cat"] != "noise")
    print(f"**Volume (excl. noise):** +{total_adds} / -{total_dels} lines across {len(files_stat)} files\n")

    print("| Category | Files | Add/Del | Key Touched Paths |")
    print("|---|---|---|---|")
    for cat in ["seam", "core", "infra", "test", "doc", "other"]:
        flist = categories[cat]
        if flist:
            adds = sum(f["adds"] for f in flist)
            dels = sum(f["dels"] for f in flist)
            samples = ", ".join(f"`{os.path.basename(f['path'])}`" for f in flist[:3])
            if len(flist) > 3:
                samples += f" (+{len(flist)-3} more)"
            print(f"| **{cat.upper()}** | {len(flist)} | +{adds}/-{dels} | {samples} |")

    if modified_symbols:
        print("\n**Key Modified Symbols / Seams:**")
        count = 0
        for f, syms in modified_symbols.items():
            if count >= 8:
                print("- *... (more symbols omitted)*")
                break
            unique_syms = list(dict.fromkeys(syms))[:3]
            print(f"- `{f}`: {', '.join(f'`{s}`' for s in unique_syms)}")
            count += 1

    if detected_risks:
        print("\n**⚠️ Deterministic Risk Heuristics:**")
        for f, risk_name, code in detected_risks[:5]:
            print(f"- **{risk_name}** in `{f}`: `{code[:80]}`")
        if len(detected_risks) > 5:
            print(f"- *... {len(detected_risks) - 5} more risk flags detected*")
    else:
        print("\n**Deterministic Risk Heuristics:** None flagged by rule checks.")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Deterministic Git Diff Analyzer")
    args, unknown = parser.parse_known_args()
    diff_target = determine_diff_target(unknown)
    analyze_diff(diff_target)

#!/usr/bin/env python3
"""Draft the judgment of a post-incident review with Claude; the facts stay with the engines.

Usage:
    python scripts/draft_pir.py --ref INC3100714 --dry-run   # write the prompt to build/pir_drafts/, no API call
    python scripts/draft_pir.py --ref INC3100714             # draft it (needs ANTHROPIC_API_KEY); writes pir/drafts/
    python scripts/draft_pir.py --replay                     # rebuild every pir/drafts/*.yaml from pir/drafts/raw/
    python scripts/draft_pir.py --check                      # fail if a draft is stale or fails a check (CI)

Install the SDK once with: pip install -r requirements-claude.txt
A draft is not a review: open it on the PIR page, start a review from it, edit, sign, and add it to pir/reviews/.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from scorecard import pir_check  # noqa: E402
from scorecard import pir_draft as P  # noqa: E402

BUILD = ROOT / "build" / "pir_drafts"


def _write(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8", newline="\n")
    print(f"Wrote {path.relative_to(ROOT)}")


def replay(check: bool) -> int:
    ctx = pir_check.context()
    cfg = P.config()
    bad = 0
    raws = sorted(P.RAW.glob("*.json"))
    for rp in raws:
        raw = json.loads(rp.read_text(encoding="utf-8"))
        a = P.from_raw(raw, ctx, cfg)
        yp, _ = P.paths(raw["ref"])
        text = P.to_yaml(a)
        problems = pir_check.problems(a, ctx, draft=True)
        if raw["prompt_version"] != cfg["prompt_version"]:
            problems.append(f"written with prompt {raw['prompt_version']}; the prompt is now {cfg['prompt_version']} (draft it again)")
        for p in problems:
            print(f"{yp.relative_to(ROOT)}: {p}")
        bad += bool(problems)
        if check:
            if not yp.exists() or yp.read_text(encoding="utf-8") != text:
                print(f"{yp.relative_to(ROOT)} is out of date. Run: python scripts/draft_pir.py --replay")
                bad += 1
        else:
            _write(yp, text)
    orphans = [p for p in P.DRAFTS.glob("PIR-DRAFT-*.yaml") if not (P.RAW / (p.stem.removeprefix("PIR-DRAFT-") + ".json")).exists()]
    for p in orphans:
        print(f"{p.relative_to(ROOT)} has no saved responses in pir/drafts/raw/")
    print(f"{len(raws)} draft(s); {bad + len(orphans)} problem(s).")
    return 1 if bad or orphans else 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--ref", help="the record to draft, e.g. INC3100714 or WO-41051")
    ap.add_argument("--dry-run", action="store_true", help="write the prompt and its size, with no API call")
    ap.add_argument("--replay", action="store_true", help="rebuild pir/drafts/*.yaml from the saved responses")
    ap.add_argument("--check", action="store_true", help="fail if a committed draft is stale or fails a check")
    args = ap.parse_args()
    if args.replay or args.check:
        return replay(check=args.check)
    if not args.ref:
        ap.error("give --ref, --replay, or --check")
    ref = args.ref.strip().upper()
    ctx = pir_check.context()
    if ref not in ctx.index:
        print(f"{ref} is not a record in the PIR index (try INC3100714, WO-41051, or INC3900001).")
        return 2
    cfg = P.config()
    if args.dry_run:
        inp = P.inputs(ref, ctx, cfg)
        text = P.prompt_text(P.request(inp, cfg))
        _write(BUILD / f"{ref}.prompt.txt", text)
        print(f"Prompt: {len(text):,} characters (about {len(text) // 4:,} tokens). Examples: {', '.join(inp['examples_used'])}"
              + (f"; withheld: {', '.join(inp['examples_withheld'])}" if inp["examples_withheld"] else "") + ".")
        leaked = [p for p in ctx.people | ctx.names if p in text]
        print("People in the prompt: " + (", ".join(sorted(leaked)) if leaked else "none (shown by role)."))
        return 1 if leaked else 0
    try:
        import anthropic
    except ImportError:
        print("The Anthropic SDK is not installed. Run: pip install -r requirements-claude.txt")
        return 2
    try:
        client = anthropic.Anthropic()
        a, raw, problems = P.draft(ref, client, ctx, cfg)
    except anthropic.AuthenticationError:
        print("No valid API key. Set ANTHROPIC_API_KEY (Git Bash: export ANTHROPIC_API_KEY=sk-ant-...) and run again.")
        return 2
    except anthropic.APIStatusError as e:
        print(f"The API returned {e.status_code}: {e.message}")
        return 2
    except anthropic.APIConnectionError:
        print("Could not reach the API. Check the network and run again.")
        return 2
    yp, rp = P.paths(ref)
    if problems:
        _write(BUILD / f"{ref}.failed.json", json.dumps(raw, indent=1, ensure_ascii=False) + "\n")
        print(f"No draft written: it still fails {len(problems)} check(s) after {len(raw['attempts'])} attempt(s):")
        for p in problems:
            print("  " + p)
        return 1
    _write(rp, json.dumps(raw, indent=1, ensure_ascii=False) + "\n")
    _write(yp, P.to_yaml(a))
    u, v = a["draft"]["usage"], a["draft"]["validation"]
    print(f"{a['id']}: {v['passed']} of {v['checks']} checks pass after {v['attempts']} attempt(s). "
          f"Tokens in {u['input_tokens'] + u['cache_creation_input_tokens'] + u['cache_read_input_tokens']:,}, out {u['output_tokens']:,}; "
          f"cost ${u['cost_usd']:.2f}.")
    return 0


if __name__ == "__main__":
    sys.exit(main())

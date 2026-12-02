"""The checks a written post-incident review must pass against the facts, shared by the tests, the draft
script, and the PIR page.

A review's judgment is written by people (pir/reviews/) or drafted by Claude (pir/drafts/). Either way, every
time, duration, GPU-hours figure, finding, record number, device, and code it quotes must be in the data, and
it must name no individual. ``run`` returns one result per check, so the page can show which passed.

These checks prove the review quotes the facts correctly. They cannot prove its reasoning is right: that is
what the review meeting and the sign-off are for.
"""

from __future__ import annotations

import csv
import hashlib
import json
import re
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[2]
SAMPLE = ROOT / "data" / "sample"

TIME = re.compile(r"\b\d{2}:\d{2}:\d{2}Z")
DURATION = re.compile(r"\b\d+ h \d{2} min\b|\b\d+ min\b")
GPU_HOURS = re.compile(r"\b(\d[\d,]*(?:\.\d+)?) GPU-hours\b")
GPUS = re.compile(r"\b(\d[\d,]*) GPUs\b")
# Anything shaped like an identifier: letters and digits joined by hyphens with at least one digit
# (INC3900001, WO-41023, TO-A07-B, a07-ct04, L-004, FA-3, OT-CSL-01), or a ticket number with no hyphen.
IDENT = re.compile(r"(?<![\w-])(?=[A-Za-z0-9-]*\d)[A-Za-z][A-Za-z0-9]*(?:-[A-Za-z0-9]+)+(?![\w-])|\b(?:INC|CHG|SIR|RITM)\d{5,}\b")
PERSON_ID = re.compile(r"\b(?:RSS|CUS|LGP)-\d{3}\b|\bCCF-E\d{2}\b")
# Ids a review defines for itself: its factors (F1), actions (A1), and the drafted review numbers.
LOCAL_ID = re.compile(r"^(?:PIR-\d{4}-\d{3}|PIR-DRAFT-[A-Z0-9-]+)$")

DRAFT_FIELDS = ("model", "prompt_version", "facts_sha256", "generated", "usage", "validation")


@dataclass
class Context:
    """What the checks look things up in: the PIR index, the records, the device directory, the glossary, people."""
    index: dict[str, dict[str, Any]]
    records: set[str]
    findings: set[str]
    people: set[str]
    names: set[str]
    _devices: Any = None
    _glossary: Any = None
    _known: dict[str, bool] = field(default_factory=dict)

    def known(self, token: str) -> bool:
        """True when ``token`` is a record, a finding, a device, or a code the glossary defines by name. Families
        (any INC number, any compute tray) do not count: an invented INC9999999 fits the family but is not a record."""
        if token not in self._known:
            from scorecard import devices as D
            if self._devices is None:
                self._devices = D.load()
            if self._glossary is None:
                from scorecard import glossary as G
                self._glossary = G.load()
            self._known[token] = bool(token in self.records or token in self.findings or LOCAL_ID.match(token)
                                      or D.lookup(self._devices, token) or token in self._glossary.exact)
        return self._known[token]


def _csv(path: Path) -> list[dict[str, str]]:
    return list(csv.DictReader(path.open(encoding="utf-8"))) if path.exists() else []


def people(root: Path = ROOT) -> tuple[set[str], set[str]]:
    """Every person ID and every name in the data, from the vendor, Landlord, security, and certification records."""
    sample = root / "data" / "sample"
    ids: set[str] = set()
    names: set[str] = set()
    for r in _csv(sample / "vendor" / "personnel.csv"):
        ids.add(r["person_id"]); names.add(r["name"])
    for r in _csv(sample / "vendor" / "roster.csv"):
        ids.add(r["person_id"]); names.add(r["name"])
    ids |= {r["engineer"] for r in _csv(sample / "landlord" / "roster.csv")}
    ids |= {r["guard_id"] for r in _csv(root / "data" / "security" / "guards.csv")}
    ids |= {r["person"] for r in _csv(root / "data" / "certs" / "credentials.csv")}
    ids |= {r["person_id"] for r in _csv(root / "data" / "security" / "leavers.csv")}
    return {x for x in ids if x}, {x for x in names if x}


def context(ds=None, root: Path = ROOT) -> Context:
    from scorecard.pir import Dataset, build_index
    from scorecard import tickets as T
    ds = ds or Dataset(root / "data" / "sample")
    index = build_index(ds)
    records = {r["id"] for r in T.build()["records"]} | set(index)
    for f in index.values():
        records |= {x for x in [f.get("ticket"), f.get("work_order"), *f.get("mops", []), *f.get("related", [])] if x}
    findings = {x["id"] for f in index.values() for x in f["findings"]}
    ids, names = people(root)
    return Context(index=index, records=records, findings=findings, people=ids, names=names)


def facts_text(f: dict[str, Any]) -> str:
    """The facts a review may quote numbers from (the same pool tests/test_pir.py has always used, plus impact)."""
    return " ".join([json.dumps(f["metrics"]), json.dumps(f["timeline"]), json.dumps(f["impact"]),
                     f["start"], str(f["end"]), json.dumps(f["mop_overrun"])])


def facts_sha256(f: dict[str, Any]) -> str:
    """A fingerprint of the facts a draft was written from; when the data changes, the draft is stale."""
    keep = {k: v for k, v in f.items() if k != "near"}
    return hashlib.sha256(json.dumps(keep, sort_keys=True, separators=(",", ":")).encode()).hexdigest()


def _text(a: dict[str, Any]) -> str:
    """The review's written text, without the draft's own bookkeeping block."""
    return json.dumps({k: v for k, v in a.items() if k != "draft"}, ensure_ascii=False)


def _num(s: str) -> float:
    return float(s.replace(",", ""))


def run(a: dict[str, Any], ctx: Context, draft: bool = False) -> list[dict[str, Any]]:
    """Every check on review ``a``: [{"check": name, "problems": [...]}]. An empty problems list is a pass."""
    f = ctx.index.get(a.get("ref", ""))
    results: list[dict[str, Any]] = []

    def check(name: str, problems: list[str]) -> None:
        results.append({"check": name, "problems": sorted(set(problems))})

    if f is None:
        check("The review is of a record in the dataset", [f"{a.get('ref')!r} is not a record in the PIR index"])
        return results
    text, pool = _text(a), facts_text(f)
    check("Every clock time is in the facts", [f"quotes {t}, which is not in the facts" for t in TIME.findall(text) if t not in pool])
    check("Every duration is in the facts", [f"quotes {d}, which is not in the facts" for d in DURATION.findall(text) if d not in pool])
    hours = {_num(str(f["impact"][k])) for k in ("gpu_hours_total", "gpu_hours_landlord", "gpu_hours_it") if f["impact"].get(k) is not None}
    check("Every GPU-hours figure equals the facts", [f"quotes {h} GPU-hours; the facts give {sorted(hours)}" for h in GPU_HOURS.findall(text) if _num(h) not in hours])
    gpus = {_num(str(f["impact"]["gpus"]))} if f["impact"].get("gpus") else set()
    gpus |= {72.0} if f.get("rack") else set()      # a rack's size, which a review may state
    check("Every GPU count equals the facts", [f"quotes {g} GPUs; the facts give {sorted(gpus)}" for g in GPUS.findall(text) if _num(g) not in gpus])
    check("Every finding on the record is mentioned", [f"does not mention finding {x['id']}" for x in f["findings"] if x["id"] not in text])
    check("Every record, device, finding, and code it names exists",
          [f"names {t}, which is not a record, device, finding, or code in the data" for t in IDENT.findall(text)
           if not ctx.known(t) and t not in pool and not PERSON_ID.fullmatch(t)])
    check("No individual is named", [f"names {p}" for p in ctx.people | ctx.names if p in text])
    sev = a.get("severity") or {}
    check("The OSR level is the suggested level", [] if sev.get("osr_level") == f["osr_suggested"]["level"]
          else [f"OSR {sev.get('osr_level')} but the facts suggest {f['osr_suggested']['level']}"])
    factors = {x.get("id") for x in a.get("factors") or []}
    check("Every action answers a contributing factor",
          [f"action {x.get('id')} names factor {x.get('factor')!r}, which is not one of {sorted(factors)}" for x in a.get("actions") or [] if x.get("factor") not in factors]
          + ([] if a.get("actions") else ["no actions"]) + ([] if factors else ["no contributing factors"]))
    want = {x["ref"] for x in f["repeats"]}
    got = set(a.get("repeat_rulings") or {})
    check("Every repeat event is ruled", [f"no ruling on {r}" for r in want - got] + [f"rules on {r}, which is not a repeat event" for r in got - want])
    if draft:
        d = a.get("draft") or {}
        problems = [f"the draft block has no {k}" for k in DRAFT_FIELDS if not d.get(k)]
        if a.get("signoff"):
            problems.append("a draft has a sign-off")
        if not str(a.get("status", "")).startswith("Draft"):
            problems.append(f"status {a.get('status')!r} does not start with Draft")
        if not str(a.get("id", "")).startswith("PIR-DRAFT-"):
            problems.append(f"id {a.get('id')!r} is not a draft id")
        problems += [f"action {x.get('id')} has status {x.get('status')!r} or a due date" for x in a.get("actions") or []
                     if x.get("status") != "Proposed" or x.get("due") not in (None, "", "to be set at review")]
        if d.get("facts_sha256") and d["facts_sha256"] != facts_sha256(f):
            problems.append("the facts have changed since the draft was written (run scripts/draft_pir.py again)")
        check("It is marked as a draft, with no sign-off, proposed actions, and current facts", problems)
    return results


def problems(a: dict[str, Any], ctx: Context, draft: bool = False) -> list[str]:
    """Every problem, each prefixed with its check: empty means the review passes."""
    return [f"{r['check']}: {p}" for r in run(a, ctx, draft) for p in r["problems"]]

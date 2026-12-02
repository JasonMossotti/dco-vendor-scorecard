"""Claude-drafted post-incident reviews: the shared checks, the draft pipeline (with a fake client, no key), and
the committed drafts in pir/drafts/, which must rebuild byte for byte from their saved responses."""

import json
import sys
from pathlib import Path
from types import SimpleNamespace

import pytest
import yaml

from scorecard import pir_check as C
from scorecard import pir_draft as P

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))


@pytest.fixture(scope="module")
def ctx():
    return C.context()


@pytest.fixture(scope="module")
def signed():
    return {r["id"]: r for r in (yaml.safe_load(p.read_text(encoding="utf-8")) for p in sorted(P.REVIEWS.glob("*.yaml")))}


def as_drafted(review):
    """A signed review's judgment in the shape Claude returns (the schema): a response the checks must pass."""
    cfg = P.config()
    return {
        "title": review["title"],
        "severity": {k: review["severity"][k] for k in ("osr_rationale", "internal")},
        "plain_language": review["plain_language"],
        **{k: review[k] for k in ("summary_technical", "trigger", "detection", "resolution", "factors", "lessons")},
        "ehs": {"injuries": review["ehs"]["injuries"], "screening": review["ehs"]["screening"], "referral": review["ehs"].get("referral", "")},
        "actions": [{"id": a["id"], "factor": a["factor"], "owner": a["owner"] if a["owner"] in cfg["owners"] else cfg["owners"][0],
                     "priority": a["priority"], "action": a["action"], "success": a["success"]} for a in review["actions"]],
        "repeat_rulings": [{"ref": k, "related": v["related"], "reason": v["reason"]} for k, v in (review.get("repeat_rulings") or {}).items()],
        "open_questions": ["Why did the part fail?"],
    }


class FakeClient:
    """Stands in for anthropic.Anthropic(): each call returns the next scripted response."""

    def __init__(self, responses):
        self.responses, self.requests = list(responses), []
        self.beta = SimpleNamespace(messages=SimpleNamespace(stream=self._stream))

    def _stream(self, **kw):
        self.requests.append(kw)
        text, stop = self.responses.pop(0)
        msg = SimpleNamespace(content=[SimpleNamespace(type="text", text=text)], stop_reason=stop, model=kw["model"],
                              usage={"input_tokens": 9000, "output_tokens": 5000, "cache_creation_input_tokens": 3000, "cache_read_input_tokens": 0})

        class Stream:
            def __enter__(self):
                return SimpleNamespace(get_final_message=lambda: msg)

            def __exit__(self, *a):
                return False
        return Stream()


NOW = lambda: __import__("datetime").datetime(2026, 12, 2, 17, 0, 0)  # noqa: E731


# --------------------------------------------------------------------------- the shared checks
def test_every_signed_review_passes_every_check(ctx, signed):
    for rid, r in signed.items():
        res = C.run(r, ctx)
        assert len(res) == 10 and all(not x["problems"] for x in res), (rid, C.problems(r, ctx))


@pytest.mark.parametrize("plant, check", [
    (lambda a: a.update(trigger=a["trigger"] + " At 12:00:00Z."), "Every clock time is in the facts"),
    (lambda a: a.update(trigger=a["trigger"] + " Out for 7 h 41 min."), "Every duration is in the facts"),
    (lambda a: a.update(trigger=a["trigger"] + " 999.9 GPU-hours lost."), "Every GPU-hours figure equals the facts"),
    (lambda a: a.update(trigger=a["trigger"] + " 144 GPUs stopped."), "Every GPU count equals the facts"),
    (lambda a: a.update(trigger=a["trigger"] + " See INC3999999 and a99-ct99."), "Every record, device, finding, and code it names exists"),
    (lambda a: a.update(trigger=a["trigger"] + " Under FA-99."), "Every record, device, finding, and code it names exists"),
    (lambda a: a.update(trigger=a["trigger"] + " RSS-004 opened it."), "No individual is named"),
    (lambda a: a["severity"].update(osr_level=4), "The OSR level is the suggested level"),
    (lambda a: a["actions"][0].update(factor="F99"), "Every action answers a contributing factor"),
    (lambda a: a.update(repeat_rulings={}), "Every repeat event is ruled"),
], ids=["time", "duration", "gpu-hours", "gpus", "invented record and device", "invented code", "person", "osr", "factor", "repeat"])
def test_a_planted_error_fails_its_check_and_only_its_check(ctx, signed, plant, check):
    a = json.loads(json.dumps(signed["PIR-2026-001"]))
    plant(a)
    failed = {r["check"] for r in C.run(a, ctx) if r["problems"]}
    assert failed == {check}


def test_a_signed_review_that_omits_a_finding_fails(ctx, signed):
    a = json.loads(json.dumps(signed["PIR-2026-001"]).replace("L-004", "the finding"))
    assert [r["check"] for r in C.run(a, ctx) if r["problems"]] == ["Every finding on the record is mentioned"]


# --------------------------------------------------------------------------- the inputs and the request
def test_the_prompt_names_nobody_and_withholds_the_records_own_review(ctx):
    for ref in ("INC3900001", "INC3100714", "WO-41023"):
        inp = P.inputs(ref, ctx)
        text = P.prompt_text(P.request(inp))
        assert not [p for p in ctx.people | ctx.names if p in text], ref
        assert "IT Partner technician" in text or "Landlord engineer" in text, ref
    a07 = P.inputs("INC3900001", ctx)
    assert a07["examples_withheld"] == ["PIR-2026-001"] and "PIR-2026-001" not in P.prompt_text(P.request(a07))
    assert P.inputs("WO-41023", ctx)["examples_withheld"] == ["PIR-2026-001"]      # the work order of the same incident
    assert len(P.inputs("INC3100714", ctx)["examples_used"]) == 2


def test_the_request_asks_for_judgment_only(ctx):
    req = P.request(P.inputs("INC3100714", ctx))
    cfg = P.config()
    assert req["model"] == cfg["model"] == "claude-opus-5-5"
    assert req["thinking"] == {"type": "adaptive"} and req["output_config"]["effort"] == "high"
    assert req["fallbacks"] == "default" and req["betas"] == [P.FALLBACK_BETA]
    assert req["system"][-1]["cache_control"] == {"type": "ephemeral"}      # the style guide and examples are cached
    props = req["output_config"]["format"]["schema"]["properties"]
    for never in ("timeline", "metrics", "impact", "findings", "signoff", "communications", "status", "id", "ref"):
        assert never not in props
    assert "due" not in props["actions"]["items"]["properties"] and "status" not in props["actions"]["items"]["properties"]
    review_keys = set(yaml.safe_load((P.REVIEWS / "PIR-2026-001.yaml").read_text(encoding="utf-8")))
    assert set(props) - {"open_questions"} <= review_keys


# --------------------------------------------------------------------------- the pipeline, with a fake client
def test_a_good_draft_is_written_on_the_first_attempt(ctx, signed):
    good = json.dumps(as_drafted(signed["PIR-2026-003"]))
    client = FakeClient([(good, "end_turn")])
    a, raw, problems = P.draft("INC3101173", client, ctx, now=NOW, log=lambda s: None)
    assert problems == [] and len(client.requests) == 1
    assert a["id"] == "PIR-DRAFT-INC3101173" and a["status"].startswith("Draft") and a["signoff"] == []
    assert all(x["status"] == "Proposed" and x["due"] == P.DUE for x in a["actions"])
    assert a["severity"]["osr_level"] == ctx.index["INC3101173"]["osr_suggested"]["level"]
    d = a["draft"]
    assert d["validation"] == {"attempts": 1, "checks": 11, "passed": 11}
    assert d["examples_withheld"] == ["PIR-2026-003"] and d["generated"] == "2026-12-02T17:00:00Z"
    # 9,000 in at $4, 5,000 out at $20, 3,000 cache writes at $5 per million
    assert d["usage"]["cost_usd"] == pytest.approx(0.036 + 0.1 + 0.015)
    assert P.from_raw(raw, ctx) == a and P.to_yaml(a).startswith("# Post-incident review DRAFT")


def test_a_failed_check_is_sent_back_once(ctx, signed):
    d = as_drafted(signed["PIR-2026-003"])
    bad = json.loads(json.dumps(d))
    bad["trigger"] += " It began at 12:00:00Z."
    client = FakeClient([(json.dumps(bad), "end_turn"), (json.dumps(d), "end_turn")])
    a, raw, problems = P.draft("INC3101173", client, ctx, now=NOW, log=lambda s: None)
    assert problems == [] and len(raw["attempts"]) == 2 and a["draft"]["validation"]["attempts"] == 2
    retry = client.requests[1]["messages"]
    assert [m["role"] for m in retry] == ["user", "assistant", "user"] and "12:00:00Z" in retry[-1]["content"]


def test_a_draft_that_fails_twice_is_not_written(ctx, signed):
    bad = as_drafted(signed["PIR-2026-003"])
    bad["trigger"] += " RSS-004 replaced it."
    client = FakeClient([(json.dumps(bad), "end_turn")] * 2)
    a, raw, problems = P.draft("INC3101173", client, ctx, now=NOW, log=lambda s: None)
    assert a == {} and problems == ["No individual is named: names RSS-004"]


@pytest.mark.parametrize("stop", ["refusal", "max_tokens"])
def test_a_refusal_or_a_cut_off_stops_without_a_retry(ctx, stop):
    client = FakeClient([("", stop)])
    a, raw, problems = P.draft("INC3101173", client, ctx, now=NOW, log=lambda s: None)
    assert a == {} and len(client.requests) == 1 and problems


def test_draft_only_rules(ctx, signed):
    a = P.assemble("INC3101173", as_drafted(signed["PIR-2026-003"]), ctx,
                   {"model": "m", "prompt_version": "v", "facts_sha256": C.facts_sha256(ctx.index["INC3101173"]), "generated": "g",
                    "usage": {"cost_usd": 0.1}, "validation": {"attempts": 1}})
    assert not C.problems(a, ctx, draft=True)
    for plant in (lambda x: x.update(signoff=[{"role": "Customer Site Lead", "date": "2026-12-02"}]),
                  lambda x: x.update(status="Approved"),
                  lambda x: x["actions"][0].update(due="2026-12-15"),
                  lambda x: x["draft"].update(facts_sha256="0" * 64)):
        b = json.loads(json.dumps(a))
        plant(b)
        assert [r["check"] for r in C.run(b, ctx, draft=True) if r["problems"]] == [
            "It is marked as a draft, with no sign-off, proposed actions, and current facts"]


# --------------------------------------------------------------------------- the committed drafts
def committed():
    return sorted(P.RAW.glob("*.json"))


def test_every_committed_draft_rebuilds_from_its_responses_and_passes(ctx):
    import draft_pir
    assert draft_pir.replay(check=True) == 0
    cfg = P.config()
    for rp in committed():
        raw = json.loads(rp.read_text(encoding="utf-8"))
        assert raw["prompt_version"] == cfg["prompt_version"], rp.name
        a = yaml.safe_load(P.paths(raw["ref"])[0].read_text(encoding="utf-8"))
        assert not C.problems(a, ctx, draft=True), rp.name
        assert not [p for p in ctx.people | ctx.names if p in rp.read_text(encoding="utf-8")], rp.name


def test_a_draft_never_marks_a_record_reviewed():
    import render_tickets
    from scorecard import tickets as T
    reviewed = render_tickets.reviewed(T.build()["records"])
    for rp in committed():
        assert not str(reviewed.get(rp.stem, "")).startswith("PIR-DRAFT"), rp.stem


# --------------------------------------------------------------------------- the page
def test_the_page_shows_a_draft_compares_it_and_starts_a_review_from_it(ctx, signed, tmp_path, monkeypatch):
    """A draft built from a fake response (no key needed), placed in a temporary pir/drafts/, rendered, and driven in jsdom."""
    import shutil
    import subprocess
    import render_pir
    client = FakeClient([(json.dumps(as_drafted(signed["PIR-2026-003"])), "end_turn")])
    a, raw, problems = P.draft("INC3101173", client, ctx, now=NOW, log=lambda s: None)
    assert not problems
    (tmp_path / "PIR-DRAFT-INC3101173.yaml").write_text(P.to_yaml(a), encoding="utf-8")
    monkeypatch.setattr(render_pir, "DRAFTS", tmp_path)
    page = tmp_path / "pir.html"
    page.write_text(render_pir.html_page(), encoding="utf-8")
    node = shutil.which("node")
    if not node or subprocess.run([node, "-e", "require('jsdom')"], capture_output=True, cwd=ROOT / "tests" / "js").returncode:
        pytest.skip("node and jsdom not installed (CI runs this check)")
    proc = subprocess.run([node, "pir_drafts_page.cjs", str(page), "INC3101173"], capture_output=True, text=True, cwd=ROOT / "tests" / "js")
    assert proc.returncode == 0 and "FAIL" not in proc.stdout, proc.stdout + proc.stderr

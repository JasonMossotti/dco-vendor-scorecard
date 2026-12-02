#!/usr/bin/env python3
"""Render the Unified Site Management overview: the landing page at the site root.

Every number on it is computed from the same data and code as the page it links to,
and tests/test_hub.py checks they agree, so the overview can never disagree with a report.

Usage:
    python scripts/render_hub.py --html OUT.html    # scripts/build_site.py does this
"""

from __future__ import annotations

import argparse
import json
import sys
from collections import Counter
from datetime import timedelta
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "scripts"))

from scorecard import app_support as A  # noqa: E402
from scorecard import sitenav  # noqa: E402
from scorecard.sla_model import load_sla  # noqa: E402

SAMPLE = ROOT / "data" / "sample"
BLOB = f"{sitenav.REPO}/blob/main/"
# Ticket links open the Incident Portal in a new tab.
NEW_TAB = ' target="_blank" rel="noopener"'
# The contracts open on the Agreements tab; the rest are files in the repository.
DOCS = [
    ("IT Partner SLA", "agreements/it-partner-sla/"),
    ("Landlord SLA", "agreements/landlord-sla/"),
    ("Security SLA", "agreements/security-sla/"),
    ("Interface Agreement", "agreements/interface-agreement/"),
    ("Glossary of codes and acronyms", "glossary/"),
    ("Site model and drawings", "docs/site/SITE.md"),
    ("IT Partner scorecard", "reports/scorecard.md"),
    ("Landlord scorecard", "reports/landlord_scorecard.md"),
    ("Security Partner scorecard", "reports/security_scorecard.md"),
    ("Fault attribution report", "reports/attribution_report.md"),
    ("Availability and repair turnaround", "reports/availability.md"),
    ("Change-aware alarm review", "reports/change_alarms.md"),
    ("Failure pattern review", "reports/failure_patterns.md"),
    ("PUE report", "reports/pue_report.md"),
    ("GPU health review", "reports/gpu_health.md"),
    ("GPU telemetry report", "reports/gpu_telemetry.md"),
    ("CDU telemetry report", "reports/cdu_telemetry.md"),
    ("Power telemetry report", "reports/power_telemetry.md"),
    ("Utility mains and UPS ride-through", "reports/utility_telemetry.md"),
    ("Network telemetry report", "reports/network_telemetry.md"),
    ("Mechanical telemetry report", "reports/mechanical_telemetry.md"),
    ("Management network report", "reports/management_telemetry.md"),
    ("Storage telemetry report", "reports/storage_telemetry.md"),
    ("Site health report", "reports/site_health.md"),
    ("Fire protection impairments", "reports/fire_protection.md"),
    ("Asset register", "reports/asset_register.md"),
    ("Security Partner discrepancy report", "reports/security_discrepancy_report.md"),
    ("Incident Commander runbook and A07 replay", "docs/emergency/incident-command.md"),
    ("Emergency procedures and call lists", "docs/emergency/EMERGENCY_PROCEDURES.md"),
    ("Certification register and work gate", "reports/certifications.md"),
    ("Hall B deployment plan", "docs/deployments/DEPLOYMENT_PLAN.md"),
    ("Hall C readiness", "docs/deployments/HALL_C_READINESS.md"),
    ("Live collector readiness", "docs/LIVE_READINESS.md"),
]


# The Telemetry tab's sections ("" is the GPU section, which sits at the top level of render_telemetry.prepare()).
TELEMETRY_SECTIONS = ("", "cdu", "power", "network", "mechanical", "mgmt", "storage", "site", "fire")


def facts() -> dict:
    """The overview's numbers, each from the module that renders the page it summarizes."""
    import render_alarms
    import render_availability
    import render_deployments
    import render_energy
    import render_gpu_health
    import render_patterns
    import render_pir
    import render_telemetry
    import render_weekly

    contract = load_sla(ROOT / "sla" / "it_partner.yaml")
    result, sc, ev = A.run_pipeline(contract, SAMPLE)
    ll_result, ll_sc, ll_ev, it_plain = A.run_landlord_pipeline(SAMPLE)
    sec_result, sec_sc, sec_ev = A.run_security_pipeline(SAMPLE)
    sec_csl = {c["id"]: c for c in sec_sc["csl"]}
    al = render_alarms.prepare()
    cls = Counter(a["cls"] for a in al["alarms"])
    flagged = [a for a in al["alarms"] if a["cls"] in ("out_of_scope", "out_of_window")]
    pirs = render_pir.reviews()
    pir = pirs[0]
    weeks = render_weekly.packs()
    pat = render_patterns.prepare()
    en = render_energy.prepare()
    gh = render_gpu_health.prepare()
    tm = render_telemetry.prepare()
    dp = render_deployments.prepare()
    av = render_availability.prepare()
    from scorecard import tickets as T
    tk = T.build()
    from scorecard import emergency as EM
    em = EM.build()
    from scorecard import certifications as CERT
    ce = CERT.page_data()
    start, end = sc["window"]["start"], sc["window"]["end"]
    # The window's end is exclusive (midnight after the last day); show the last day, as every other page does.
    end = end - timedelta(seconds=1)
    return {
        "window": f"{start:%b} {start.day} to {end:%b} {end.day}, {end:%Y}",
        "it": {"name": sc["supplier"], "defaults": sc["totals"]["defaults"], "credits": sc["credits"]["payable"],
               "findings": sc["totals"]["findings"], "planted": ev.planted if ev else None, "detected": ev.detected if ev else None},
        "ll": {"name": ll_sc["supplier"], "defaults": len(ll_sc["defaults"]), "credits": ll_sc["credits"]["payable"],
               "findings": ll_sc["findings"], "planted": ll_ev.planted if ll_ev else None,
               "detected": ll_ev.detected if ll_ev else None},
        "sec": {"name": sec_sc["supplier"], "defaults": len(sec_sc["defaults"]), "credits": sec_sc["credits"]["payable"],
                "findings": sec_sc["findings"], "planted": sec_ev.planted if sec_ev else None, "detected": sec_ev.detected if sec_ev else None,
                "default_ids": sec_sc["defaults"], "titles": [f.title for f in sec_result.findings],
                "posts": sec_csl["SEC-CSL-01"]["actual"], "doors": sec_csl["SEC-CSL-02"]["actual"]},
        "crossing": A.crossing_outages(ll_sc, result),
        "alarms": {"total": len(al["alarms"]), "expected": cls["expected"], "flagged": len(flagged),
                   "flag_changes": sorted({a["change"] or "" for a in flagged} - {""}),
                   "changes": len(al["declarations"]), "tickets": len(al["tickets"]),
                   "notify": [(k["id"], k["party"], k["actual"], k["target"]) for k in al["key_measures"]]},
        "pir": {"id": pir["id"], "title": pir["title"], "status": pir["status"], "ref": pir["ref"],
                "reviews": len(pirs), "latest": {"id": pirs[-1]["id"], "title": pirs[-1]["title"], "status": pirs[-1]["status"]},
                "actions": sum(len(r["actions"]) for r in pirs),
                "open": sum(a["status"] != "Complete" for r in pirs for a in r["actions"])},
        "emergency": {"types": len(em["types"]), "events": len(em["events"]), "contacts": len(em["contacts"]),
                      "stale": sum(c["stale"] for c in em["contacts"]), "replay": em["command"]["replays"][0]["summary"]},
        "training": {"people": ce["summary"]["people"], "findings": ce["summary"]["findings"], "notices": ce["summary"]["notices"],
                     "km15": ce["km15"]["actual"] if ce["km15"] else None,
                     "soon": sum(1 for n in ce["notices"] if n["days"] <= 30)},
        "weeks": [(w["id"], w["title"]) for w in weeks],
        "week_status": [(p["role"], p["status"]) for p in weeks[-1]["partners"]],
        "tickets": {"records": len(tk["records"]), "incidents": tk["counts"]["inc"] + tk["counts"]["wo"],
                    "changes": tk["counts"]["chg"] + tk["counts"]["mop"], "pm": tk["counts"]["pm"],
                    "findings": sum(1 for r in tk["records"] if r["findings"])},
        "patterns": {"id": pat["id"], "window": pat["window_txt"], "failures": pat["totals"]["failures"],
                     "found": len(pat["patterns"]), "watch": len(pat["watch"]),
                     "titles": [p["title"] for p in pat["patterns"]]},
        "energy": {"pue": en["month"]["pue"], "reported": en["report"]["pue"], "year": en["kpi"]["actual"],
                   "target": en["kpi"]["target"], "met": en["kpi"]["met"], "cooling": en["month"]["ppue_cooling"],
                   "findings": [x["title"] for x in en["findings"]]},
        "gpu": {"gpus": gh["gpus"], "fail": gh["watches"]["fail"], "warned": gh["warned"], "memory": len(gh["memory"]),
                "findings": [x["title"] for x in gh["findings"]]},
        "live": _live(tm),
        "calendar": _calendar(),
        "ehs": _ehs(),
        "telemetry": {"gpus": tm["gpus"], "racks": len(tm["racks"]),
                      "agree": sum(a["checked"] - a["misses"] for a in tm["agreements"]), "cases": sum(a["checked"] for a in tm["agreements"]),
                      "halls": [(h["name"], h["util_avg"], h["at_cap_pct"]) for h in tm["halls"].values()],
                      "cdus": len(tm["cdu"]["cdus"]),
                      "cdu_agree": sum(a["checked"] - a["misses"] for a in tm["cdu"]["agreements"]),
                      "cdu_cases": sum(a["checked"] for a in tm["cdu"]["agreements"]),
                      # every section that checks itself against the records, site health and fire protection included
                      "all_agree": sum(a["checked"] - a["misses"] for sec in TELEMETRY_SECTIONS
                                       for a in (tm[sec] if sec else tm)["agreements"]),
                      "all_cases": sum(a["checked"] for sec in TELEMETRY_SECTIONS for a in (tm[sec] if sec else tm)["agreements"])},
        "availability": {"sched": av["sched"]["pct"], "csl01": av["csl01"]["actual"],
                         "owners": [(o["owner"], o["hours"]) for o in av["owners"] if o["hours"] > 0],
                         "below": [(r["fru"], r["days_below"]) for r in av["spares"]["rows"] if r["days_below"]], "days": av["spares"]["days"],
                         "common": max(av["stage_summary"], key=lambda r: r["tickets"])},
        "deploy": {"hall": dp["program"]["hall_name"], "racks": len(dp["racks"]["racks"]),
                   "handed": dp["racks"]["counts"].get("handed off", 0) + dp["racks"]["counts"].get("handed off late", 0),
                   "complete": sum(w["complete"] for w in dp["record"]["work_orders"]), "wos": len(dp["record"]["work_orders"]),
                   "gates": [(g["gate"], g["closed"]) for g in dp["gate_status"]], "findings": len(dp["findings"]),
                   "checks": sorted({x["check"] for x in dp["findings"]}),
                   "hallc": {"forecast": dp["readiness"]["forecast"]["first_compute"], "committed": dp["readiness"]["forecast"]["committed"],
                             "slip": dp["readiness"]["forecast"]["slip_days"], "findings": len(dp["readiness"]["findings"])}},
    }


def money(v: float) -> str:
    return f"${v:,.0f}"


def md_inline(s: str) -> str:
    """The app's **bold** markdown, as HTML."""
    parts = escape(s).split("**")
    return "".join(f"<b>{p}</b>" if i % 2 else p for i, p in enumerate(parts))


def _live(tm: dict) -> dict:
    """The Live tab's reconciliation (data/live/manifest.json, scripts/render_live.py) and the month's ride-through."""
    man = json.loads((ROOT / "data" / "live" / "manifest.json").read_text(encoding="utf-8"))
    ride = tm["power"]["utility"]["ride"]
    o = tm["power"]["utility"]["outages"][0]
    return {"agree": sum(a["checked"] - a["misses"] for a in man["agreements"] if a["name"] in ("families", "groups")),
            "cases": sum(a["checked"] for a in man["agreements"] if a["name"] in ("families", "groups")),
            "it_min": ride["SITE-IT"]["min_s"], "cool_min": ride["SITE-COOLING"]["min_s"], "bridge": o["bridge_s"]}


def _calendar() -> dict:
    from scorecard import change_calendar as CC
    d = CC.page_data()
    s = d["summary"]
    return {"overrun_jobs": [j for f in d["findings"] if f["kind"] == "overrun" for j in f["jobs"]],"past": s["past"]["jobs"], "fwd": s["forward"]["jobs"], "past_found": s["past"]["findings"],
            "fwd_found": s["forward"]["findings"], "overrun": s["past"]["by_kind"]["overrun"], "surge": s["past"]["by_kind"]["surge"]}


def _ehs() -> dict:
    from scorecard import ehs as E
    d = E.page_data()
    r = d["report"]
    return {"permits": d["summary"]["permits"], "findings": d["summary"]["findings"], "hours": sum(x["hours"] for x in r.values()),
            "recordables": sum(x["recordables"] for x in r.values()), "near_miss": sum(x["near_miss"] for x in r.values()),
            "stop_work": sum(x["stop_work"] for x in r.values())}


def tile(key: str, title: str, lead: str, stats: list[tuple[str, str]], links: list[tuple[str, str]], note: str = "") -> str:
    st = "".join(f'<div class="stat"><b>{escape(v)}</b><span>{escape(k)}</span></div>' for v, k in stats)
    # A link to one record opens the Incident Portal in its own tab, as ticket numbers do on every page.
    ln = "".join(f'<a href="{escape(h)}"{NEW_TAB if h.startswith("tickets/#") else ""}>{escape(t)}</a>' for t, h in links)
    nt = f'<p class="note">{escape(note)}</p>' if note else ""
    return (f'<section class="tile" data-tile="{key}"><h2><a href="{escape(links[0][1])}">{escape(title)}</a></h2>'
            f'<p class="lead">{escape(lead)}</p><div class="stats">{st}</div>{nt}<div class="links">{ln}</div></section>')


def body(f: dict) -> str:
    it, ll, al, pir, pat, tk, en, gh = f["it"], f["ll"], f["alarms"], f["pir"], f["patterns"], f["tickets"], f["energy"], f["gpu"]
    sec = f["sec"]
    tm = f["telemetry"]
    av = f["availability"]
    dp = f["deploy"]
    lv = f["live"]
    cal = f["calendar"]
    check = lambda p: f"{p['detected']} of {p['planted']}" if p["planted"] is not None else "n/a"
    partners = (
        '<div class="partners">'
        f'<div class="partner ll"><div class="role">Landlord · building, power, cooling, CDUs</div><h3>{escape(ll["name"])}</h3>'
        f'<p>Reported: <b>every SLA met</b>. Measured: <b>{ll["defaults"]} Minimum defaults</b>, '
        f'<b>{money(ll["credits"])}</b> credits against rent, {ll["findings"]} findings.</p></div>'
        f'<div class="partner it"><div class="role">IT Partner · data hall work</div><h3>{escape(it["name"])}</h3>'
        f'<p>Reported: <b>every SLA met or minor exceptions</b>. Measured: <b>{it["defaults"]} Minimum defaults</b>, '
        f'<b>{money(it["credits"])}</b> credits payable, {it["findings"]} findings.</p></div>'
        f'<div class="partner sec"><div class="role">Security Partner · guards, doors, visitors, media</div><h3>{escape(sec["name"])}</h3>'
        f'<p>Reported: <b>every SLA met, every post staffed</b>. Measured: <b>{sec["defaults"]} Minimum defaults</b>, '
        f'<b>{money(sec["credits"])}</b> credits payable, {sec["findings"]} findings.</p></div></div>')
    crossing = "".join(f"<p>{md_inline(c)}</p>" for c in f["crossing"])
    follow = (
        '<section class="follow"><h2>Follow one incident through every tool</h2>'
        f'{crossing}<ol>'
        '<li><a href="alarms/#changes">Alarm Board, Change work</a>: the alarms MOP-310 raised outside its declared scope and window.</li>'
        f'<li><a href="tickets/#{pir["ref"]}"{NEW_TAB}>Incident Portal</a>: the IT Partner\'s ticket and the Landlord\'s work order as each partner recorded them, '
        'beside the Customer\'s measurement.</li>'
        '<li><a href="pir/">Post-Incident Review</a>: the completed review, its causes and owned actions.</li>'
        '<li><a href="weekly/#2026-W38">Weekly Review, week 3</a>: the outage and its actions in the weekly pack.</li>'
        '<li><a href="app/">Scorecards</a>: how attribution keeps the Landlord\'s outage off the IT Partner\'s scorecard.</li>'
        '</ol></section>')
    flag_note = f"Flagged change work: {', '.join(al['flag_changes'])}" if al["flag_changes"] else ""
    notify = ", ".join(f"{party} {actual:.1f}% (target {target:.0f}%)" for _, party, actual, target in al["notify"])
    tiles = [
        tile("scorecards", "Scorecards",
             "Each partner measured against its own SLA from the Customer's telemetry, beside what the partner reported.",
             [(str(it["defaults"]), "IT Partner Minimum defaults"), (money(it["credits"]), "IT Partner credits"),
              (str(ll["defaults"]), "Landlord Minimum defaults"), (money(ll["credits"]), "Landlord credits")],
             [("Open the scorecards", "app/"), ("Quarterly review", "app/#qbr")],
             f"Engine self-check: IT Partner {check(it)}, Landlord {check(ll)}, Security Partner {check(sec)} planted discrepancies found. "
             "Service credits explained in plain words, with a calculator."),
        tile("security", "Security",
             "The Security Partner's post log, dispatch log, visitor log, and destruction certificates, checked against the "
             "Customer's access control system, the drive inventory, and the RMA shipments.",
             [(str(sec["defaults"]), "Minimum defaults (" + ", ".join(sec["default_ids"]) + ")" if sec["default_ids"] else "Minimum defaults"),
              (money(sec["credits"]), "service credits"), (f"{sec['posts']:.2f}%", "post-minutes badge-verified"),
              (f"{sec['doors']:.1f}%", "door alarms answered in time")],
             [("Security scorecard", "app/"), ("Security SLA", "agreements/security-sla/"), ("Door alarms", "tickets/")],
             "Records that do not reconcile: " + "; ".join(t.lower() for t in sec["titles"]) + "."),
        tile("availability", "Availability",
             "Where the GPU-hours went: what the scheduler could not use, who owns each lost hour under the contracts, "
             "repair turnaround stage by stage, and the spares and RMA pipeline.",
             [(f"{av['sched']:.3f}%", "fleet availability (scheduler)"), (f"{av['csl01']:.3f}%", "CSL-01 measured"),
              (" / ".join(f"{h:,.0f}" for _, h in av["owners"]), "GPU-hours lost: " + " / ".join(o for o, _ in av["owners"]))],
             [("Open availability", "availability/")],
             (f"{av['common']['cause']} repairs, the most common: median {av['common']['measured']['median']:.0f} minutes "
              "from the fault signal to the validated return to service. ")
             + ("; ".join(f"{fru} below its minimum on {n} of {av['days']} days" for fru, n in av["below"]) + "." if av["below"]
                else "Every spares class stayed at or above its minimum.")),
        tile("alarms", "Alarm Board",
             "Every alarm checked against the change work that declared it; anything outside the declared impact is flagged.",
             [(str(al["total"]), "alarms this month"), (str(al["expected"]), "expected from change work"),
              (str(al["flagged"]), "outside declared impact"), (str(al["changes"]), "changes declared")],
             [("Board", "alarms/"), ("Live events", "alarms/#live"), ("Change work", "alarms/#changes"),
              ("Notifications", "alarms/#notify")],
             f"{flag_note}. Notifications on time under Interface Agreement section 10: {notify}." if flag_note else notify),
        tile("tickets", "Incident Portal",
             "Every partner's tickets, changes, work orders, and dispatch records as their own systems record them, each with a timeline and "
             "what the Customer's data says.",
             [(str(tk["records"]), "records"), (str(tk["incidents"]), "incidents and work orders"),
              (str(tk["changes"]), "changes and MOPs"), (str(tk["findings"]), "do not reconcile")],
             [("Open the portal", "tickets/"), ("The outage's ticket", f"tickets/#{pir['ref']}")],
             "Read only, under the Records access term of each SLA (RA-1 to RA-6)."),
        tile("emergency", "Emergency",
             "What to do in the first minutes of an emergency, by type of event: a decision tree that starts with life safety, "
             "who acts under the RACI, what to ask on the bridge, who is told and by when, and a one-page card to print.",
             [(str(f["emergency"]["types"]), "procedures"), (str(f["emergency"]["events"]), "P1 events this month"),
              (str(f["emergency"]["contacts"]), "contacts"), (f"{f['emergency']['replay']['met']} of {f['emergency']['replay']['steps']}", "runbook steps met in the A07 replay")],
             [("Procedures", "emergency/"), ("Call lists", "emergency/#contacts"), ("Incident Commander runbook", "emergency/#command")],
             f"Contacts are fictional and checked by a test call; {f['emergency']['stale']} past its check date."),
        tile("training", "Training",
             "Every credential each partner's people must hold, from NFPA 70E to the guards' Level III commissions, checked against "
             "every badge-verified shift and every record that names who did the work, with renewal notices drafted ahead of expiry.",
             [(str(f["training"]["people"]), "people in the register"), (str(f["training"]["findings"]), "findings"),
              (f"{f['training']['km15']:.1f}%" if f["training"]["km15"] is not None else "n/a", "KM-15 currency"),
              (str(f["training"]["notices"]), "renewals in 120 days")],
             [("Certifications", "training/"), ("Register", "training/#register"), ("Renewals", "training/#renewals")],
             f"{f['training']['soon']} credentials lapse within 30 days. People are IDs only."),
        tile("pir", "Post-Incident Review",
             f"Completed reviews with their causes and owned actions, and a review that can be started from any record. "
             f"Latest: {pir['latest']['id']}, \u201c{pir['latest']['title']}\u201d.",
             [(str(pir["reviews"]), "completed reviews"), (str(pir["actions"]), "owned actions"), (str(pir["open"]), "still open")],
             [("Reviews", "pir/#reviews"), ("The rack A07 outage", "pir/"), ("Blank form", "pir/#blank")],
             f"Search by date, record number, or device name. Every review's facts come from the data; its judgment is written by people."),
        tile("weekly", "Weekly Review",
             "One pack per week for all three partners: month-to-date service levels, incidents, actions, next week's priorities.",
             [(str(len(f["weeks"])), "weekly packs"), (f["weeks"][-1][0], "latest")],
             [(wid.split("-")[1], f"weekly/#{wid}") for wid, _ in f["weeks"]],
             f"{f['weeks'][-1][1]}: " + "; ".join(f"{role} {status.lower()}" for role, status in f["week_status"]) + "."),
        tile("patterns", "Failure Patterns",
             f"{pat['id']}: patterns found by statistics on {pat['window']}, with owners and fixes.",
             [(f"{pat['failures']:,}", "failures reviewed"), (str(pat["found"]), "patterns found"), (str(pat["watch"]), "watch items")],
             [("Open the review", "patterns/")],
             "; ".join(pat["titles"]) + "."),
        tile("energy", "Energy",
             "PUE from the meters (ISO/IEC 30134-2:2026), checked against the Landlord's monthly report.",
             [(f"{en['pue']:.3f}", "PUE this month"), (f"{en['reported']:.3f}", "Landlord reported"),
              (f"{en['year']:.3f}", f"52 weeks (target {en['target']:.2f})")],
             [("Open the energy report", "energy/")],
             ("; ".join(en["findings"]) + ".") if en["findings"] else "The Landlord's report reconciles with the meters."),
        tile("gpu", "GPU Health",
             "Health watches, memory counters, and thermals for every GPU, modeled on public DCGM-style checks.",
             [(f"{gh['gpus']:,}", "GPUs reporting"), (str(gh["fail"]), "Fail watches"), (f"{gh['warned']} of {gh['memory']}", "memory errors warned ahead")],
             [("Open GPU health", "gpu/")],
             ("; ".join(gh["findings"]) + ".") if gh["findings"] else "Every GPU passed every check."),
        tile("telemetry", "Telemetry",
             "The whole site at any hour (redundancy against the design), then every GPU, CDU, UPS, busway, generator, "
             "chiller, network link, management port, and storage drive read once a minute in its maker's published format, "
             "and fire protection impairments, all shaped never to contradict the records the other pages show.",
             [(f"{tm['gpus']:,}", f"GPUs in {tm['racks']} racks"), (str(tm["cdus"]), "CDUs over Redfish"),
              (f"{tm['all_agree']:,} of {tm['all_cases']:,}", "cases agree with the records")],
             [("Site health", "telemetry/"), ("Power", "telemetry/#power"), ("Network", "telemetry/#network"),
              ("Fire protection", "telemetry/#fire")],
             "Mean GPU utilization: " + ", ".join(f"{n} {u}%" for n, u, _c in tm["halls"])
             + f"; {tm['halls'][-1][0]} at the power limit {tm['halls'][-1][2]}% of samples."),
        tile("live", "Live",
             "The whole site now, minute by minute on the simulated live feed: where the power comes from, the utility mains' "
             "voltage and current, how long the UPS batteries would carry the site if the utility failed now, and every device "
             "family's state, with a live strip on each Telemetry page.",
             [(f"{lv['it_min'] // 60}:{lv['it_min'] % 60:02d}", "lowest IT ride-through (min:sec)"), (f"{lv['bridge']} s", "generators took the load (09-24)"),
              (f"{lv['agree']:,} of {lv['cases']:,}", "hours equal Site health")],
             [("Open Live", "live/"), ("The 09-24 utility trip", "telemetry/#utility")],
             f"Cooling (mechanical UPSs) lowest {lv['cool_min'] // 60}:{lv['cool_min'] % 60:02d}. The same feed as the Alarm Board's Live Events; nothing here comes from a real system."),
        tile("ops", "Operations",
             "A daily standup page for every day of the month: top three by a stated rule, open incidents with their clocks, "
             "overnight, today's work, permits, spares, staffing, and who is on call, adding up to the weekly pack. "
             "Every booked job on one calendar to Hall C first compute: CAB changes, MOPs, maintenance, Hall B deployment "
             "milestones, and Hall C commissioning, checked for two jobs in one redundancy group, both feeds of a rack, "
             "work on a surge day, and work in the first-compute freeze. Safety: the monthly EHS report by partner and "
             "checks of the work permits, lockouts, and training against the job, badge, and device records.",
             [(str(cal["past"] + cal["fwd"]), "jobs on the calendar"), (str(cal["fwd_found"]), "forward conflicts to move"),
              (str(cal["past_found"]), "found in the data weeks")],
             [("Daily standup", "ops/"), ("Calendar", "ops/#calendar"), ("Safety (EHS)", "ops/#ehs")],
             f"In the data weeks: {cal['surge']} jobs took a unit out on a surge day, and {cal['overrun']} ran past its booked window"
             + (f" ({', '.join(cal['overrun_jobs'])})." if cal["overrun_jobs"] else ".")
             + f" Safety: {f['ehs']['hours']:,.0f} hours worked, {f['ehs']['recordables']} recordables, {f['ehs']['near_miss']} near misses and "
             f"{f['ehs']['stop_work']} stop-work uses reported, {f['ehs']['permits']} work permits, {f['ehs']['findings']} records that do not reconcile."),
        tile("deployments", "Deployments",
             f"The {dp['hall']} GB300 rollout: gates, steps, calculations, permits, and one work order per task from both "
             "partners' Jira projects, complete only when signed and inspected.",
             [(f"{dp['handed']} of {dp['racks']}", "racks handed off (measured)"), (f"{dp['complete']} of {dp['wos']}", "work orders complete"),
              (str(dp["findings"]), "records do not reconcile")],
             [("Open the program", "deployments/"), ("Record checks", "deployments/#checks"), ("Hall C readiness", "deployments/#hallc")],
             "Gates: " + ", ".join(f"{g} {'closed' if c else 'open'}" for g, c in dp["gates"]) + ". "
             + f"Hall C pilot: first compute forecast {dp['hallc']['forecast']} against {dp['hallc']['committed']} committed"
             + (f" ({dp['hallc']['slip']} day{'s' if dp['hallc']['slip'] != 1 else ''} late)" if dp['hallc']['slip'] > 0 else " (on time)")
             + f"; {dp['hallc']['findings']} readiness records do not reconcile."),
    ]
    docs = "".join(f'<li><a href="{p if p.endswith("/") else BLOB + p}">{escape(t)}</a></li>' for t, p in DOCS)
    return (
        f'<section class="hero"><h1>Unified Site Management</h1>'
        f'<p class="sub">Site AUS-1, Central Texas · {escape(f["window"])} · synthetic data; all names and events are fictional.</p>'
        '<p>The Customer leases the halls from a Landlord that runs the building, power, and cooling, and contracts an IT Partner '
        'for the data hall work and a Security Partner for the guards, door alarms, visitors, and media destruction in its halls. '
        'Each is measured against its own SLA from the Customer\'s Telemetry of Record, and outages '
        'that cross the boundary between them are attributed under the Interface Agreement.</p></section>'
        f'{START_HERE}{partners}<div class="grid">{"".join(tiles)}</div>{follow}'
        f'<section class="docs"><h2>Contracts and reports</h2><ul>{docs}</ul></section>')


# A first visit has twenty tabs to choose from; this strip is the short path through the story.
START_STEPS = [
    ("Scorecards", "app/", "what each partner reported against what the Customer measured, and the service credits."),
    ("Availability", "availability/", "where the GPU-hours went, and which partner owns each lost hour under the contracts."),
    ("The rack A07 outage", "alarms/", "one cross-partner event on the Alarm Board, then its post-incident review."),
    ("Weekly Review", "weekly/", "the operating cadence: the week's pack and a one-page leadership brief."),
]
START_HERE = ('<section class="start"><h2>Start here</h2><ol>'
              + "".join(f'<li><a href="{h}">{escape(t)}</a> <span>{escape(d)}</span></li>' for t, h, d in START_STEPS)
              + '</ol></section>')


def html_page() -> str:
    tpl = sitenav.inject((ROOT / "templates" / "hub.html").read_text(encoding="utf-8"), "overview", prefix="")
    return sitenav.finish(tpl.replace("__BODY__", body(facts())))


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--html", metavar="OUT", required=True)
    args = ap.parse_args()
    Path(args.html).parent.mkdir(parents=True, exist_ok=True)
    Path(args.html).write_text(html_page(), encoding="utf-8", newline="\n")
    print(f"Overview -> {args.html}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

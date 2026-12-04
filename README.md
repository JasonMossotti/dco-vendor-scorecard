# Unified Site Management

[![CI](https://github.com/JasonMossotti/dco-vendor-scorecard/actions/workflows/ci.yml/badge.svg)](https://github.com/JasonMossotti/dco-vendor-scorecard/actions/workflows/ci.yml)
[![Deploy demo to GitHub Pages](https://github.com/JasonMossotti/dco-vendor-scorecard/actions/workflows/pages.yml/badge.svg)](https://github.com/JasonMossotti/dco-vendor-scorecard/actions/workflows/pages.yml)

**Site operations for a partner-operated GPU data center, verified with independent telemetry instead of partner self-reporting.**

**▶ [Open Unified Site Management](https://jasonmossotti.github.io/dco-vendor-scorecard/)**, the live demo: scorecards and service credits for three partners, fleet availability, an alarm board, an incident portal, emergency procedures with call lists and an Incident Commander runbook, post-incident reviews, a daily standup, a maintenance and change calendar, safety (EHS) and PM coverage, a weekly operations review with a one-page leadership brief, a failure pattern review, PUE, GPU health, minute-by-minute telemetry for every device family with a site health dashboard, a live page for the whole site, the Hall B rollout and Hall C readiness, the contracts with an ownership trainer, a glossary, a certification register with a training portal (courses, job guides, PM guides, quizzes), and a device directory with an asset register, all built from one synthetic site and one set of contracts.

> Portfolio demonstration. All data, parties, sites, and commercial terms are synthetic and fictional. Not affiliated with, or based on internal information from, any real company.

![Unified Site Management: every partner's headline results and a card for every function](docs/images/overview.png)

## In 30 seconds

At a partner-operated site, partners do the hands-on work and the Customer's site lead owns the outcome. The fictional Site AUS-1 in Central Texas has three partners: a **Landlord** (Caprock Critical Facilities) that runs the building, power, cooling, and CDUs, an **IT Partner** (Ridgeline Site Services) that does the data hall work, and a **Security Partner** (Llano Gate Protective Services) that staffs the guard posts and answers the door alarms, visitors, and media destruction in the Customer halls. All three report that every SLA was met. This project rebuilds every incident from the equipment's own telemetry and finds otherwise:

| | IT Partner (Ridgeline) | Landlord (Caprock) | Security Partner (Llano Gate) |
|---|---|---|---|
| Self-report | Every SLA met or minor exceptions | Every SLA met | Every SLA met, every post staffed |
| Measured Minimum Service Level Defaults | **4** (CSL-07, 08, 09, 11) | **4** (OT-CSL-01, 06, 07, 08) | **2** (SEC-CSL-03, 06) |
| Credits | **$188,700** payable (inside the $222,000 cap) | **$106,200** against rent | **$12,276** |
| Findings (records that do not reconcile with telemetry) | 18 (14 S1) | 8 (7 S1) | 4 (4 S1) |
| Engine self-check on planted discrepancies | 17 of 17; **1,020 of 1,020** across 60 unseen months, 0 false positives | 8 of 8; **480 of 480** across 60 unseen months, 0 false positives | 4 of 4; **240 of 240** across 60 unseen months, 0 false positives |

One outage crosses the boundary between them: during planned work on rack A07's A-side power, the Landlord opens the B-side tap-off by mistake and the rack goes dark for 3.4 hours. The Customer's telemetry attributes it to the Landlord under the Interface Agreement, so it stays off the IT Partner's scorecard (scored without attribution, the IT Partner would show 5 defaults and $222,000). That one event is followed through every page below.

## Contents

| Page | The question it answers | Live |
|---|---|---|
| [Overview](#overview) | How are the three partners doing this month? | [open](https://jasonmossotti.github.io/dco-vendor-scorecard/) |
| [Scorecards](#scorecards) | What did each partner report, and what does the telemetry say? | [open](https://jasonmossotti.github.io/dco-vendor-scorecard/app/) |
| [Availability](#availability-and-repair-turnaround) | Where did the GPU-hours go, who owns each lost hour, and how fast are repairs, stage by stage? | [open](https://jasonmossotti.github.io/dco-vendor-scorecard/availability/) |
| [Alarm Board](#alarm-board) | Which alarms are expected from approved change work, and which are not? | [open](https://jasonmossotti.github.io/dco-vendor-scorecard/alarms/) |
| [Incident Portal](#incident-portal) | What do the partners' own tickets, work orders, and dispatch records say, record by record? | [open](https://jasonmossotti.github.io/dco-vendor-scorecard/tickets/) |
| [Emergency](#emergency) | A P1 has started: what do we do first, who acts, what do we ask on the bridge, and who must be told by when? | [open](https://jasonmossotti.github.io/dco-vendor-scorecard/emergency/) |
| [Post-Incident Review](#post-incident-review) | What happened in an event, why, and what are we doing about it? | [open](https://jasonmossotti.github.io/dco-vendor-scorecard/pir/) |
| [Operations](#operations) | What do we cover at this morning's standup? What work is booked between now and first compute, and does any of it leave a system without its redundant unit? Is every permit, lockout, and training record in order? Does every Landlord device have its next PM booked in time? | [open](https://jasonmossotti.github.io/dco-vendor-scorecard/ops/) |
| [Weekly Review](#weekly-operations-review) | What do we discuss with the partners this week, and what does leadership need to know? | [open](https://jasonmossotti.github.io/dco-vendor-scorecard/weekly/) |
| [Failure Patterns](#failure-pattern-review) | Which failures cluster beyond chance, and who owns the fix? | [open](https://jasonmossotti.github.io/dco-vendor-scorecard/patterns/) |
| [Energy](#energy-and-pue) | What is the site's PUE, and does the Landlord's report reconcile with the meters? | [open](https://jasonmossotti.github.io/dco-vendor-scorecard/energy/) |
| [GPU Health](#gpu-health) | Which GPUs are failing, or about to, and whose side is it on? | [open](https://jasonmossotti.github.io/dco-vendor-scorecard/gpu/) |
| [Telemetry](#telemetry) | Does every system still have its redundant unit right now, and what is every GPU, CDU, UPS, busway, generator, chiller, network link, management port, and storage drive reading, minute by minute? | [open](https://jasonmossotti.github.io/dco-vendor-scorecard/telemetry/) |
| [Live](#live) | What is the whole site doing right now, where is the power coming from, and how long would the UPS batteries carry it if the utility failed this minute? | [open](https://jasonmossotti.github.io/dco-vendor-scorecard/live/) |
| [Deployments](#deployments) | Where is the Hall B rollout, is Hall C ready for first compute, and do the records of both hold up? | [open](https://jasonmossotti.github.io/dco-vendor-scorecard/deployments/) |
| [Agreements](#agreements-slas-as-code) | What exactly did each party agree to, and who owns which fault? | [open](https://jasonmossotti.github.io/dco-vendor-scorecard/agreements/) |
| [Glossary](#glossary-and-code-popups) | What does this code mean, and where is it defined? | [open](https://jasonmossotti.github.io/dco-vendor-scorecard/glossary/) |
| [Training](#training-certification-register) | Does everyone who worked here this month hold every credential the work needs, and what lapses next? Where are the courses, job guides, PM guides, and quizzes for this site? | [open](https://jasonmossotti.github.io/dco-vendor-scorecard/training/) |
| [Devices](#devices-location-pins-and-detail-sheets) | What is this device, where is it, what does it connect to, and does the asset register agree? | [open](https://jasonmossotti.github.io/dco-vendor-scorecard/devices/) |

Then: [how it fits together](#how-it-fits-together), [the site](#the-site), [the data and the engines](#the-data-and-the-engines), [measuring on months the code never saw](#measuring-on-months-the-code-never-saw), [toward live data](#toward-live-data-the-read-only-collector), [tests and deployment](#tests-and-deployment), [run it locally](#run-it-locally), and the [project layout](#project-layout).

## How it fits together

Everything is generated from three sources of truth: the contracts (`sla/*.yaml`), the site (`site/site.yaml`), and the dataset (`data/`). No page, report, or document is written by hand except the human judgment (review narratives, meeting notes, lessons), which lives in YAML and is tested against the facts.

```mermaid
flowchart LR
  subgraph truth[Sources of truth]
    SLA["Contracts as code<br/>sla/common.yaml<br/>it_partner · ot_partner · security_partner<br/>interface_agreement"]
    SITE["Site model<br/>site/site.yaml"]
  end
  GEN["Synthetic generator<br/>config/synthetic.yaml"]
  GEN --> DATA["Dataset<br/>telemetry + partner records<br/>data/sample/"]
  SITE --> GEN
  SLA --> GEN
  DATA --> ENG["Engines<br/>IT discrepancy engine<br/>Landlord engine + attribution<br/>Security Partner engine"]
  SLA --> ENG
  SITE --> ENG
  ENG --> REP["Scorecards, findings,<br/>credits, CAPs<br/>reports/"]
  DATA --> HIST["Layers on their own random streams<br/>security · history · changes · energy · GPU health<br/>telemetry · deployments · readiness · assets · fire<br/>incident comms · audit · calendar · EHS · quarter<br/>certs · engineer notes · PM coverage (data/*/)"]
  REP --> PAGES
  HIST --> PAGES
  JUDG["Human judgment (YAML)<br/>pir/ · weekly/notes/ · weekly/brief/ · patterns/ · qbr/notes/"] --> PAGES
  SLA --> DOCS["Contracts, glossary<br/>docs/sla/ · docs/glossary/"]
  SITE --> DWG["Drawings, locations,<br/>device directory<br/>docs/site/"]
  DOCS --> PAGES
  DWG --> PAGES
  PAGES["Static site<br/>scripts/build_site.py"] --> GH["GitHub Pages"]
```

Every page is a static HTML file with its data embedded as JSON, so it loads instantly and needs no server. The one exception is **Try another month** on the Scorecards tab (`/app/lab/`), which runs the real Python pipeline in the browser to score a month generated from any seed. Each data layer after the sample is generated on its own random stream, so adding one never changes a record or a result that already existed. [`docs/DATA_MODEL.md`](docs/DATA_MODEL.md) describes every layer and file.

## Overview

![Overview page](docs/images/overview.png)

**What it shows.** The landing page: each partner's self-report beside the measured result, then one card per function with its headline numbers (120 alarms this month, 11 expected from change work, 4 outside declared impact; 152 partner records, 30 that do not reconcile) and a button into each. A **Start here** strip links the four pages that tell the story fastest: Scorecards, Availability, the rack A07 outage, and the Weekly Review. A tab bar at the top of every page reaches every function.

**How it works.** `scripts/render_hub.py` fills `templates/hub.html` by computing every number with the same data and code as the page it links to, and `tests/test_hub.py` checks they agree, so the overview can never disagree with a report. The tab bar is defined once in `src/scorecard/sitenav.py` and injected into every page by `scripts/build_site.py`, which also links every ticket number on a page to its record in the Incident Portal.

## Scorecards

![IT Partner scorecard: vendor reported vs. measured from telemetry](docs/images/scorecards.png)

**What it shows.** Seven views: a **site summary** (a card per partner, the credits across all three contracts, the outage that crossed the demarcation, and what attribution changed), the **IT Partner**, **Landlord**, and **Security Partner** scorecards, **Service credits**, the **Quality audit**, and the **Quarterly review**. Each scorecard shows service levels reported vs. measured, credits, the severity log, corrective action plans, every Ticket of Record, and every finding with its evidence, with filters, search, sortable tables, and a link to any finding (`#it/findings/F-001`). **Service credits** explains in plain words what a credit is, works out this month's credits for each partner step by step from the contract terms, and has a calculator for defaults, repeat months, and earnback. A dataset picker switches between the committed sample and the latest 4 weeks (regenerated every Monday by GitHub Actions); **Try another month** opens the Python version, which scores a brand-new month generated from any seed.

<img src="docs/images/finding.png" alt="A finding with its evidence: a repeat failure logged as a new ticket to restart the clock" width="860">

*A finding: a compute tray failed again 29 minutes after return to service and the follow-up was logged as a new ticket. Under ticket rule TR-1 it is one Ticket of Record, measured at 10.4 hours against the 8-hour target. The evidence rows are the exact telemetry and ticket records.*

<img src="docs/images/service-credits.png" alt="Service credits: what a credit is, then each partner's credits worked out step by step" width="860">

*Service credits in plain words: what a credit is, then each partner's month worked out from the contract terms, with a calculator.*

**Quality audit** (`/app/#audit`). The contract has the Customer audit a random 5% of each partner's closed records every month (at least 10). The view shows the month's sample, drawn after the close from a published seed (`python scripts/render_audit.py --sample <seed>` reproduces it), and each record's walk-down: the serial in the slot against the ticket and the BMC inventory, the failed part against the RMA ledger and the cage scan, the cable label, the liquid fittings, the maintenance tag against the PM record, and the work area. Beside the walk-down is the record's trail through the Customer's systems and any engine finding that already cites it. This month the IT Partner passed 7 of 10 and the Landlord 9 of 10 against a 95% target, with four findings (QA-1 to QA-4), each opening a corrective action. Workmanship carries no service credit; it is reported and corrected. Data in `data/audit/` (own random stream), checks in `src/scorecard/audit.py`, report `reports/quality_audit.md`.

**Quarterly review** (`/app/#qbr`). The contract's quarterly business review, one pack per partner for Q3 2026: three 4-week months, Jul 6 to Sep 27. September is the committed sample; July and August are generated by the same site generator with their own seeds, their planted problems drawn by chance around their usual rates (`config/qbr.yaml`, `data/quarter/`). Each pack shows every service level by month with a trend (September's column is the published scorecard), credits by month against the at-risk cap, the rules that need more than one month (repeat-default doubling, earnback, chronic failure), the partner's own report against the measurement, findings by type with repeats flagged, corrective actions, staffing fill, SLA change proposals by a stated rule with the review's notes (`qbr/notes/2026-Q3.yaml`, tested against the facts), and the Hall B and Hall C roadmap. At the sample's rates each partner has a service level below Minimum all three months, so September's credits double under the repeat-default rule: the pack shows that as an adjustment line beside the published month (IT Partner +$33,300, held to the $222,000 cap), and the published scorecard does not change. Rollup in `src/scorecard/qbr.py`, report `reports/qbr.md`.

**How it works.**
- The page is prebuilt like the other tabs: `scripts/render_scorecards.py` (`src/scorecard/scorecards_page.py`) runs the three engines on each shipped dataset when the site is built, so it opens at once. The commercial terms the Service credits view uses come from the SLA YAML.
- **Try another month** (`/app/lab/`) is a Streamlit app (`app/streamlit_app.py`) that runs **entirely in the browser** through [stlite](https://github.com/whitphx/stlite) (Python on WebAssembly). No server: the first visit takes 20 to 40 seconds while Python boots.
- `src/scorecard/app_support.py` runs the same pipeline the command line runs: generator, engines, `build_scorecard(sla, result)`. The scorecard is a pure function of the contract and the data, so a contract amendment is a one-line YAML change and the effect on breaches and credits shows on the next run.
- Service levels are measured from telemetry in `src/scorecard/kpi.py`, using the contract's ticket handling rules (`src/scorecard/measurement.py`, TR-1 to TR-7). Credits, the monthly cap, and the S1 to S4 severity index come from `src/scorecard/sla_model.py`.
- The page is tested in CI with jsdom (`tests/js/scorecards_page.cjs`) and against the reports (`tests/test_scorecards_page.py`); the Python app against a fake Streamlit (`tests/fake_streamlit.py`) that records every element it renders.

**The Security Partner.** Llano Gate guards the Customer halls under its own [Security SLA](docs/sla/SECURITY_SLA.md): guard post coverage, door alarm response (a guard badged at the door within 3 minutes for a forced door, 5 for a held one), visitor escorts, camera availability, leaver badges off within 24 hours, every drive in a failed compute tray destroyed on site (NIST SP 800-88 Destroy) before the tray ships, and record integrity. The measurements never use video or a guard's word: the evidence is the Customer's own access control system (a guard's badge at the post or the alarmed door, the escort's badge before the visitor's), camera health and recorder retention, the identity feed of leavers, the trays' Redfish drive inventory, and the RMA shipments. Its records are generated on their own random stream (`src/scorecard/synthetic/security.py`) from the guard and visitor badges the site already had, and `scripts/run_security.py` plants four discrepancies a month: a post reported staffed with no guard badged in, a door alarm closed with no guard at the door, a visitor in a hall without the escort, and a drive shipped with no destruction certificate. Dispatch records (SIR) appear in the Incident Portal, the Interface Agreement gains five ownership rows and a demarcation point (DM-SEC), and the weekly pack carries a third partner.

<img src="docs/images/security-scorecard.png" alt="Security Partner scorecard: every service level reported at 100%, measured lower from the access control system" width="860">

## Availability and repair turnaround

![Availability: the scheduler's view, GPU-hours lost by owner, and the daily chart](docs/images/availability.png)

**What it shows.** Where the month's GPU-hours went. The scheduler could place work on 99.918% of installed GPU-hours; the IT Partner's CSL-01 measures 99.927%. Of the 1,524.9 GPU-hours the contracts count as lost, 1,279.2 are the IT Partner's (exactly CSL-01's loss) and 245.7 the Landlord's (rack A07, from the power loss to the handoff, the same split as the post-incident review). A bridge walks the scheduler's 1,440.2 GPU-hours to the contracts' total node by node: the contract clock starts at the first fault signal, a repair that did not hold counts as one outage, degraded links count at 25%, and nodes went back to the scheduler a few minutes after their validated return to service. Below: lost hours by cause and by day, each week's CSL-01 beside the IT Partner's self-report, every ticket's repair split into five stages (detect, acknowledge, reach the rack by badge, repair, validate) that add up to the measured time, restoration per Ticket of Record against the reported times, and the spares pipeline (the compute tray class sat below its minimum on 16 of 28 days by the ledger) with RMA shipping lag.

**How it works.**
- `src/scorecard/availability.py` reads only records that already exist (scheduler node states, tickets, badges, health checks, the spares ledger, cycle counts, RMA shipments) and the engine's own scored incidents, so it scores nothing new and no headline number moves.
- A stage with no record says so instead of guessing: the two tickets returned to service without a validation record show "no validation record" and name the engine's finding. The work notes name technicians, so the page shows none.
- The weekly packs carry the week's and month-to-date availability, tested to equal this page; the Overview has a tile.
- On 60 generated months: the bridge closes 60/60 with no scheduler hour left unexplained, the IT Partner's hours equal CSL-01 60/60, and every ticket's stages add up 60/60 (120 of 4,913 tickets have a stage with no record, every one with an engine finding).

## Alarm Board

![Alarm Board replaying the rack A07 outage](docs/images/alarm-board.png)

**What it shows.** Both partners' alarm feeds in one table, each alarm checked against the change work that was approved at that moment. Under Interface Agreement section 10, every change declares the assets it touches, the alarms it expects, the worst severity it may cause, and its window. On the sample month the check flags exactly the rack A07 outage: the B-side tap-off opening during A-side work, and the A side still open after the window closed, which nothing else alerted on.

- **Alarm History** replays the month with a time slider, play speed, and a "Replay Sep 15 (rack A07)" button. **Live Events** runs the same synthetic feed re-dated to the viewer's clock (labeled as simulated) with open trouble tickets and a 6-hour reap time.
- Severity and change-work filters, a period picker in site time, acknowledgment, repeat tallies, flood grouping of related alarms, an alert banner, and a one-click shift handoff.
- **Change work** lists every change with its own timeline; upcoming work is flagged against conflicting changes and open trouble.
- **Notifications** holds the Customer's routing: an on-call schedule and an event matrix that decide who is texted or emailed, with escalation and a replay of the month.

**How it works.**
- `src/scorecard/alarms.py` runs three pure functions. `normalize` turns every alarm-bearing source (BMS, UPS cards, busway monitors, EPMS, CDU controllers, leak and VESDA panels; Redfish, NVLink, fabric, GPU, and scheduler feeds) into one list with four severities, a domain, and the partner ticket raised for it. `classify` checks each alarm against the change declarations active at that instant: **expected**, **out of scope** (undeclared, too severe, or on *connected* equipment, found by walking the site model's power and cooling paths), **out of window** (started early, or left in maintenance after the window), or not change work. `measure_notifications` compares what each party owed (NT-1 to NT-3) with its delivery log.
- The change layer (declarations and delivery logs, `data/changes/`) is generated on its own random stream (`scripts/generate_changes.py`), so adding it changed none of the existing records or reports.
- The alarm map and change-type catalog live in `config/change_alarms.yaml`. `scripts/render_alarms.py` writes the page and `reports/change_alarms.md`.
- Scored on 60 generated months with planted cases: every case found 60 of 60, decoys flagged 0 of 60. A flag means the records do not reconcile with the approved change, not that anyone did anything wrong.

## Incident Portal

![Incident Portal with the rack A07 incident open](docs/images/incident-portal.png)

**What it shows.** Every partner record of the sample month the way the Customer's read-only records access would deliver it: 75 IT Partner incidents (ServiceNow-style INC records), 2 CHG changes from the Customer's change board, 14 Landlord work orders and 18 PM tasks (Maximo-style maintenance records), 10 MOPs, 6 fire protection impairments (IMP), and 27 Security Partner dispatch records (SIR), 152 in all. Drop-downs filter by type, partner, priority, state, hall, category, findings, and dates; the search looks in every field or just one (number, device, part or serial, person ID, work notes, alarm, finding). Each record opens with the partner's fields exactly as stored, **what the Customer's data says** (measured T0 to validated return to service beside what the ticket reported), a timeline at a glance with one lane per party, the exact source records, its alarms, the findings that name it, and related records: the links the records make, the relations a person confirmed, and leads suggested by the data with the reasons that scored them and a button to confirm or deny each one.

**How it works.**
- `src/scorecard/tickets.py` assembles each record from the dataset. Tickets and work orders reuse the post-incident review's timeline builder (`pir.build_review`); changes add the rack's Redfish inventory changes; MOPs add their work orders and PM tasks; PM tasks add the engineer's badge entries.
- The measurement comes from the same scorecard JSON the app shows, so the portal and the scorecards cannot disagree.
- Fire protection impairments (IMP records) carry the fire panel's own restoration time beside the one the Landlord logged.
- **Engineer notes**: a collapsed section on every record holds the fields a person types by hand in that record's system (ServiceNow-style work notes, customer-visible comments, and close notes; Maximo-style work log, failure reporting, and labor; PM checklists and readings; MOP step logs; the guard's narrative, titled Officer notes; the impairment tag and fire watch). `scripts/generate_engineer_notes.py` composes them from each record's own facts, 12 are written by hand, and a check holds every time, serial, device, person ID, and number in a note to its record. Notes follow the partner's own record, so a finding on the record stays a finding.
- Every INC, CHG, WO, MOP, PM, SIR, and IMP number anywhere on the site links here (`#INC3900001`), including inside the Scorecards app.
- Every record carries **Start post-incident review**, which opens the review form filled from that record's own facts, or a link to the completed review when there is one.
- **Related records** separates three things a reader should never have to untangle: the links the records themselves make, the relations a person has confirmed (`tickets/relations.yaml`, with the role who confirmed each and why), and leads **suggested by the data**, each with the reasons that scored it and a **Confirm** or **Deny** button. A relation can also be added by number, with a type of related, duplicate, or follow-up. Confirmations are kept in your own browser and **Export YAML** gives the file they are committed as.
- The suggestions are scored, not guessed: `src/scorecard/relations.py` awards points for place (same device, same rack, a connected device in the device directory, a shared power group or busway or row CDU), time (overlapping windows, within an hour, same day), and shared evidence (the same alarm, the same part or serial, a finding that names both, a MOP covering the work), and nothing qualifies on place or time alone. Every weight and the reason for it is published in `config/relations.yaml`; the person assigned is never a signal, because suggesting a relation because the same technician worked both would read as blaming a person.
- The access itself is a contract term: Records access (RA-1 to RA-6) in both SLAs requires a read-only API account, the full record history and field edit log, and data no more than 15 minutes old. The portal only reads, and shows people by person ID.

## Emergency

![An emergency procedure: always first, the bridge and key numbers, the first 15 minutes, and the questions for the bridge](docs/images/emergency.png)

**What it shows.** What the Customer does in the first minutes of an emergency, in one place, with four tabs:

- **Procedures**: a **decision tree** that asks one question at a time and always starts with life safety (is anyone hurt; is there fire, smoke, or an evacuation alarm), then what is affected, ending at one of **nine procedures**: rack, busway, or UPS power loss; utility outage or generator run; liquid leak; cooling loss; compute or network fabric failure; fire alarm, smoke, or fire protection out of service; security breach; injury or medical emergency; severe weather. Each procedure gives the actions for the first 15 minutes, while it lasts, and return to service, each owned by the party the RACI makes Responsible (the Customer coordinates and decides; it never operates a partner's equipment); five or six **questions to ask on the bridge** for that type of event; a **return-to-service gate** with the A07 lessons written in (every feed closed before power-on, factor F6; a change window decided on the bridge before it expires, factor F5); **who is told and by when**; and the partners' own procedures it relies on, named rather than rewritten. Every procedure prints on **one page** with the bridge number and the key phone numbers, for the day the site network is down too. The sample month's **9 P1 records** are listed as **8 events** (the A07 work order and incident are one event), each tied to its procedure.
- **Call lists**: the standing bridge (dial-in, passcode, backup, roles including a scribe, roll call, rules), 26 contacts by group (Customer, each partner, and outside: 911, the utility, fuel, OEM lines), the on-call rota, the paging tree, and a **leadership notification matrix**: which tier hears about which type of event, and when. Each contact carries the date it was last checked by a test call; one is overdue and flagged.
- **Command** (`#command`, moved here from the Post-Incident Review page; old links forward): the Customer's Incident Commander runbook. A severity matrix puts both SLAs' priorities side by side with the stricter clock and how the Customer commands at each, beside the internal S1 to S4 escalation; the paging tree for a critical alarm comes from the Customer's notification routing; 14 steps in three phases (first 15 minutes, while the bridge is open, restoration and close) each name their clock; and three status-update templates (to leadership, and from each partner's lead). Below it, the rack A07 outage is **replayed** against the runbook: 9 of 14 steps met, 5 missed (the bridge opened at 19 minutes against 15, one 65-minute gap in the Landlord lead's updates, a 2 h 37 min gap in leadership updates, no decision as MOP-310's window expired, and restoration confirmed while the A-side feed was still open). Each miss says why, and the bridge's comms log is shown in full. A missed step is a process finding for the review, not an SLA default.

<img src="docs/images/command-replay.png" alt="The rack A07 outage replayed against the Incident Commander runbook: 14 steps, 9 met, 5 missed" width="860">

- **Response** (`#respond/<record>`): the **P1 response console**, opened by **Open emergency response** on any P1 record in the Incident Portal (a P2 gets **Escalate to emergency response**), by a banner on the Live page while its clock is inside a P1, and from the daily standup's open P1s. Records that are one event open one response. Three columns: the **event**, pre-filled from the records (records, procedure, start and how it was detected, devices, racks and GPUs, a GPU-hours-lost counter, the SLA clocks counting down, what one more failure takes down from Site health, change work in the next 24 hours with **Hold** or **Proceed** logged as a decision, open permits, spares below minimum, the partners' NT-1 pages and whether they were on time); **command and notifications** (who holds command and handovers; one notice per leadership tier for that type of event, each a pre-filled message plus a **free-text field**, Send, sent time, acknowledgement, and escalation to the on-call secondary at 15 minutes and site leadership at 30 when nobody acknowledges; the next leadership update due); and the **bridge and procedure** (dial-in, the open time against the 15-minute clock, roll call with join times and roles, the checklist by phase, the bridge questions with answers, the return-to-service gate that locks **Declare return to service** until it is complete, and a decision log apart from the timeline). Every action writes the timeline. **Nothing is ever sent**: the console is a demonstration, and its state lives in the browser. **Drill** simulates acknowledgements and joins on a seeded stream, one tier never answering so escalation shows; **Replay** plays the A07 bridge from its comms log, ending on the same 9 of 14 as the Command view. **Close response** exports YAML and starts the post-incident review with its communications, Incident Commander, and due date (5 business days) filled in.

<img src="docs/images/emergency-response.png" alt="The P1 response console for the rack A07 outage in Drill mode: the event card, notifications with acknowledgements, and the bridge roll call" width="860">

**How it works.** The procedures are the Customer's judgment in `config/emergency.yaml`, held to the facts by `tests/test_emergency.py`: every clock the contracts or the runbook set (the bridge's 15 minutes, the leads' 30-minute cadence, the first leadership notice, generator fuel hours) is read from its source, never restated; every partner action names a RACI row the partner is Responsible for (the test caught one that was not); every path through the tree ends at a procedure and every procedure is reachable; every P1 record in the sample matches exactly one procedure; every contact is a role with a fictional `555-01xx` number or `example.com` address. The injury procedure cites the federal reporting deadlines (29 CFR 1904.39). `scripts/render_emergency.py` writes the page and `docs/emergency/`. The console's facts are gathered once per event in `emergency.responses()`, reusing the daily standup's own functions for change work, permits, redundancy, spares, and on call, so the two pages cannot disagree; its clocks come from the SLAs, the runbook, and the notification routing file. `tests/js/emergency_console.cjs` opens every P1 record's console and checks its facts, the escalation minutes, the gate, the export into the review form, Drill, the A07 replay, and that nothing calls the network.

## Post-Incident Review

![Post-incident review of the rack A07 outage](docs/images/pir.png)

**What it shows.** A standardized, blameless review form built on Google SRE practice and the Uptime Institute's Outage Severity Rating, with three tabs:

- **Reviews**: every completed review and every draft, searchable by event date range, record number, and device name. A record number matches the review's own record and everything related to it, so searching a work order number finds the review of its incident; a device name matches the devices the record names, and optionally anything one connection away in the device directory, so a rack's compute tray finds the review of its rack.
- **Review**: a completed review, four of them so far: the cross-partner rack A07 outage, a CDU that lost pump redundancy and was closed three hours early in the records, an NVLink switch tray failure that drained a rack, and a utility outage the generators carried. Page one answers four questions in plain language for any reader (what happened, who was affected, why, what we are doing), then an impact strip and a swimlane timeline that shows each party's time in its own color.
- **Blank form**: enter any record number, or press **Start post-incident review** on any record in the Incident Portal, and every factual field fills from the data: times, response against the right partner's targets for that priority, the timeline with each source record, attribution, measurement, findings, and related records. Narratives, factors, and actions stay editable, drafts save as you type in your own browser, and **Export YAML** gives the file a signed-off review is committed as.

![Impact strip and timeline at a glance](docs/images/pir-timeline.png)

The technical sections follow: response against targets, every alarm and event reproduced exactly from its source record, the attribution decision, contract and EHS consequences, contributing factors (classified the way Uptime classifies human-error outages), lessons including where we got lucky, owned and dated action items, the communications log, a repeat-event check, and sign-off. A plain-language toggle hides the technical sections for leadership; the review prints to PDF or exports to Markdown.

**How it works.** Facts come from the data, judgment comes from people. `src/scorecard/pir.py` builds every time, duration, and source record from the dataset, for any of the 152 records the Incident Portal holds: a rack losing power is measured from the power loss through the handoff (FA-3) to the return to service, any other incident or work order from the Customer's measured start of the event against that partner's target for its priority, and a change, MOP, or maintenance task against its approved or due window and the work its records show. The written part of each review lives in `pir/reviews/*.yaml`. Tests hold the prose to the facts: every clock time and every duration a review quotes must exist in its facts, every source record must be reproduced exactly, each repeat event must be ruled in or out, no action may be shown open past its due date as of the review's own snapshot, and no review may name an individual. `scripts/render_pir.py` writes the page and one Markdown review per YAML file (for example [`docs/pir/PIR-2026-001.md`](docs/pir/PIR-2026-001.md)); a jsdom browser test exercises the page, its search, and its drafts in CI. The runbook (`config/incident_command.yaml`) reads its contract clocks from the agreements, so the bridge's 15 minutes, the review's 5 business days, the leads' 30-minute cadence (the stricter of the two SLAs' P1 terms), and NT-1's 5-minute page can never drift from the contracts. The records had no bridge timestamps, so the replay adds an incident comms log on its own random stream (`data/incident_comms/`, from `config/incident_comms.yaml`); tests hold it to the records (restoration declared only after the busway shows the feed closed, return to service only after the scheduler shows the nodes back) and to the review (every leadership update the review lists is in the log at the same minute, word for word), and every time and factor a miss's note quotes must be in the facts ([`docs/emergency/incident-command.md`](docs/emergency/incident-command.md)).

## Weekly Operations Review

![Weekly operations review, week 38](docs/images/weekly.png)

**What it shows.** The pack the Customer's site lead brings to the weekly joint review with the partners, one per week of the sample month, in meeting order: a status line per partner (on track, at risk, or below Minimum month to date), every service level for the week and month to date beside the partner's own report with overstated figures flagged, P1 incidents in full and P2 exceptions, new findings, open post-incident actions, a seven-day look-ahead (approved MOPs and changes, maintenance due, Hall B handoffs, rostered shifts), staffing, spares, safety, and the meeting's decisions, priorities, and asks.

**How it works.** `src/scorecard/weekly.py` computes each pack with the same engines as the monthly scorecards, as of the end of its week. Three rules keep it honest, and each is a test:
- **Early warnings, not credits.** The contract settles monthly, so a weekly pack never shows a credit.
- **Nothing known early.** A pack uses only what existed by the end of its week; a finding appears in the week its discrepancy was observed.
- **The weeks reconcile with the month.** The last week's month to date equals the monthly scorecards for every partner, weekly power availability averages exactly to the monthly figure, and every finding and incident is counted exactly once, on the sample and on 20 generated months.

**Leadership brief.** A second view of each week, sized to print on one page for site leadership: four headline numbers in plain language (fleet availability, Hall B racks handed off on time against their committed dates, each partner's service levels below minimum, and PUE against its target), then the top three risks with owners and dates, the decisions needed, and the asks. The numbers are read from the week's pack and tested to equal it (Hall B racks also equal CSL-09 month to date); the risks, decisions, and asks are written in `weekly/brief/<week>.yaml` and tested against the facts like the notes: every reference is in that week's facts, every number appears in them, codes stay out of the text, owners are roles, and no credits are shown. Link to one with `#2026-W38/brief`.

<img src="docs/images/leadership-brief.png" alt="Leadership brief for week 39: four headline numbers, the top risks, and the decisions needed" width="860">

Decisions and asks are written in `weekly/notes/2026-W38.yaml`; `scripts/render_weekly.py` writes the page and [`docs/weekly/`](docs/weekly/) (each week's pack and its brief).

## Operations

<img src="docs/images/ops-standup.png" alt="Daily standup for one day: the day strip, top three today, open incidents with their restore clocks, overnight, work windows, and staffing" width="860">

**What it shows.** The **daily standup** (`/ops/`, the tab's opening view): one page per day of the month for the contract's 15-minute daily forum, as the records stood at 07:30. It opens on the latest day; the strip above picks any other. Each page has:
- **Top three today**, by a stated rule (`config/standup.yaml`): an open P1 or P2 with at least half its restore time used, then a redundancy group reduced at the standup, then a deployment step past its due date on a rack due for handoff within 7 days (one per rack)
- open P1 and P2 incidents with their restore clocks, and redundancy at the standup (Site health's groups)
- overnight: records opened by all three partners, redundancy reduced, and reported safety events since the 19:00 handover
- today's work windows from the Calendar with its conflicts, Hall B deployment steps due or overdue, Hall C scripts, and permits open or issued
- spares below their contract minimum, each shift's roster against the badge records, and who is on call (the Customer's rota, the shift leads, the duty managers)
- the day close at 19:00, and the week to date against its weekly pack

**How it works.** `src/scorecard/standup.py` runs the same engines and layers as the weekly pack. The operations day runs from one night shift handover to the next, the boundary the weekly packs use, so the seven days of every week add up to its pack: P1 and P2 incidents opened, findings raised, permits issued, and CSL-10 technician hours. Changes worked add up to the Calendar's data weeks. `python scripts/render_standup.py --robustness 60 --jobs 4` reconciles the days of 60 generated months with their weeks. Nothing on the standup is a finding. Report: [`reports/standup.md`](reports/standup.md).

<img src="docs/images/ops-calendar.png" alt="Maintenance and change calendar: twelve weeks of booked jobs with surge days, the freeze, and conflicts marked" width="860">

**What it shows.** The **maintenance and change calendar** (`/ops/#calendar`): every booked job at the site on one calendar, from the first data week to Hall C first compute. It holds the Customer CAB's changes, the Landlord's MOPs, the change-approval queue, the Landlord's maintenance, both partners' Hall B rack milestones, and the Hall C commissioning scripts. Click a day for its timeline, a job for what it takes out of service, or a finding for the overlap drawn against what the devices recorded. Four checks run against the redundancy groups Site health uses:
- two jobs in one redundancy group at once, which leaves the group below N
- work on both feeds of one rack at once
- a unit out of a Hall B or site-wide group on a deployment surge day (two or more Hall B energizations)
- work that takes a site-wide unit out in the 7 days before first compute

The data weeks are reported as found: four jobs took a unit out on a surge day, and MOP-310 ran 2 h 06 min past its window while the rack's other feed was open (the A07 outage). The forward schedule has four planted conflicts, one of each kind.

**How it works.** `src/scorecard/change_calendar.py` reads the records and the forward schedule (`data/calendar/`, own random stream, `scripts/generate_calendar.py`), works out from each job's title what it takes out (`config/calendar.yaml`), and checks that against the impact declarations and against the devices: every device action on a job's equipment that starts in its window must end inside it. The forward schedule is placed by its own planner rules, not by the checks, so the robustness run (`python scripts/render_calendar.py --robustness 60`) tests the checks against an independent plan. Report: [`reports/change_calendar.md`](reports/change_calendar.md).

<img src="docs/images/ops-ehs.png" alt="Safety (EHS): the monthly EHS report by partner, the work permits, and the record findings" width="860">

**What it shows.** **Safety (EHS)** (`/ops/#ehs`): the contract's monthly EHS report by partner (hours worked from the badge records, recordables, TRIR and DART per 200,000 hours, near misses, stop-work uses, first aid, permits issued, open corrective actions), every work permit with its people's training, and four record checks:
- work with no permit: a job the records say needs one, or a tap-off breaker operated with no permit open on it
- a lockout recorded while the device shows the circuit energized
- a person named on a permit, or an electrical task's engineer, without current training (with their badge-ins that day)
- a permit closed before the work ended

Click a permit for its timeline against the device and the job, or a finding for its evidence. The A07 outage shows up on its own: the B-side tap-off was opened before any job on it existed, so no permit covers it (PIR-2026-001 refers it to Customer EHS). Reported near misses and stop-work uses are counted and are never findings.

**How it works.** `src/scorecard/ehs.py` works out from the records which jobs need which permit (`config/ehs.yaml`: a Landlord MOP or maintenance record by its work type, a corrective work order by its fault class, the IT Partner's overhead cabling step), takes the work from what the device recorded, and compares the permits and training records (`data/ehs/`, own random stream, `scripts/generate_ehs.py`) with them. Four record problems are planted; `python scripts/render_ehs.py --robustness 60 --jobs 4` scores 60 generated months. The weekly pack's section 8 counts the week's permits and reported events, which add up to the month. Report: [`reports/ehs.md`](reports/ehs.md).

**What it shows.** **PM coverage** (`/ops/#pm`): every Landlord device the maintenance schedule covers in Halls A and B and the site-wide plant (69 devices and rooms, 90 device-task lines; Hall C joins at handover), each task's last completion, its next due date and grace limit, and whether it is booked on the maintenance calendar in time, looking ahead to Hall C first compute. Four checks:
- a task past its grace window with nothing recorded
- a task booked after its grace window
- a task due before first compute with nothing booked
- a device that needs PM and has no record (no baseline)

The sample has 14 findings (PMC-1 to PMC-14): 2 overdue, 3 booked late, 5 due with nothing booked, and 4 tasks with no baseline (thermal walls, CRAHs, facility water pumps, and medium-voltage switchgear, 18 devices). Each kind has its action in the Landlord SLA's coverage procedure (section 11.1): a booking request answered within 5 business days, a late booking moved or deferred with the Customer's signature, an overdue task booked within 2 business days, a baseline within 30 days. A coverage finding is a planning finding and changes no service level. Click a line for its history or a finding for its evidence; each covered device's card on the Devices tab carries its PM line.

**How it works.** `src/scorecard/pm_coverage.py` expands the Landlord SLA's maintenance schedule to every device it covers (`config/pm_program.yaml`), takes each line's last completion from the PM records, or from the opening register before the records begin (`data/pm_coverage/`, own random stream, `scripts/generate_pm.py`), and walks each due date against the Calendar's forward schedule. Three record problems are planted, one of each kind; the rest are reported as found. `python scripts/render_pm.py --robustness 60` scores 60 forward schedules and opening registers. Report: [`reports/pm_coverage.md`](reports/pm_coverage.md).

## Failure Pattern Review

![Failure pattern review summary](docs/images/patterns.png)

**What it shows.** The half-year review of every failure in Hall A before the sample month (496 failures in 26 weeks). Three patterns stand out, each with a different owner from the Interface Agreement's ownership matrix: an optic lot failing at 4.8 times the rate of the other lots (Customer and IT Partner), reseats that do not fix XID 79 faults (IT Partner), and GPU thermal slowdowns caused by a CDU that ran warm for 48 days without reaching its alarm (Landlord, although every ticket sat in the IT Partner's queue). The rack with the most tickets is not a pattern.

![Pattern P1: failures in the racks CDU-A3 serves against its supply temperature](docs/images/pattern-cdu.png)

**How it works.**
- Failures come from telemetry (DCGM, UFM, Redfish), never from ticket text; tickets supply only the fix that was applied.
- `src/scorecard/patterns.py` groups failures by rack, the racks a CDU serves, tray slot, optic lot, and the fix applied. Location and lot groups get an **exact binomial test** of their share of failures against their share of the installed base; fix effectiveness gets a **one-sided Fisher exact test** of 30-day recurrence. A group is a pattern only with enough failures, a rate well above the rest, and a p-value under the threshold divided by the number of tests in its family (**Bonferroni**). High ratios that chance could still explain become watch items.
- For each pattern the analysis checks the evidence for a cause on each side of the demarcation and looks the component up in the RACI to name the owner.
- The history (`data/history/`) is generated on its own random stream by `scripts/generate_history.py`. Root causes, lessons, and standard-work changes are written in `patterns/lessons.yaml` and tested against the facts.
- Scored on 60 generated histories with the patterns moved each time: optic lot 60 of 60, CDU drift 60 of 60, reseat 41 of 60, decoys 0 of 60.

**Predictive maintenance** (`/patterns/#predict`). Four detectors read condition data a site already collects and say, per device, healthy, watch, or raise a work request, with the evidence and a projected date: optic modules trending toward their own DOM warning (a robust Theil-Sen trend, with a step or a far-end fault told apart from wear), GPU memory errors building toward an uncorrectable XID (the GPU Health tab's rule), CDU filters reaching their change limit before the next scheduled change (pressure drop corrected to design flow), and CDU pumps needing more speed for the same flow (a CUSUM drift test against each pump's own baseline). A backtest over the half-year history warned 69 of 108 optic failures (median 10.0 days ahead), 36 of 68 GPU memory errors (4.6 days), the fouled filter (29.5 days), and the worn pump (28.7 days), with no false alarms; the failures with no warning gave no sign in the readings. Each work request (PDM-####) goes to the party that does the work under the Interface Agreement RACI. A prediction is a forecast, not a finding: it changes no SLA result. `scripts/predict.py` runs the same detectors on a site's own exports (the input contract and a model card per detector are in [`docs/predict/`](docs/predict/README.md)), for a 90-day shadow-mode pilot before anyone acts on it.

## Energy and PUE

![Energy and PUE: tiles and the 52-week chart](docs/images/energy.png)

**What it shows.** Power usage effectiveness for the sample month from the site's meters (1.431), set beside the PUE in the Landlord's monthly energy report (1.367) and the 52-week PUE the Landlord SLA tracks (1.425 against a target of at most 1.35, missed: the site runs its full cooling and house load while Hall B is still deploying). A stacked bar per four-week period splits PUE into cooling, the power path, and house load, so the free-cooling winters and the hot summers are visible; a daily line shows the month. Two findings: the report does not reconcile with the meters (its PUE matches IT energy read at the UPS inputs instead of the outputs), and a chiller's free cooling was left off for six days after maintenance with no change record.

**How it works.**
- PUE follows ISO/IEC 30134-2:2026: total facility energy (utility revenue meters, plus generator energy only while the generators carried the site in an outage) divided by IT energy (UPS output meters), both as energy over the period. Partial PUE splits the overhead into cooling, power path, and house load.
- `src/scorecard/synthetic/energy.py` generates hourly meters on its own random stream: IT energy is each hall's racks' power from the GPU telemetry plus busway loss (the same numbers the power telemetry builds on), and cooling follows a Central Texas weather model and a free-cooling chiller plant (`config/energy.yaml`, every assumption marked). The 12 four-week periods before the sample are synthetic history.
- `src/scorecard/energy.py` recomputes the report's PUE the common wrong ways (UPS inputs as IT, house load left out, generator energy left out) and names the one that matches; it reads the chiller free-cooling log for lockouts over 24 hours and estimates their extra energy with the plant model.
- The terms are Landlord SLA section 22 (OT-EN-01 monthly report, OT-EN-02 PUE over 52 weeks, OT-EN-03 free-cooling availability). PUE is a Key Measurement with no credits, so the Landlord's credits are unchanged. The weekly packs carry the week's and month-to-date PUE, tested to reconcile with this report.
- Scored on 60 generated months with the report error and the lockout moved each time: every report error found (49 of 49, cause named each time), every lockout found, 109 of 109 in all, no report flagged when it was right (11 of 11), 0 false positives.

## GPU Health

![GPU Health: tiles and the rack status grid](docs/images/gpu-health.png)

**What it shows.** Every GB200 rack in Hall A and every powered-on GB300 rack in Hall B, one cell per rack per day, colored by its worst health result; selecting a rack lists its trays and what each one raised. Four findings, all on the IT Partner's side: a GPU whose corrected memory errors are rising with no failure yet (drain and replace it now), two nodes returned to service while a GPU still had a row remap pending (one is the existing phantom fix, seen from the health data), and a tray throttling while its CDU held the rack band (the cause is inside the rack). Three of the month's ten uncorrectable memory errors were flagged at least a day ahead.

**How it works.**
- The data is synthetic, modeled on public DCGM-style health checks and NVIDIA's public XID catalog, on its own random stream (`src/scorecard/synthetic/gpu_health.py`, `config/gpu_health.yaml`, every threshold an assumption). Every XID already in the month appears as a health watch on the same GPU at the same time and clears when the scheduler returns the node to service or the tray is replaced, so nothing contradicts the records shown elsewhere.
- `src/scorecard/gpu_health.py` flags GPUs whose remapped rows or corrected errors are rising, checks every return to service for a remap still pending, and walks thermal slowdown across the cooling demarcation (DM-COOL): a CDU out of band puts it on the Landlord's side, a CDU in band puts it inside the rack.
- The month's two CDU pump trips dipped flow inside the band and throttled no GPU, which matches the attribution report and OT-CSL-03 at 100%.
- Scored on 60 generated months with the cases moved each time: every planted case found, 548 of 548 (early warning 360/360, remap pending at return 97/97, hot trays 60/60, CDU excursions 31/31), 0 false positives against 1,942 stable remaps, 120 error bursts, and 1,159 brief slowdowns.

## Telemetry

![Telemetry opens on Site health: redundancy against the design, a tile per device family, and the hall map, at any hour](docs/images/telemetry.png)

**Site health.** The tab opens on the whole site at one hour, with a replay clock over the month. Redundancy is the headline: for each of 28 systems (utility feeds 2N, generators N+1, IT UPSs 4 make 3, mechanical UPSs and rack feeds 2N, CDUs and their pumps, chillers, water pumps, thermal walls and their fans, CRAHs, the management aggregation pairs, and each hall's storage cluster, storage leaves, and spines), the units in service against the units the design needs; amber means running at N with no spare, red means below N. Under it, a tile per device family with each hall's main readings, a map of all 64 racks with their CDUs, and the conditions behind every amber or red. At the Sep 24 utility outage hour it shows 0 of 2 utility feeds and the site on generators; at Sep 15 16:00 it shows rack A07 red with both feeds lost. It shows readings and redundancy, not alarms, and there is no single health score, because one number would hide which redundancy is gone.

- `src/scorecard/site_health.py` reads only what the seven telemetry sections publish (their hourly tiers and recorded state changes) and the topology in `site/site.yaml`. A unit counts as out for any minute a recorded state says so, planned work included: the design is at N while a pump is out for a filter change, even though the CDU's own redundancy status reports only failures. Thresholds are in `config/site_health.yaml` (ASHRAE's recommended and A1 allowable supply air, 75% per UPS for 4 make 3).
- It is checked against the hourly figures each section publishes, which it was not built from: bypass minutes, busway dead minutes, chiller alarm and BMS-off minutes, fans running, pump redundancy, dark racks only while both feeds are lost, generators running whenever the utility is lost, management switches up, storage protection, and each hall's GPU power adding up to its UPS output. On the sample, 162,730 of 162,730 cases agree. Report: `reports/site_health.md`.

**GPUs.** Every GPU at the site (3,312 in 46 racks) sampled once a minute for the month, in the published format of NVIDIA's open-source DCGM exporter: temperature, memory temperature, power, energy, utilization, SM clock, memory used, tensor activity, the last XID, remapped rows, pending remaps, corrected errors, and the time spent throttled for heat or power. A heatmap of every rack by hour opens a rack's 72 GPUs at any hour, and a GPU's month by hour, with its XIDs, drains, and slowdowns marked and linked to their tickets. Around each event the page has one-minute detail for the tray's four GPUs, and shows the exporter's own text output (`/metrics`) at any of those minutes. Hall B's GB300s are capped at 1,200 W to fit the 132 kW rack envelope, so they spend much of the month held at that limit.

**How it works.**
- The data is synthetic and on its own random stream (`src/scorecard/synthetic/telemetry.py`, `config/telemetry.yaml`): field names, metric types, help text, and labels as the exporter publishes them; a workload model per rack (one job per NVLink domain, checkpoints, restarts after a GPU fault, burn-in on Hall B until each node's validated handoff); temperature following power above the CDU supply. Every number is an assumption or a cited public figure.
- It is shaped never to contradict the records the other pages show, and `src/scorecard/telemetry.py` checks that from what the telemetry publishes: each rack's daily peak and each counter row's peak (in whole degrees, as the exporter reports), every XID at its minute, drains with nothing running, the rack A07 power loss as a gap with no samples (not zeros) matching the Landlord's record, slowdown temperatures only inside recorded episodes, remapped rows and corrected errors day by day, Hall B silent before power-on, and GPU energy below the UPS output. On the sample, 60,257 of 60,257 cases agree.
- Storage is tiered as a real site would: rack hourly and one-minute windows around events are committed (`data/telemetry/gpu/`); the per-GPU hourly tier (about 37 MB) is built when the site is published, and its checksums are committed so the tests catch any drift.
- Building it found one disagreement in the GPU Health data itself: a brief slowdown could read higher than its rack's recorded daily peak. The GPU Health generator now records the higher reading (18 rack-days changed by under 1 °C; no finding or headline moved).

**CDUs.** A selector on the left picks the device family: Site health, GPUs, CDUs, Power, Network, Mechanical, and Storage. The 8 CDUs serving Halls A and B (CoolIT CHx2000, one duty pump and one standby, PG25) are read once a minute over **DMTF Redfish**, the open standard the site already uses for its read-only access to the Landlord's CDUs: the `CoolingUnit`, its primary (facility water) and secondary (rack loop) `CoolantConnectors` with supply and return temperature, flow, pressures and `HeatRemovedkW`, both `Pumps`, the filter, the reservoir, two leak detectors, and the environment. No CDU maker publishes its Modbus register map or BACnet point list (they ship with the unit or under NDA), so the BMS point numbers on the page are labelled illustrative. Each CDU has a month by hour, its events linked to the work orders, PMs, and tickets, and the Redfish JSON a client would read at any minute.

- `src/scorecard/synthetic/telemetry_cdu.py` and `config/telemetry_cdu.yaml` build the readings on their own random stream; `src/scorecard/telemetry_cdu.py` checks them from what they publish against every CDU record: the hourly supply and flow to the last digit, each pump failure (the failed pump was the one running, flow dips for a minute while the standby ramps), each filter-change isolation, the leaks on the right detectors, the filter's pressure drop falling only at a recorded change, the facility water temperature in the energy meters, the CDUs' own draw inside the metered mechanical load, and a **heat balance**: each hall's heat removed equals the liquid share of its racks' power in the GPU telemetry, so rack A07's power loss and Hall B's burn-in show on the CDUs too. On the sample, 664,024 of 664,024 cases agree.

![Power telemetry: the one-line diagram coloured by the month's peak load](docs/images/telemetry-power.png)

**Power.** Every UPS, busway run, tap-off, and generator, read once a minute in its maker's published point map: the Galaxy VX and VL UPSs over SNMPv3 (UPS-MIB, RFC 1628, and APC PowerNet-MIB) with the Galaxy VX Modbus registers beside them, the Starline busway's M70 meters over SNMP, and the CAT generators' EMCP 4.4 controllers over Modbus. A one-line diagram colours the power path by the month's peak load; each UPS has its month by hour and any minute with the SNMP walk or Modbus read a client would get; each busway run shows its current against the one-feed limit beside its partner's; each generator shows its runs against the NFPA 110 30% line, with GEN-4's short test (finding L-003) marked. **Utility and ride-through** (`#utility`): the Landlord's revenue meters on the two 13.8 kV mains (PowerLogic ION9000, read through PME) once a minute, with voltage per phase, current, kW, power factor, frequency, and THD, and the UPS ride-through in minutes and seconds: how long the batteries would carry the present load if the utility failed and the generators never took it (IT load at least 9:00 all month, cooling 20:30), against the 12 seconds the generators took on Sep 24. The mains' energy equals the energy meters, so PUE is unchanged; 8 agreements, 496,451 of 496,451 cases.

- `src/scorecard/synthetic/telemetry_power.py` and `config/telemetry_power.yaml` build the readings bottom up on their own random stream: each rack's power from the GPU telemetry splits across its A and B tap-offs, runs add busway loss, and each UPS carries its runs, so the hall totals are the racks. The records drive every state: UPS bypass, battery, and module events, tap-off breakers opening and closing, a busway losing its feed, the generators' monthly tests, and the utility outage (UPSs on battery for 11 to 14 seconds, then all 7 generators carrying the site).
- `src/scorecard/telemetry_power.py` checks them from what they publish: each rack's two tap-offs against its power, every breaker and feed loss at its recorded minute, the power tree up to each hall's UPS output and input every hour against the energy meters, UPS modes and batteries against the event log, the mechanical UPSs against their polls and the CDUs' draw, every generator reading, the outage energy within 0.2% of the meter, and voltage and frequency inside ANSI C84.1 range A. On the sample, 140,299 of 140,299 cases agree.

![Network telemetry, East-West: every InfiniBand leaf by hall and rail, with each hall's totals](docs/images/telemetry-network.png)

**Network.** Every back-end InfiniBand link (3,312, one per GPU, rail-optimized to 92 leaf switches) and every NVLink switch tray (414), read once a minute under the published names: the IBTA port counters as NVIDIA UFM Telemetry and `perfquery` name them (PortXmitDataExtended, SymbolErrorCounterExtended, LinkDownedCounterExtended), the optic's receive power, SNR, raw BER, and temperature, the tray end through node_exporter, the leaf chassis over SNMP (Quantum-2) or gNMI (Quantum-X800), and the NVLink trays under the NMX-T names NVIDIA publishes. A fabric map shows every leaf by hall, rack pair, and rail; each port has its month by hour and minute detail around every fault with what UFM, `perfquery`, `mlxlink`, and the tray's node_exporter would read; the wrong-end optic swap on leaf-a07-r1:swp18 (finding F-011) shows the errors continuing until the host end was replaced.

- `src/scorecard/synthetic/telemetry_network.py` and `config/telemetry_network.yaml` build the readings on their own random stream: traffic follows each tray's GPUs, a failing optic shows its signature (low receive power for a host-end laser, low SNR for a switch-end receiver) before its errors, and every link event comes from the fabric manager's records. Rack A07's power loss and Hall B's cabling now log their link events as a real fabric manager would; the engine and alarm board fold the outage's 144 events under the rack outage (`src/scorecard/fabric.py`), so every headline number is unchanged.
- `src/scorecard/telemetry_network.py` checks them from what they publish: every symbol-error report against the counter, each link down exactly between its recorded down and up, every link's far end against the device directory, traffic only while the tray's GPUs report, each Hall B rack's 72 links up from their recorded cabling, the optic signature before each replacement on record, uplinks carrying their share, the NVLink trays against the NMX records, and every reading inside the module's published range. On the sample, 33,917 of 33,917 cases agree.

![Mechanical telemetry: the chiller plant by hour, with free cooling, trips, and BMS holds](docs/images/telemetry-mechanical.png)

**Mechanical.** The chiller plant (11 Liebert AFC free-cooling chillers, N+1), the 3 facility water pumps, the facility water loop, the 8 thermal walls, and the 6 electrical-room CRAHs, read once a minute over **BACnet/IP** from the Landlord's BMS server under the point names Vertiv publishes for its iCOM controllers. A plant chart shows every chiller's hour (compressors, free cooling, tripped, or held off by the BMS) against the outdoor air, and each machine has its month by hour and the BACnet read a client would get at any minute. The hourly energy meters split into each machine, and each hall's thermal walls carry the heat its CDUs do not.

- `src/scorecard/synthetic/telemetry_mechanical.py` and `config/telemetry_mechanical.yaml` build the readings on their own random stream; `src/scorecard/telemetry_mechanical.py` checks them against the records: chillers, pumps, and CRAHs adding up to their energy meters every hour, each hall's thermal walls plus its CDUs equal to its mechanical UPS output, chiller capacity equal to the plant's heat and loop flow equal to the water its users draw, the supply header against the metered water temperature, every compressor trip, BMS hold, and free-cooling lockout exactly over its recorded span, and no alarm or hold the records do not have. On the sample, 16,035 of 16,035 cases agree.

![Management network telemetry: BMC polls answered by hall, and the records that do not reconcile](docs/images/telemetry-management.png)

**Management network.** The out-of-band plane the Customer reads every rack through: 2,240 BMCs (every compute tray, power shelf controller, and NVLink switch tray), 128 rack management switches (one out of band and one in band per rack), 4 aggregation switches, and 8 console servers. Every BMC's Redfish service root is polled once a minute by the Telemetry of Record, every switch and console server is read over SNMPv3 with its traps, and the IT Partner's console sessions are logged. A span with no answers is a span with no evidence. Four findings, each a case where records do not reconcile: a power shelf's redundancy check recorded as passing while its BMC was not answering, three Hall B BMCs first answering 10 hours after the rack's milestone M4 was reported complete, a management switch down for 19.9 hours with no ticket, and two console server ports labelled the wrong way round. 4 of 4 planted, 0 false positives; 132,944 of 132,944 cases agree (`src/scorecard/telemetry_mgmt.py`, own random stream).

![Storage telemetry: each hall's cluster, the fabric, GPU-hours idle on storage, and the spares shelf](docs/images/telemetry-storage.png)

**Storage.** Each hall's storage cluster (16 generic all-flash storage nodes, 24 NVMe drives each, erasure coding 8+2) and the storage and in-band Ethernet fabric that connects every compute tray to it (SN5600 leaf pairs per row, a storage leaf pair and a spine pair per hall, as in NVIDIA's GB200 SuperPOD reference architecture), read as the Customer's Telemetry of Record would: each drive bay's Redfish Drive resource once a minute, every fabric port over SNMPv3 IF-MIB with its traps, and the clients' I/O stalls from the Customer's job telemetry. A storage fault idles GPUs that are healthy, so neither the scheduler nor CSL-01 counts the time; this section measures it (271.6 GPU-hours in the sample month, shown beside the Availability bridge) and names the owner. The Network family is split in two: East-West (GPU to GPU: InfiniBand and NVLink) and North-South (in and out of the racks: this storage fabric and the management network).

- `src/scorecard/synthetic/telemetry_storage.py` and `config/telemetry_storage.yaml` build the data on its own random stream: drive failures, predictive swaps, rebuilds, node reboots, port blips, and flapping uplinks, with the IT Partner's tickets and the custody log of every pulled drive. `src/scorecard/telemetry_storage.py` checks it against itself and the other records (928,339 of 928,339 cases) and raises four findings, each a case where records do not reconcile: a ticket naming the wrong bay, a ticket resolved before the rebuild finished, a pulled drive with no custody handover, and a flapping uplink whose ticket says there was no customer impact. 4 of 4 planted, 0 false positives.
- **Storage spares shelf** (`/telemetry/#storage-spares`). The storage drives and the storage fabric's optics sit on a shelf in each hall's storage row with their own ledger. The IT Partner SLA sets a minimum of 4 of each per hall, and KM-06 and KM-07 are measured on the weekly counts: 15 of 16 counts at or above minimum in the sample month (Hall A's drive shelf counted 2 after four drive swaps in the first week), 16 of 16 counts matching the ledger. Every part a storage ticket used is issued from its hall's shelf, and the asset register's shelf matches the shelf ledger at every daily cut.
- **Fire protection** (`/telemetry/#fire`, screenshot below). The Landlord's fire alarm panel (FACP-1), pre-action sprinkler zones, and clean agent systems are events, not a telemetry stream: the panel's history log, the Landlord's impairment log, and the impairment notices the Customer received, reconciled under the Interface Agreement's impairment rules (FPI-1 to FPI-6: notice 24 hours ahead, a fire watch past 4 hours, restore within the window or extend with notice, and the panel is the record of restoration). The sample month holds 6 impairments and two findings: an impairment logged restored inside its window while the panel shows the control valve closed until the next morning (FLS-1), and a control valve closed for over two hours with nothing on the log (FLS-2). Site health shows what is out of service at the hour shown, beside the redundancy states, and each impairment is an IMP record in the Incident Portal.

![Fire protection: impairments reconciled against the fire panel's history log](docs/images/fire-protection.png)

## Live

![Live: the site on generators a minute after the Sep 24 utility trip, with the UPS ride-through in minutes and seconds](docs/images/live.png)

One page for the whole site now, minute by minute, on a simulated live feed: the sample month runs on your clock, re-dated to today in whole days, the same feed as the Alarm Board's Live Events board, so both show the same minute. Pause, a faster replay, and jumps to the Sep 24 utility trip and the rack A07 outage leave the live feed; *Live now* returns to it, and a link with a minute (`/live/#35836`) opens paused there.

- **Power.** Where the power comes from (on utility, one main, or on generators), each 13.8 kV main's voltage, current, kW, power factor, frequency, and breaker with its last hour, every UPS's load, output source, runtime, and charge, every generator's state, bus breaker, output, and fuel, and the busway's most loaded run and warmest enclosure this hour.
- **UPS ride-through if the utility failed now**, in minutes and seconds: the shortest runtime among the UPSs carrying load, for the IT load, the cooling (mechanical UPSs), and each hall, with the UPS that sets it, against the 12 seconds the generators took on Sep 24 (NFPA 110 Type 10's 10 s shown as a design reference). Around 9:20 to 9:50 for the IT load at the trip, so a margin of over 9 minutes.
- **A tile per device family** (GPUs with a map of every rack, CDUs, Power, Network East-West and North-South, Mechanical, Management network, Storage, Fire protection, Security) with its state and the conditions behind it now, each linking into its Telemetry page at the same minute; the redundancy of all 28 systems at this minute; and the alarms active and trouble tickets open now.
- Every Telemetry family page gets a **live strip** at the top: that family's state and conditions now, on the same clock, with a link to the Live page.
- **Ready for a real feed.** Given `?feed=now.json`, the page shows the site now from the file the read-only collector writes every poll, instead of the clock, with a red banner when the file is older than its staleness limit and a Feeds table of every device and whether it answers. The contract is [`docs/live/NOW_SCHEMA.md`](docs/live/NOW_SCHEMA.md) (JSON Schema). The demo's [feed replays the minute after the Sep 24 trip](https://jasonmossotti.github.io/dco-vendor-scorecard/live/?feed=data/now_sample.json), and a test proves it reads exactly as the clock shows that minute.

It generates nothing and judges nothing. States are Site health's, each condition held for the minutes it lasts: one read from a recorded state change (a breaker, a UPS on bypass, a pump, a fan, a switch, a storage node) holds for its exact minutes, one read from an hourly row for its whole hour. The worst minute of every hour equals Site health's state for that hour, for every family and every redundancy group (14,784 of 14,784 family-hours and 18,816 of 18,816 group-hours on the sample), and the day files carry the published utility and ride-through minutes unchanged. `scripts/render_live.py`, `src/scorecard/live_status.py`, `config/live.yaml`.

## Deployments

![Deployments: the Hall B GB300 rollout with gate status and record checks](docs/images/deployments.png)

**What it shows.** The Hall B rollout of 32 GB300 NVL72 racks as a tree of gates and steps: G0 design and approvals, G1 hall readiness (commissioning levels L2 to L5), G2 the rack waves (milestones M1 to M7 per rack, plus the Landlord's tap-off energization under Interface Agreement HO-4), and G3 closeout. Each step has its procedure, acceptance criteria, records, sign-off chain by role, and inspections, including the Williamson County Fire Marshal's permits and finals. The calculation sheet checks power, cooling, floor loading, and cabling against the site model, and shows why the 132 kW rack power limit is a required setting at the reported 155 kW peak. Both partners' Jira projects become 275 deployment work orders. A work order is complete only when it is done, every role has signed, and every required inspection has passed. Four records in the sample do not reconcile. One is the Landlord energizing rack B02's tap-off 2.5 hours before the IT Partner's leak test.

**How it works.**
- Standard work is configuration (`config/deployments.yaml`): gates, steps, sign-off roles, and the authority profile. The county is the default and a city is one line away. To use the tab on a real deployment, replace the YAML and point the importer at a real Jira export. The engine and the page do not change.
- `src/scorecard/jira_import.py` reads a Jira Cloud search export (JSON pages from `/rest/api/3/search/jql`) or a CSV export. It uses a field map (`config/jira_fields.yaml`) because custom field ids differ from site to site. It never writes to Jira and never reads assignees.
- The synthetic record (`src/scorecard/synthetic/deployments.py`) uses its own random stream. The IT Partner's rack milestones in Jira are the same self-report the scorecard measures (CSL-09), to the second.
- Four record checks (`deployments.checks`) read only the work orders:
  - done without every sign-off after 7 days;
  - done without a passed inspection;
  - signed before the work was done;
  - done before the step it depends on.
- Each weekly pack carries a deployment line that reconciles with the tab.
- Scored on 60 generated programs with the planted records moved each time: 240 of 240 found (60 per check). There were 0 false positives against pending signatures, failed-then-passed inspections, and tap-offs energized minutes after their leak test.

**Hall C readiness** (`#hallc`). The tab also carries the next hall: Hall C, the 800 VDC pilot, from the Landlord's commissioning to the Customer's first compute.

![Hall C readiness: the first-compute forecast, its critical path, and commissioning by system and level](docs/images/hall-c-readiness.png)

- Commissioning levels L1 to L5 for 13 systems from the site model (MVSSTs, energy storage, 800 VDC busway, CDUs, CRAHs, VESDA, leak detection, monitoring points) plus the hall-wide integrated test. Each script shows its runs, its signatures in order, and its issues log entries by category.
- The Customer's own readiness gates: R0 commissioning accepted, R1 spares and logistics, R2 security and access, R3 people and process, R4 first compute.
- A first-compute forecast with its critical path. In the sample, the energy storage factory test slipped with the vendor, and the forecast runs one day past the committed date.
- Four record checks: a level passed with a Category 1 issue open, a signature before the test ran, a level passed before the level below it, and an initial-spares claim the receipts do not support. 4 of 4 planted found in the sample, and 240 of 240 on 60 generated programs with 0 false positives (`config/readiness.yaml`, `src/scorecard/readiness.py`).

## Agreements: SLAs as code

![The Interface Agreement rendered with its contents](docs/images/agreements.png)

**What it shows.** The four contracts behind the site, with contents and print to PDF: the [IT Partner SLA](docs/sla/IT_PARTNER_SLA.md), the [Landlord SLA](docs/sla/LANDLORD_SLA.md), the [Security SLA](docs/sla/SECURITY_SLA.md), and the [Interface Agreement](docs/sla/INTERFACE_AGREEMENT.md) that joins them (demarcation points, one break-fix ownership matrix with exactly one Accountable party per component, fault attribution, joint incident command, handoffs, change coordination, Customer data access, and change-aware alarm notification).

**How it works.** The contracts are YAML, and the documents, the generator, the engines, the scorecards, and the glossary all read the same files, so the text and the scoring cannot drift apart. Shared terms live in `sla/common.yaml`; each partner file (`it_partner.yaml`, `ot_partner.yaml`) extends them, and a key set in both is an error, so a partner contract can add terms but never override a common one. `scripts/render_sla.py` validates the YAML and renders the Markdown; `scripts/render_agreements.py` renders the pages. Highlights of the design:

- **Telemetry of Record:** repair clocks start at the first machine-detected fault, not when a ticket is opened.
- **"Fixed" means validated:** clocks stop only when the component passes its return-to-service checks (diagnostics, NVLink health, leak hold, burn-in).
- **Ticket handling rules:** a refault within 60 minutes voids the restore; a refault within the stability window reopens the ticket; opening a new ticket to restart the clock is a record-integrity finding.
- **Rule cards per fault class** (GPU, NVLink switch, link, PSU, power shelf, CDU, leak) define the detection signal, T0, evidence, validation, clock stop, and stability window, so partner and Customer measure identically.
- **Capacity accounting** in capacity-weighted GPU-hours, with a worst-rack floor so a good fleet average cannot hide one failing rack.
- **Record Integrity** is a service level: credits apply when partner records do not reconcile with telemetry.
- **EHS for every partner** (OSHA 1910/1926/1904, NFPA 70E-2027, 70B, 855, 110, 72, 51B): 12 site safety rules and three violation classes; EHS credits apply only to independently confirmed violations and are never based on reported injuries or near misses.
- **Fault attribution** walks each rack's power and cooling paths in the site model to decide which side of the demarcation an outage started on (FA-1), and starts the other partner's clock only at the handoff (FA-3).

**Ownership trainer.** A scenario quiz at [`/agreements/ownership-trainer/`](https://jasonmossotti.github.io/dco-vendor-scorecard/agreements/ownership-trainer/), one scenario per row of the Interface Agreement's break-fix ownership matrix (30). An example is coolant dripping from a quick-disconnect on rack A06's manifold: who is Responsible, who is Accountable, and who has to alert the Customer how fast? After each answer it shows the RACI row, the demarcation boundary, the priority criterion quoted from the owning party's SLA, the notification rule (NT-1 within 5 minutes for a P1, NT-2 within 15 for a P2), the attribution rules and handoffs that apply, and the sample month's records where that row applied, linked to the Incident Portal. It has a Quick 10 mode and an every-row mode. `config/ownership_trainer.yaml` holds only what a technician would see; every answer is read from `sla/interface_agreement.yaml` (`src/scorecard/trainer.py`), and tests check that every sample record belongs to a row and every priority criterion exists in the contract, so the quiz cannot drift from the contract. The score stays in the page; nothing is stored.

<img src="docs/images/ownership-trainer.png" alt="Ownership trainer: who is Responsible, who is Accountable, and who must alert the Customer how fast" width="860">

## Glossary and code popups

![Glossary, A to Z](docs/images/glossary.png)

**What it shows.** Every acronym, contract code, and record ID the site uses (744 entries), A to Z or by type, with search. On every page each code has a dotted underline; clicking it opens a small card with its meaning and a link to the clause that defines it, without leaving the page. The Scorecards app has a "Look up a code" panel.

**How it works.** Contract meanings are quoted from the same YAML the scorecards are scored against (`config/glossary.yaml` points at contract paths rather than retyping them); acronyms and record families (format and an example) are written once. `scripts/render_glossary.py` scans the text of every page, contract, review, and pack for code-shaped tokens, and its `--check` mode fails CI if any of them has no meaning in the glossary. The popup script is one shared partial (`templates/partials/glossary_popup.html`).

## Devices, location pins, and detail sheets

![Device directory: leaf-a07-r1 with its connections and its place on the floor plan](docs/images/devices.png)

**What it shows.** All 3,083 named devices at the site (racks and the compute trays, NVLink switch trays, and power shelves inside them; InfiniBand leaf switches and their ports; storage nodes and the storage fabric's leaves and spines; management switches, aggregation switches, and console servers; busways, tap-offs, UPSs, substations, MV switchgear, generators, CDUs, thermal walls, CRAHs, chillers, pumps, VESDA, leak detection, the fire alarm panel, pre-action zones, and clean agent systems; guard posts, gates, cameras, and video recorders), each with a description, what it connects to, and where it is on the drawings. Device names on every page are underlined like codes: clicking one opens a card with its connections, each of which opens its own card.

<img src="docs/images/device-popup.png" alt="Device card for tap-off TO-A07-A on the alarm board" width="860">

Fields that name a rack, room, or device carry a red **location pin** that opens the site drawing with the item outlined and an arrow. A pin on an alarm that names a part (pump 2, PSU 5 in power shelf 1, fan 6, a compressor, leak circuit 8, leaf port 18) opens the **equipment detail sheet** first with that part outlined.

<img src="docs/images/location-pin.png" alt="Location pin: rack A07 outlined on the Hall A floor plan" width="640">

**How it works.**
- `src/scorecard/devices.py` builds the directory from the site model, the rack inventory, and the generator's own cabling rule (imported, not retyped): leaf-aNN serves racks 2N-1 and 2N, so "leaf-a07-r1 port 18" is cabled to rack A13 tray 18, NIC mlx5_1. Tests check every cable against the telemetry's own port records (77,728 of 77,728 leaf port events across the robustness months).
- **Security drawings.** Sheet A-002 (security site plan) shows the whole property the Security Partner guards: the fence and its gates, the guard house, the Landlord's yards behind their own fences, the utility's substation (outside the patrol), 16 exterior cameras with what each sees, the pole lights, and the exterior tour. Sheet A-102 (building security zones) places every Customer door, post reader, and camera in the security data, the Landlord's readers, and the interior tour checkpoints. Seven zones (Z0 public approach to Z6 spares cage and media room) say who may enter, how, who controls entry, who patrols, and the response target; the Security SLA carries post orders for each of the five posts.

<img src="docs/images/security-site-plan.png" alt="Security site plan, sheet A-002" width="860">

- The drawings are generated SVG (`src/scorecard/site_drawings.py`, `src/scorecard/security_drawings.py`, `src/scorecard/detail_drawings.py`). While drawing, the code records where it put each item, so `docs/site/locations.json` comes from the drawing code itself, never from hand placement.
- **Asset register** (`/devices/#assets`). Every asset by serial (5,867: trays, switch trays, power shelves and their PSUs, switches, storage nodes and drives, facility units, spares), from receipt to install, RMA, and disposal, reconciled every day against the serials the devices answer with, the spares ledger, RMA shipments, the OEM's RMA portal, custody handovers, and destruction and disposal certificates (Interface Agreement section 11, REG-1 to REG-6). 9 agreements, 123,989 of 123,989 cases; three findings where records do not reconcile: a PSU live in a shelf that the register holds in stock, a switch disposed under a certificate that still answers on the management network, and an OEM replacement delivered and never received. Disagreements other checks already found (two unverified swaps, a drive shipped without destruction, a wrong bay, a custody gap) are shown as corroborations and not counted again. Each device page shows what the register holds against what the device answers with. Built by `scripts/generate_assets.py` (own random stream) and `src/scorecard/assets.py`; report `reports/asset_register.md`.

  <img src="docs/images/asset-register.png" alt="Asset register: every asset by serial, and the records that do not reconcile" width="860">
- 12 equipment detail sheets, one per product (GB200 and GB300 NVL72 racks, CDU, thermal wall, free-cooling chiller, Galaxy VX and VL UPSs, busway and tap-off, generator, VESDA, TraceTek, InfiniBand leaf switch), with each part's source or stated assumption in `site/details.yaml`.

## Training: certification register

<img src="docs/images/training-certs.png" alt="Training: the certification register, its findings, and staffing with the qualification rule" width="860">

**What it shows.** **Certifications** (`/training/`): every credential each partner's people must hold, checked against every badge-verified shift and every record that names who did the work (74 people by ID; 1,149 pieces of work: 835 shifts and 314 incidents, work orders, maintenance records, and destruction certificates). The IT Partner holds manufacturer-authorized GB200 and GB300 NVL72 service, liquid cooling, ESD, fiber (FOA CFOT or equivalent), chain of custody, and NVIDIA's NCP-AII for shift leads; the Landlord holds Galaxy UPS, CHx2000 CDU, C175-16 and EMCP 4.4, chiller, and smoke detection training and EPA 608; every Security Partner guard is a Texas DPS Level III commissioned officer with SA (handgun) and STG (shotgun) proficiency requalified every 12 months, an MMPI on file, and CPR/AED/first aid. The EHS courses come from the Safety view's training records. Six findings: a shift lead working with no NCP-AII on file, a Landlord engineer on CDU work after the CDU training lapsed, a technician whose ESD training lapsed mid-month, a guard on armed posts after the SA requalification lapsed (the guard file still says current), the IT Partner's monthly report leaving out the ESD lapse, and the EHS check's NFPA 70E lapse, shown as corroborated by its SAF finding rather than counted twice.

Beside them, each staffing service level recalculated with the contracts' rule that only qualified hours count (CSL-10, OT-CSL-09, SEC-CSL-01); the published scorecards and credits do not change. **KM-15** (Training and Certification Currency) on the IT scorecard, "not measured" before, is now read from the register. **Register** lists every person with each credential's dates and the work it covered; **Renewals** drafts each partner's notice at 90, 60, and 30 days before expiry (never sent) and checks the forward schedule for enough qualified people; **Requirements** shows what each role and each kind of work needs and why.

**How it works.** `src/scorecard/certifications.py` reads `config/certifications.yaml` (what each role and kind of work needs: an incident by category and the rack's model, a work order by fault class, a maintenance record by system, a post shift, a destruction certificate), takes shifts by the same badge rules as the staffing service levels, and compares the register (`data/certs/`, own random stream, `scripts/generate_certs.py`, plus `data/ehs/training.csv`) with the work at its own time. Four record problems are planted; `python scripts/render_certs.py --robustness 60 --jobs 4` scores 60 generated months. Ticket numbers in a finding show it in the Incident Portal. Report: [`reports/certifications.md`](reports/certifications.md).

**Training portal.** The same tab teaches the site. **Courses** (25, one per kind of equipment: the GB200 and GB300 racks, liquid cooling, the InfiniBand fabric, fiber, management network, storage, spares, the CDUs, thermal walls, CRAHs, chillers, pumps, UPSs, busway, medium voltage, the Hall C pilot, generators, fire protection, VESDA, leak detection, and the security systems and posts) say where the equipment is (every device and drawing linked), how it fails in general and how it failed here (the sample's own records), who owns what, the credentials the work needs, and public manufacturer and standards references. **Job guides** (29) cover every alarm signal on the alarm board and the door alarms: what it means, the first 15 minutes, safety and permits, the steps, the return-to-service checks, and the emergency procedure it escalates to. **PM guides** (13) give each kind of planned work its frequency, steps, acceptance, and what the record must show, with its permits, credentials, and the scheduled jobs ahead. **Quizzes** for site orientation and each partner mix questions computed from the site data with written ones; they are scored in the browser and nothing is recorded. The alarm board, the Incident Portal, the device cards, and the drawing cards link to the matching guide or course. The content is in `config/training/`; `src/scorecard/training_portal.py` computes the site facts and checks that every alarm, device, record, and scheduled job lands on exactly one guide or course. 133 references, each opened by hand and dated; `python scripts/check_training_links.py` opens them again.

## The site

Site AUS-1 is a fictional AI data center in Central Texas built from real, interoperable equipment: Schneider Electric Galaxy UPS and EcoStruxure monitoring, CoolIT CHx2000 CDUs, Vertiv Liebert thermal walls and free-cooling chillers, Caterpillar C175-16 generators, VESDA aspirating smoke detection, TraceTek leak detection, NVIDIA Quantum-2 InfiniBand, and an Eaton MVSST feeding an 800 VDC pilot hall. Hall A is in production (32 x GB200 NVL72), Hall B in deployment (32 x GB300 NVL72), and Hall C planned as the 800 VDC pilot.

The site is code too. [`site/site.yaml`](site/site.yaml) lists every product with its rating, management interfaces, and source documentation; `src/scorecard/site_model.py` expands it into named equipment, traces each rack's power and cooling paths, and runs 25 capacity checks (UPS 4-make-3, CDU N+1, generators N+1, chillers at a 43 °C design day). The site refuses to load if any check fails, and the drawing set is generated from the same file ([`docs/site/SITE.md`](docs/site/SITE.md)).

![Hall A floor plan](docs/site/A-201_hall_a_plan.svg)

## The data and the engines

**Two views of the same month.** `scripts/generate_data.py` simulates the site for four weeks and writes what the **equipment and Customer systems** recorded (GPU XID events, BMC inventory and alarms, fabric events, CDU, UPS, busway, generator, BMS, leak and VESDA telemetry, scheduler states, validation checks, badge access) and what the **partners** reported (tickets, work orders, maintenance records, rosters, spares ledger, deployment milestones, weekly self-reports). It then plants realistic discrepancies, such as a ticket claiming a part swap the BMC inventory never saw, a technician "on site" before badging into the hall, or a generator test recorded as "Pass at 40% load" while the controller shows it ran unloaded, and writes an answer key. Every file is described in [`docs/DATA_MODEL.md`](docs/DATA_MODEL.md).

**One engine per partner.** `scripts/run_engine.py` (IT Partner, `src/scorecard/engine/`), `scripts/run_landlord.py` (Landlord, `src/scorecard/engine/landlord.py`), and `scripts/run_security.py` (Security Partner, `src/scorecard/engine/security.py`) read the data (the first two through a connector layer, `src/scorecard/connectors.py`, one interface per source), rebuild every incident from telemetry alone using the contract's ticket handling rules, and report each place the partner's records do not reconcile, with the exact evidence, an S1 to S4 severity, and the corrective action the SLA defines. **The engines cannot read the answer key:** the connector blocks it, and for each engine a test deletes the answer key and confirms the findings do not change. Reports: [IT scorecard](reports/scorecard.md), [IT discrepancies](reports/discrepancy_report.md), [Landlord scorecard](reports/landlord_scorecard.md), [Landlord discrepancies](reports/landlord_discrepancy_report.md), [Security scorecard](reports/security_scorecard.md), [Security discrepancies](reports/security_discrepancy_report.md), [attribution](reports/attribution_report.md), [site summary](reports/site_summary.md).

A finding means the records do not reconcile, not that someone lied. It starts a review.

## Measuring on months the code never saw

Every detector is scored on freshly generated months it was not tuned on, with the planted cases moved each time:

| Check | Sample month | 60 generated months |
|---|---|---|
| IT Partner discrepancy engine | 17 of 17 | 1,020 of 1,020, 0 false positives |
| Landlord engine | 8 of 8 | 480 of 480, 0 false positives |
| Security Partner engine | 4 of 4 | 240 of 240 (60 per plant), 0 false positives |
| Facility evidence | | 60 of 60 |
| Failure patterns | 3 found, 0 other flags | optic lot 60/60, CDU drift 60/60, reseat 41/60, decoys 0/60 |
| Change-aware alarms | 120 alarms, 11 expected, 4 flags (all MOP-310) | every case 60/60, decoys 0/60 |
| PUE report and free-cooling lockouts | 2 of 2 | 109 of 109 (report errors 49/49, cause named 49/49; lockouts 60/60), 0 false positives |
| GPU health checks | 7 of 7 | 548 of 548, 0 false positives (decoys: 1,942 stable remaps, 120 error bursts, 1,159 brief slowdowns) |
| GPU telemetry agreement with the records | 60,257 of 60,257 cases | 8,520,414 of 8,520,414 cases on 60 generated months |
| CDU telemetry agreement with the records | 664,024 of 664,024 cases | 39,841,812 of 39,841,812 cases on 60 generated months |
| Power telemetry agreement with the records | 140,299 of 140,299 cases | 8,404,698 of 8,404,698 cases on 60 generated months |
| Network telemetry agreement with the records | 33,917 of 33,917 cases | 2,033,293 of 2,033,293 cases on 60 generated months |
| Mechanical telemetry agreement with the records | 16,035 of 16,035 cases | 962,055 of 962,055 cases on 60 generated months |
| Management network telemetry | 4 of 4 planted, 132,944 of 132,944 cases | 240 of 240, 0 false positives; 7,977,564 of 7,977,564 cases |
| Storage and storage fabric telemetry | 4 of 4 planted, 928,339 of 928,339 cases | 240 of 240, 0 false positives; 55,697,867 of 55,697,867 cases |
| Site health agreement with each section's hourly figures | 162,730 of 162,730 cases | 9,762,844 of 9,762,844 cases on 60 generated months |
| Utility mains and ride-through agreement with the records | 496,451 of 496,451 cases | 29,785,596 of 29,785,596 cases on 60 generated months |
| Live page equals Site health hour by hour | 48,720 of 48,720 cases | 2,923,200 of 2,923,200 |
| Change calendar | 4 of 4 planted (forward schedule), 72 of 72 cases agree or are explained | 240 of 240 on 60 forward schedules, 0 false positives |
| EHS record checks | 4 of 4 planted, 1 of 1 as found, 135 of 135 cases agree or are explained | 240 of 240 planted, 60 of 60 as found, 0 false positives |
| Certification register | 5 of 5 planted, 1 of 1 as found, 1,152 of 1,152 cases agree or are explained | 300 of 300 planted, 60 of 60 as found, 0 false positives; 69,318 of 69,318 cases |
| PM coverage | 3 of 3 planted, 3 of 3 as found, 152 of 152 cases | 177 of 177 planted, 208 of 208 as found, 0 false positives (60 forward schedules and opening registers) |
| Quality audit | 4 of 4 planted, 0 false positives | 230 of 230 planted, 0 false positives; every agreement holds |
| Daily standup reconciles with the weekly packs | every week's days equal its pack | 240 of 240 weeks reconcile; top-three rule 1,680 of 1,680 days |
| Quarterly review | September's column equals each published scorecard | 20 of 20 generated quarters hold every rule |
| Engineer notes reconcile with their records | 152 of 152 records | 9,777 of 9,777 |
| Availability reconciliations | bridge closes, IT Partner = CSL-01, stages add up | 60/60 each; 0 scheduler GPU-hours unexplained |
| Deployment record checks | 4 of 4 | 240 of 240 (60 per check), 0 false positives (decoys: 88 pending signatures, 97 retested inspections, 60 tight energizations) |
| Hall C readiness record checks | 4 of 4 | 240 of 240, 0 false positives |
| Related-record suggestions | 20 of 20 links recovered, 0 of 732 decoys, 11 pairs suggested | 604 of 604 links, 0 of 45,580 decoys (same place far apart, same time other hall, same fault only), 21.4 pairs a month |
| Fire protection impairments | 2 of 2, 40 of 40 cases | 120 of 120, 0 false positives; every agreement holds |
| Asset register | 3 of 3, 123,989 of 123,989 cases | 180 of 180, 0 false positives; every agreement holds (installed 7,212,525 of 7,212,525) |
| Predictive maintenance (planted wear-outs warned in time) | optics 69 of 69, GPU memory 36 of 36, filter 1 of 1, pump 1 of 1; 0 false alarms | optics 3,723 of 3,723 (1 through the far end), GPU memory 2,208 of 2,208, filter 60 of 60, pump 60 of 60; 0 false alarms |
| Detail-sheet parts and device names | | parts 7,926/7,926, names 13,076/13,076, leaf port events 77,728/77,728 |

```bash
python scripts/run_engine.py --robustness 60
python scripts/run_landlord.py --robustness 60
python scripts/run_security.py --robustness 60
python scripts/check_facility_data.py
python scripts/render_patterns.py --robustness 60
python scripts/render_alarms.py --robustness 60
python scripts/render_energy.py --robustness 60
python scripts/render_gpu_health.py --robustness 60
python scripts/render_telemetry.py --robustness 60 --jobs 3 --resume build/robustness/telemetry   # about two hours
python scripts/render_tickets.py --robustness 60
python scripts/render_deployments.py --robustness 60
python scripts/render_availability.py --robustness 60
python scripts/render_assets.py --robustness 60 --jobs 4
python scripts/render_fire.py --robustness 60 --jobs 4
python scripts/render_predict.py --robustness 60
python scripts/render_audit.py --robustness 60 --jobs 4
python scripts/render_calendar.py --robustness 60
python scripts/render_ehs.py --robustness 60 --jobs 4
python scripts/render_standup.py --robustness 60 --jobs 4
python scripts/render_qbr.py --robustness 20 --jobs 4
python scripts/render_certs.py --robustness 60 --jobs 4
python scripts/generate_engineer_notes.py --robustness 60 --jobs 4
python scripts/render_pm.py --robustness 60
```

## Toward live data: the read-only collector

`scripts/collect.py` reads real facility equipment and writes the same files the synthetic generator writes, so the engines, scorecards, and pages run on live data without changes.

- **Four protocols:** Redfish (CDUs, DMTF `ThermalEquipment`), Modbus TCP (generator controllers, busway monitors, leak controllers, the utility mains' meters), SNMPv3 with authentication and AES privacy (UPS management cards, with battery runtime and charge), and BACnet/IP (BMS points, with overrides read from the priority array).
- **The Live page's feed:** `scripts/collect.py --now` also writes `now.json` every poll (`src/scorecard/live/now.py`): the mains, every UPS, the ride-through, the generators, the conditions it can see, and which devices answer. A test runs the collector against the simulators, checks the file against the schema, and renders it on the Live page.
- **Read-only by construction:** only Redfish GET and Modbus read requests (function codes 3 and 4). A test scans the collector's code and fails on any write-capable call, and the simulators record every request to prove it.
- **Tested against device simulators** in CI (a Redfish server, pymodbus, a pysnmp SNMPv3 agent, a bacpypes3 BACnet device), including end-to-end runs of a CDU pump failure and a BMS override into the unchanged Landlord engine. [`docs/LIVE_READINESS.md`](docs/LIVE_READINESS.md) lists what is proven and what a real deployment still needs.
- Credentials stay in named environment variables, and a device that stops answering becomes a measured feed gap, not a silent one.

## Tests and deployment

- **911 tests** (pytest) run on every push. They cover the contracts, the site model's capacity checks, the generators and every data layer, the three engines, the scorecards, every telemetry section's agreement with the records, the Python app (against `tests/fake_streamlit.py`), and the written reviews, notes, and briefs held to the facts. The pages (Scorecards, PIR, weekly, Telemetry, Availability, and others) are exercised in a real DOM with jsdom (`tests/js/`).
- **Generated files are checked, not trusted:** CI runs each renderer with `--check` (contracts, drawings, reports, reviews, packs, patterns, alarms, telemetry, glossary), and the tests fail if any committed copy is stale.
- **Deploy:** the "Deploy demo to GitHub Pages" workflow runs the tests, generates a fresh "latest 4 weeks" dataset, builds the static site with `scripts/build_site.py`, and publishes it. It also runs every Monday at 06:00 UTC so that dataset stays current.
- To host on AWS instead (S3, EC2, or a production-shaped architecture), see [`docs/DEPLOY_AWS.md`](docs/DEPLOY_AWS.md).

## Run it locally

```bash
pip install -r requirements-live.txt     # everything, including the live collector's tests
python scripts/render_sla.py && python scripts/render_site.py && python scripts/generate_data.py \
  && python scripts/run_engine.py && python scripts/build_scorecard.py && python scripts/run_landlord.py \
  && python scripts/generate_security.py && python scripts/run_security.py \
  && python scripts/generate_incident_comms.py && python scripts/render_pir.py && python scripts/render_emergency.py && python scripts/render_weekly.py \
  && python scripts/generate_history.py && python scripts/generate_predict.py && python scripts/render_patterns.py \
  && python scripts/generate_changes.py && python scripts/render_alarms.py \
  && python scripts/generate_gpu_health.py && python scripts/render_gpu_health.py \
  && python scripts/generate_telemetry.py && python scripts/generate_energy.py && python scripts/render_energy.py \
  && python scripts/generate_ehs.py && python scripts/render_weekly.py && python scripts/generate_fire.py && python scripts/render_fire.py && python scripts/render_glossary.py \
  && python scripts/generate_deployments.py && python scripts/generate_readiness.py && python scripts/render_deployments.py && python scripts/render_telemetry.py \
  && python scripts/render_availability.py && python scripts/generate_assets.py && python scripts/render_assets.py && python scripts/render_predict.py && python scripts/render_live.py \
  && python scripts/generate_audit.py && python scripts/render_audit.py \
  && python scripts/generate_calendar.py && python scripts/render_calendar.py && python scripts/render_ehs.py && python scripts/render_standup.py \
  && python scripts/generate_quarter.py && python scripts/render_qbr.py && python scripts/generate_certs.py && python scripts/render_certs.py && python scripts/generate_engineer_notes.py \
  && python scripts/generate_pm.py && python scripts/render_pm.py
pytest -q                                   # the full suite takes a while; pytest -q tests/test_hub.py runs one file
python scripts/build_site.py --out _site    # the whole site; serve it with: python -m http.server -d _site
streamlit run app/streamlit_app.py          # the "Try another month" app on its own
```

## Project layout

<details>
<summary>Every file that matters, and what it does</summary>

```
sla/common.yaml                  Terms shared by every partner SLA (add-only merge)
sla/it_partner.yaml              IT Partner SLA: service levels, credits, finding types
sla/ot_partner.yaml              Landlord SLA: power, cooling, maintenance, response, credits against rent
sla/security_partner.yaml        Security SLA: guard posts, door alarms, visitors, cameras, leavers, media destruction
sla/interface_agreement.yaml     Demarcation, ownership matrix, fault attribution, joint operations, data access, alarm notification
site/site.yaml                   Single source of truth for the site: equipment, topology, monitoring
site/details.yaml                Equipment detail sheets: parts, sources, and alarm-text mappings
src/scorecard/site_model.py      Site expansion, power and cooling paths, capacity checks
src/scorecard/site_drawings.py   Site drawing set (SVG) generated from the site model
src/scorecard/security_drawings.py Security site plan and building security zones (SVG)
src/scorecard/detail_drawings.py Equipment detail sheets (SVG)
src/scorecard/locations.py       Where each item is drawn (docs/site/locations.json) for location pins
src/scorecard/devices.py         Device directory: every named device and its connections (docs/site/devices.json)
config/training/                 Training portal content: courses, alarm job guides, PM guides, quizzes, public references
src/scorecard/training_portal.py Training portal: site facts for each course and guide, quiz questions from the data, checks
config/synthetic.yaml            Generator settings: fault rates, partner behavior, planted discrepancies
src/scorecard/synthetic/         Synthetic site data generator (sample, history, change, and security layers)
src/scorecard/sla_model.py       Load, validate, credit math, severity classification
src/scorecard/measurement.py     Ticket handling rules as the reference implementation
src/scorecard/connectors.py      Data access layer (one interface per source; answer key blocked)
src/scorecard/engine/            IT Partner discrepancy engine; landlord.py: Landlord engine and attribution; security.py: Security Partner engine
src/scorecard/kpi.py             Service level measurement from telemetry, for any period
src/scorecard/builder.py         Scorecard: SLA results, reported vs. measured, credits, severity log, CAPs
src/scorecard/pir.py             Post-incident review facts and timeline (also used by the Incident Portal)
src/scorecard/command.py         Incident Commander runbook and its replay against an incident
src/scorecard/emergency.py       Emergency procedures, the decision tree, call lists, and the sample's P1 events
src/scorecard/weekly.py          Weekly operations review facts, as of each week's end
src/scorecard/scorecards_page.py Prebuilt Scorecards page data (three engines on each shipped dataset) and service credits
src/scorecard/availability.py    Availability rollup: scheduler, GPU-hours lost by owner, the bridge, repair stages, spares
src/scorecard/telemetry*.py      Telemetry checks per section (GPU, CDU, power, utility, network, mechanical, management, storage)
src/scorecard/site_health.py     Site health: redundancy against the design at any hour
src/scorecard/live_status.py     Live: the whole site minute by minute, reconciled with Site health
src/scorecard/fire.py            Fire protection impairments reconciled against the fire panel
src/scorecard/audit.py           Monthly quality audit: the random sample, the walk-down, and the records check
src/scorecard/qbr.py             Quarterly business review: three months per partner, the multi-month rules, proposals
src/scorecard/standup.py         Daily standup: one page per day, reconciled with the weekly packs
src/scorecard/change_calendar.py Maintenance and change calendar: every booked job checked against the redundancy groups
src/scorecard/ehs.py             Safety (EHS): the monthly report, permits, and record checks
src/scorecard/pm_coverage.py     PM coverage: every Landlord device's last and next PM against the forward schedule
src/scorecard/certifications.py  Certification register checked against shifts and work records
src/scorecard/engineer_notes.py  Engineer notes on every Incident Portal record, held to the record's facts
src/scorecard/predict/           Predictive maintenance detectors (optics, GPU memory, CDU filter, CDU pumps)
src/scorecard/assets.py          Asset register reconciled against the devices, ledger, RMA, custody, and certificates
src/scorecard/readiness.py       Hall C readiness: commissioning, readiness gates, forecast, record checks
src/scorecard/relations.py       Related-record suggestions, scored and explained
src/scorecard/trainer.py         Ownership trainer answers, read from the Interface Agreement
src/scorecard/patterns.py        Failure pattern statistics, evidence for a cause, owner from the RACI
src/scorecard/alarms.py          Change-aware alarms: one feed, classified against declared changes
src/scorecard/energy.py         PUE and partial PUE from the meters; report and free-cooling checks
src/scorecard/gpu_health.py     GPU health checks: early warning, remap pending at return to service, thermal walk
src/scorecard/deployments.py     Deployment program: steps, calculation sheet, work orders, gate status, record checks
src/scorecard/jira_import.py     Read-only importer for the partners' Jira exports (JSON or CSV, through a field map)
src/scorecard/tickets.py         Incident Portal records with timelines and measurements
src/scorecard/glossary.py        Code meanings, lookup, and tokenizer used by render_glossary.py
src/scorecard/sitenav.py         The tab bar on every page and ticket-number links
src/scorecard/live/              Read-only collector, protocol adapters, dataset writer
app/streamlit_app.py             "Try another month" app (Streamlit; runs in the browser via stlite)
pir/reviews/*.yaml               Written part of each post-incident review
weekly/notes/*.yaml              Written part of a weekly review (decisions, asks, commentary)
weekly/brief/*.yaml              Written part of each week's leadership brief (risks, decisions needed, asks)
qbr/notes/*.yaml                 Written part of the quarterly review (notes on each proposal)
config/ownership_trainer.yaml    Ownership trainer scenarios (what a technician sees; answers come from the agreement)
patterns/lessons.yaml            Written part of the pattern review (root causes, lessons, actions)
config/change_alarms.yaml        Alarm map, change-type catalog, robustness plants
config/energy.yaml               Weather, chiller plant, and meter model for the energy layer; PUE check thresholds
config/gpu_health.yaml           GPU health layer: watches per XID, thresholds, plants
config/glossary.yaml             Code meanings: contract paths, acronyms, record families
config/deployments.yaml          Deployment standard work: gates, steps, sign-off roles, inspections, authority profiles
config/pm_program.yaml           PM program: tasks, intervals, grace, and the devices each covers
config/security.yaml             Security layer: guards, doors, cameras, tours, visitors, leavers, media
config/deployments_data.yaml     Synthetic deployment record settings and planted records
config/jira_fields.yaml          Jira field map: project keys, custom field ids, CSV headers, status categories
scripts/render_*.py              One renderer per page or document (sla, site, hub, scorecards, availability, pir, weekly, patterns, alarms, energy, gpu_health, telemetry, live, fire, assets, predict, audit, qbr, calendar, ehs, standup, pm, ops, certs, training, emergency, deployments, tickets, glossary, agreements, devices)
scripts/generate_*.py            Synthetic data: sample, security, history, change layer, incident comms, energy meters, GPU health, telemetry, deployment record, readiness, assets, fire, predict, audit, calendar, EHS, quarter, certs, engineer notes, PM opening register
scripts/run_engine.py            IT Partner engine -> reports/
scripts/run_landlord.py          Landlord engine -> Landlord and attribution reports
scripts/run_security.py          Security Partner engine -> Security reports
scripts/build_scorecard.py       Scorecard -> reports/
scripts/build_site.py            The static GitHub Pages site
scripts/collect.py               Read-only live collector (--now writes the Live page's feed, docs/live/NOW_SCHEMA.md)
docs/                            Generated contracts, drawings, reviews, packs, glossary; guides
data/                            Committed synthetic sample and every layer derived from it (see docs/DATA_MODEL.md)
reports/                         Generated scorecards, findings, and reviews (Markdown and JSON)
tests/                           Pytest suite and jsdom page tests
```

</details>

New to the code? Start with [docs/PROJECT_GUIDE.md](docs/PROJECT_GUIDE.md).

---

Copyright 2026 Jason Mossotti. All rights reserved. Shared for portfolio review only. See [LICENSE](LICENSE).

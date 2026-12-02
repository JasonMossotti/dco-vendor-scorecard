// The PIR page with a Claude draft: the draft view, its checks, the comparison, and starting a review from it.
// Usage: node pir_drafts_page.cjs <page.html> <record>
const { JSDOM, VirtualConsole } = require("jsdom");
const fs = require("fs");
const html = fs.readFileSync(process.argv[2], "utf8");
const ref = process.argv[3];
const ok = (c, m) => { if (!c) { console.log("FAIL:", m); process.exitCode = 1; } else console.log("ok:", m); };
function open(hash) {
  const errors = [];
  const dom = new JSDOM(html, { runScripts: "dangerously", url: "https://example.test/pir/" + hash, virtualConsole: new VirtualConsole().on("jsdomError", e => errors.push(String(e))) });
  return { dom, d: dom.window.document, errors };
}

// The draft view
let { dom, d, errors } = open("#draft=" + ref);
const t = () => d.getElementById("doc").textContent;
ok(errors.length === 0, "no script errors on the draft " + errors.join(";"));
ok(d.getElementById("claudebanner") && t().includes("Claude draft, not reviewed"), "the draft says it is not reviewed");
ok(/(\d+) of \1 checks against the facts pass/.test(t()), "every check passes and the count is shown");
ok(d.querySelectorAll(".checks li").length === 11 && !d.querySelector(".checks li.fail"), "each check is listed, none failed");
ok(d.querySelectorAll(".ctag").length >= 8, "drafted sections are tagged Drafted by Claude");
ok(t().includes("Open questions for the review meeting"), "open questions shown");
ok(t().includes("Not signed: this is Claude's draft"), "no sign-off on a draft");
ok(t().includes("Not drafted: what was actually sent"), "communications are left to people");
ok(t().includes("Proposed: "), "repeat rulings are proposals");
ok(t().includes("to be set at review"), "actions have no due date");
ok(d.querySelector("svg") !== null && t().includes("Response against targets"), "the facts are shown as for any review");
ok(d.getElementById("t-example").classList.contains("on") === false, "no tab claims the draft is a review");

// The list
({ dom, d, errors } = open("#reviews"));
ok(errors.length === 0, "no script errors on the list");
ok([...d.querySelectorAll("#results a")].some(a => a.textContent === "Claude draft" && a.getAttribute("href") === "#draft=" + ref), "the list has the Claude draft with its own badge");
ok(d.getElementById("results").textContent.includes("Claude draft, not reviewed"), "its status says not reviewed");

// The comparison
({ dom, d, errors } = open("#compare=" + ref));
ok(errors.length === 0, "no script errors on the comparison " + errors.join(";"));
ok(d.querySelector("table.cmp") && d.querySelector("table.cmp").rows.length >= 15, "side-by-side table has every judgment field");
ok(d.getElementById("doc").textContent.includes("did not see"), "the comparison says the signed review was withheld");

// Start a review from the draft: it lands in the browser form with Claude's text, no due dates, and a note
({ dom, d, errors } = open("#draft=" + ref));
d.getElementById("startclaude").click();
ok(errors.length === 0, "no script errors starting a review " + errors.join(";"));
ok(d.getElementById("t-blank").classList.contains("on") && dom.window.location.hash === "#new=" + ref, "opens the form for this record");
ok(d.getElementById("fromclaude") && d.getElementById("fromclaude").textContent.includes("Started from Claude's draft"), "the form says where it started");
ok(d.querySelector('[data-f="pl.why"]').value.length > 20, "Claude's text is in the form to edit");
ok(d.querySelector('[data-f="actions.0.due"]').value === "" && d.querySelector('[data-f="actions.0.status"]').value === "Not started", "people set due dates and statuses");
d.querySelector('[data-f="pl.why"]').value = "Edited by the review";
d.querySelector('[data-f="pl.why"]').dispatchEvent(new dom.window.Event("input"));
const saved = JSON.parse(dom.window.localStorage.getItem("usm.pir.drafts"))[ref];
ok(saved.a.plain_language.why === "Edited by the review" && saved.from && saved.from.model, "edits save and keep where the draft came from");
let exported = "";
dom.window.download = text => { exported = text; };
d.getElementById("yaml").click();
ok(exported.includes("drafted_by:") && exported.includes("Edited by the review"), "the exported YAML records that Claude drafted it");
ok(!exported.includes("open_questions") && !exported.includes("Proposed"), "the export is a review for people to sign, not the draft");

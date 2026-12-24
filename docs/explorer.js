"use strict";
const byId = id => document.getElementById(id);
const sample = JSON.parse(byId("sample").textContent);
const policies = {
  split: r => r.allows_ai_search && r.blocks_ai_training,
  both: r => r.allows_ai_search === false && r.blocks_ai_training,
  unknown: r => r.allows_ai_search == null || r.blocks_ai_training == null,
  llms: r => r.has_llms_txt,
};
const size = 20;
let offset = 0;
function render() {
  const q = byId("q").value.trim().toLowerCase();
  const sector = byId("sector").value;
  const test = policies[byId("policy").value];
  const matches = sample.filter(r => r.domain.includes(q) &&
    (!sector || sector === r.sector) && (!test || test(r)));
  const end = Math.min(matches.length, offset + size);
  byId("count").textContent = end ? (offset + 1) + "–" + end + " of " + matches.length + " domains" : "No matches. Try a shorter name or reset the filters.";
  byId("prev").disabled = offset === 0;
  byId("next").disabled = end === matches.length;
  const table = byId("results");
  table.replaceChildren();
  for (const r of matches.slice(offset, end)) {
    const row = document.createElement("tr");
    const link = document.createElement("a");
    link.href = r.report_url + "?utm_source=github&utm_medium=referral&utm_campaign=dataset-report";
    link.textContent = r.domain;
    const domainCell = row.appendChild(document.createElement("td"));
    domainCell.appendChild(link);
    const peer = document.createElement("a");
    const target = new URL("https://clawdecade.com/tools/robots-txt-ai-diff/");
    target.search = new URLSearchParams({b:r.domain,utm_source:"github",utm_medium:"referral",utm_campaign:"dataset-peer"});
    target.hash = "diff-workbench-heading";
    peer.href = target.href;
    peer.className = "peer";
    peer.textContent = "Use as peer";
    peer.setAttribute("aria-label","Use as peer: " + r.domain);
    domainCell.appendChild(peer);
    for (const value of [r.sector, r.allows_ai_search, r.blocks_ai_training, r.has_llms_txt]) {
      row.appendChild(document.createElement("td")).textContent =
        typeof value === "string" ? value : value == null ? "Unknown" : value ? "Yes" : "No";
    }
    table.appendChild(row);
  }
}
function filter() { offset = 0; render(); }
const controls = ["q", "sector", "policy"].map(byId);
controls.forEach(control => control.addEventListener("input", filter));
byId("reset").onclick = () => { controls.forEach(c => c.value = ""); filter(); };
byId("prev").onclick = () => { offset -= size; render(); };
byId("next").onclick = () => { offset += size; render(); };
render();

"use strict";
const byId = id => document.getElementById(id);
const sample = JSON.parse(byId("sample").textContent);
const policies = {
  split: r => r.allows_ai_search && r.blocks_ai_training,
  both: r => r.allows_ai_search === false && r.blocks_ai_training,
  unknown: r => r.allows_ai_search == null || r.blocks_ai_training == null,
  llms: r => r.has_llms_txt === true,
  missing: r => r.has_llms_txt === false,
  "allowed-missing": r => r.has_llms_txt === false && r.allows_ai_search === true,
  unmeasured: r => r.has_llms_txt == null,
};
const sectors = new Map([
  ["ai","AI & LLM Platforms"], ["saas","B2B SaaS & Marketing"],
  ["docs","Developer Docs & Cloud Infra"], ["commerce","E-commerce & Marketplaces"],
  ["news","News, Media & Publishing"]
]);
const size = 20;
let filtered = [];
let offset = 0;
function render() {
  const q = byId("q").value.trim().toLowerCase();
  const sector = byId("sector").value;
  const test = policies[byId("policy").value];
  const matches = sample.filter(r => r.domain.includes(q) &&
    (!sector || sector === r.sector) && (!test || test(r)));
  filtered = matches;
  const group = new URLSearchParams();
  if (test) group.set("policy", byId("policy").value);
  for (const [key,name] of sectors) if (sector === name) group.set("sector",key);
  if (byId("share")) {
    byId("share").href = "#" + (group.toString() || "explore");
    byId("exports").hidden = false;
    byId("download").disabled = matches.length === 0;
    byId("download").textContent = "Download CSV (" + matches.length + ")";
  }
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
byId("reset").onclick = () => {
  controls.forEach(c => c.value = "");
  if (typeof location !== "undefined" && location.hash) history.replaceState(null, "", location.pathname + location.search);
  filter();
};
byId("prev").onclick = () => { offset -= size; render(); };
byId("next").onclick = () => { offset += size; render(); };
function loadGroup() {
  const group = new URLSearchParams(location.hash.slice(1));
  const policy = group.get("policy");
  byId("q").value = "";
  byId("policy").value = Object.prototype.hasOwnProperty.call(policies, policy) ? policy : "";
  byId("sector").value = sectors.get(group.get("sector")) || "";
  filter();
  if (location.hash) byId("explore")?.scrollIntoView();
}
function downloadCsv() {
  if (!filtered.length) return;
  const keys = ["domain","sector","allows_ai_search","blocks_ai_training","has_llms_txt","report_url"];
  const quote = value => value == null ? "" : '"' + String(value).replaceAll('"','""') + '"';
  const lines = [keys.join(","), ...filtered.map(row => keys.map(key => quote(row[key])).join(","))];
  const file = URL.createObjectURL(new Blob([lines.join("\r\n")+"\r\n"],{type:"text/csv;charset=utf-8"}));
  const link = document.createElement("a");
  link.href = file;
  link.download = "clawdecade-2026-12-12-" + filtered.length + "-domains.csv";
  link.click();
  setTimeout(() => URL.revokeObjectURL(file), 30000);
}
if (byId("download")) byId("download").onclick = downloadCsv;
if (byId("share")) byId("share").onclick = () => {
  if (byId("share").getAttribute("href") === location.hash) loadGroup();
};
window.addEventListener("hashchange",loadGroup);
loadGroup();

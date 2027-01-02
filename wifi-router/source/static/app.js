"use strict";
// Device names come from the clients (DHCP), so text is always set with
// textContent, never as HTML.

const $ = (id) => document.getElementById(id);
const ICONS = {
  edit: "M3 17.25V21h3.75L17.81 9.94l-3.75-3.75L3 17.25M20.71 7.04a1 1 0 0 0 0-1.41l-2.34-2.34a1 1 0 0 0-1.41 0l-1.83 1.83 3.75 3.75 1.83-1.83z",
  kick: "M16 17v-3H9v-4h7V7l5 5-5 5M14 2a2 2 0 0 1 2 2v2h-2V4H5v16h9v-2h2v2a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h9z",
  block: "M12 2a10 10 0 1 0 0 20 10 10 0 0 0 0-20M4 12a8 8 0 0 1 12.9-6.32L5.68 16.9A7.95 7.95 0 0 1 4 12m8 8a7.95 7.95 0 0 1-4.9-1.68L18.32 7.1A8 8 0 0 1 12 20z",
  unblock: "M12 2a10 10 0 1 0 0 20 10 10 0 0 0 0-20m-2 15-5-5 1.41-1.41L10 14.17l7.59-7.59L19 8l-9 9z",
  forget: "M19 4h-3.5l-1-1h-5l-1 1H5v2h14M6 19a2 2 0 0 0 2 2h8a2 2 0 0 0 2-2V7H6v12z",
};

let state = null;
let filter = "online";
let editing = null;

// Formatting

function duration(seconds) {
  if (seconds == null) return "";
  const d = Math.floor(seconds / 86400), h = Math.floor(seconds % 86400 / 3600), m = Math.floor(seconds % 3600 / 60);
  if (d) return `${d} d ${h} h`;
  if (h) return `${h} h ${m} min`;
  if (m) return `${m} min`;
  return `${Math.floor(seconds)} s`;
}

function ago(timestamp) {
  if (!timestamp || !state) return "never";
  return `${duration(Math.max(0, state.now - timestamp))} ago`;
}

function bytes(n) {
  if (n == null) return "–";
  const units = ["B", "kB", "MB", "GB", "TB"];
  let i = 0;
  while (n >= 1000 && i < units.length - 1) { n /= 1000; i++; }
  return `${n.toFixed(n < 10 && i ? 1 : 0)} ${units[i]}`;
}

function el(tag, attrs = {}, ...children) {
  const node = document.createElement(tag);
  for (const [key, value] of Object.entries(attrs)) {
    if (key === "class") node.className = value;
    else if (key === "text") node.textContent = value;
    else if (key.startsWith("on")) node.addEventListener(key.slice(2), value);
    else if (value !== false && value != null) node.setAttribute(key, value === true ? "" : value);
  }
  for (const child of children) if (child != null) node.append(child);
  return node;
}

function icon(name) {
  const svg = document.createElementNS("http://www.w3.org/2000/svg", "svg");
  svg.setAttribute("viewBox", "0 0 24 24");
  const path = document.createElementNS("http://www.w3.org/2000/svg", "path");
  path.setAttribute("d", ICONS[name]);
  svg.append(path);
  return svg;
}

function iconButton(name, label, onclick, extra = "") {
  return el("button", { class: `icon-btn ${extra}`, title: label, "aria-label": label, onclick }, icon(name));
}

function signalBars(dbm) {
  if (dbm == null) return null;
  const level = dbm >= -55 ? 4 : dbm >= -65 ? 3 : dbm >= -75 ? 2 : 1;
  const bars = el("span", { class: `bars${level <= 2 ? " weak" : ""}`, "aria-hidden": "true" });
  for (let i = 1; i <= 4; i++) bars.append(el("i", { class: i <= level ? "lit" : "" }));
  return el("span", { class: "num" }, bars, `${dbm} dBm`);
}

// Rendering

function render() {
  const ap = state.ap;
  $("ssid").textContent = ap.ssid;
  document.title = `${ap.ssid} · Wi-Fi Router`;
  const meta = $("meta");
  meta.replaceChildren(
    el("span", { text: `${ap.interface} · ${ap.band} GHz · channel ${ap.channel}` }),
    el("span", { text: ap.mode !== "router" ? `bridged to ${ap.network} on ${ap.upstream}` : ap.address }),
    el("span", { text: ap.dhcp_range ? `DHCP ${ap.dhcp_range[0]} – ${ap.dhcp_range[1]}` : "DHCP from the LAN" }),
    ap.ipv6_network ? el("span", { class: "mono", text: ap.ipv6_network }) : null,
    ap.started_at ? el("span", { text: `up ${duration(state.now - ap.started_at)}` }) : null,
  );
  const status = $("status");
  status.textContent = ap.running ? "Running" : "Stopped";
  status.className = `pill ${ap.running ? "ok" : "bad"}`;
  $("error").hidden = !ap.error;
  $("error").textContent = ap.error || "";

  $("count-online").textContent = state.counts.online;
  $("count-known").textContent = state.counts.known;
  $("count-blocked").textContent = state.counts.blocked;
  for (const [id, on] of [["policy-internet", ap.client_internet], ["policy-lan", ap.client_lan]]) {
    $(id).textContent = on ? "Allowed" : "Blocked";
    $(id).className = `value small ${on ? "on" : "off"}`;
  }

  const query = $("search").value.trim().toLowerCase();
  const rows = state.clients.filter((c) => {
    if (filter === "online" && !c.online) return false;
    if (filter === "blocked" && !c.blocked) return false;
    if (!query) return true;
    return [c.name, c.hostname, c.ip, c.mac].some((v) => (v || "").toLowerCase().includes(query));
  });
  $("rows").replaceChildren(...rows.map(row));
  const empty = $("empty");
  empty.hidden = rows.length > 0;
  empty.textContent = query ? "No device matches the search."
    : filter === "online" ? "No device is connected."
    : filter === "blocked" ? "No device is blocked." : "No device has connected yet.";
}

function row(c) {
  const classes = [c.online ? "online" : "offline", c.blocked ? "blocked" : ""].join(" ");
  const name = el("div", { class: "name" }, c.name || "Unnamed device");
  if (c.blocked) name.append(el("span", { class: "tag bad", text: "blocked" }));
  const secondary = [c.custom_name && c.hostname && c.hostname !== c.custom_name ? c.hostname : null, c.mac]
    .filter(Boolean).join(" · ");
  const device = el("div", { class: "device" }, el("span", { class: "dot" }),
    el("div", {}, name, el("div", { class: "sub mono", text: secondary })));

  const ip = el("span", { class: "mono", text: c.ip || "–" });
  const ipCell = el("td", { "data-label": "IP" }, ip);
  if (c.reserved_ip) ipCell.append(el("span", { class: "tag", title: "Reserved address", text: "reserved" }));
  for (const addr of c.ipv6 || []) ipCell.append(el("div", { class: "sub mono", text: addr }));

  const connected = c.via ? "" : c.online ? duration(c.connected_time) : `Seen ${ago(c.last_seen)}`;
  const traffic = c.online && !c.via ? `↓ ${bytes(c.tx_bytes)}  ↑ ${bytes(c.rx_bytes)}` : "";

  const defaultLabel = `Default (${state.ap.client_internet ? "allowed" : "blocked"})`;
  const internet = el("select", { "aria-label": "Internet access", onchange: (e) => update(c, { internet: e.target.value }) },
    el("option", { value: "default", text: defaultLabel }),
    el("option", { value: "allow", text: "Allowed" }),
    el("option", { value: "deny", text: "Blocked" }));
  internet.value = c.internet;

  const actions = el("td", { class: "actions" },
    iconButton("edit", state.ap.dhcp_range ? "Rename or reserve an address" : "Rename", () => openEdit(c)),
    c.online && !c.via && !c.blocked ? iconButton("kick", "Disconnect (it may reconnect)", () => kick(c)) : null,
    c.blocked
      ? iconButton("unblock", "Unblock", () => update(c, { blocked: false }))
      : iconButton("block", "Block", () => confirmAction("Block device?",
          `${c.name || c.mac} is disconnected and can't connect again until you unblock it.`,
          "Block", () => update(c, { blocked: true })), "danger"),
    !c.online ? iconButton("forget", "Forget", () => confirmAction("Forget device?",
      `Its name, reserved address and settings are removed. It shows up again if it reconnects.`,
      "Forget", () => forget(c)), "danger") : null,
  );

  return el("tr", { class: classes },
    el("td", { class: "c-device" }, device),
    ipCell,
    el("td", { "data-label": "Signal" }, c.via
      ? el("span", { class: "sub", title: "Connected through a range extender", text: `via ${c.via_name}` })
      : c.online ? signalBars(c.signal) : null),
    el("td", { class: "num", "data-label": c.online ? "Connected" : "", text: connected }),
    el("td", { class: "num", "data-label": c.online ? "Traffic" : "", text: traffic }),
    el("td", {}, internet, c.internet_applied === false
      ? el("span", { class: "tag bad", title: "This host could not apply it, see the app's log: the device has the default access", text: "not applied" })
      : null),
    actions);
}

// API

async function api(method, path, body) {
  const response = await fetch(path, {
    method, headers: body ? { "Content-Type": "application/json" } : {},
    body: body ? JSON.stringify(body) : undefined,
  });
  const data = await response.json().catch(() => ({}));
  if (!response.ok) throw new Error(data.error || `${response.status} ${response.statusText}`);
  return data;
}

async function refresh() {
  try {
    state = await api("GET", "api/state");
    render();
  } catch (err) {
    $("status").textContent = "Unreachable";
    $("status").className = "pill bad";
  }
}

function toast(message) {
  const t = $("toast");
  t.textContent = message;
  t.hidden = false;
  clearTimeout(toast.timer);
  toast.timer = setTimeout(() => { t.hidden = true; }, 4000);
}

async function update(c, changes) {
  try {
    await api("POST", `api/clients/${c.mac}`, changes);
    await refresh();
    return true;
  } catch (err) {
    toast(err.message);
    await refresh();
    return err;
  }
}

async function kick(c) {
  try {
    await api("POST", `api/clients/${c.mac}/kick`);
    toast(`${c.name || c.mac} disconnected`);
  } catch (err) { toast(err.message); }
  setTimeout(refresh, 1000);
}

async function forget(c) {
  try { await api("DELETE", `api/clients/${c.mac}`); } catch (err) { toast(err.message); }
  refresh();
}

// Dialogs

function confirmAction(title, text, okLabel, action) {
  $("confirm-title").textContent = title;
  $("confirm-text").textContent = text;
  $("confirm-ok").textContent = okLabel;
  const dialog = $("confirm");
  dialog.onclose = () => { if (dialog.returnValue === "ok") action(); };
  dialog.returnValue = "";
  dialog.showModal();
}

function openEdit(c) {
  editing = c;
  const form = $("edit-form");
  form.device_name.value = c.custom_name || "";
  form.device_name.placeholder = c.hostname || "e.g. Kitchen lamp";
  form.reserved_ip.value = c.reserved_ip || "";
  $("edit-mac").textContent = `${c.mac}${c.ip ? " · " + c.ip : ""}`;
  $("use-current").hidden = !c.ip;
  // l2_bridge mode: the LAN's DHCP server has the reservations
  const reservable = Boolean(state.ap.dhcp_range);
  $("reserve").hidden = !reservable;
  const within = state.ap.mode === "bridge" ? state.ap.dhcp_range.join(" – ") : state.ap.address;
  $("edit-hint").textContent = reservable
    ? `Within ${within}. A connected device reconnects to get its new address.`
    : "Your LAN's DHCP server gives the addresses: reserve this device's there, for its MAC address.";
  $("edit-error").hidden = true;
  $("edit").returnValue = "";
  $("edit").showModal();
}

$("use-current").addEventListener("click", () => {
  if (editing && editing.ip) $("edit-form").reserved_ip.value = editing.ip;
});

$("edit-form").addEventListener("submit", async (event) => {
  if (event.submitter && event.submitter.value !== "save") return;
  event.preventDefault();
  const form = event.target;
  const changes = { name: form.device_name.value };
  if (state.ap.dhcp_range) changes.reserved_ip = form.reserved_ip.value;
  const result = await update(editing, changes);
  if (result === true) {
    $("edit").close();
  } else {
    $("edit-error").textContent = result.message;
    $("edit-error").hidden = false;
  }
});

// Filters

for (const tab of document.querySelectorAll(".tabs button")) {
  tab.addEventListener("click", () => {
    filter = tab.dataset.filter;
    document.querySelectorAll(".tabs button").forEach((b) => b.classList.toggle("active", b === tab));
    if (state) render();
  });
}
$("search").addEventListener("input", () => state && render());

refresh();
setInterval(() => {
  // Don't redraw under an open dialog or a focused control
  if (!document.querySelector("dialog[open]") && document.activeElement?.tagName !== "SELECT") refresh();
}, 5000);

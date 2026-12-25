### ✨ New features


- feat: add a health check so the watchdog restarts a disconnected tunnel @brenner-tobias ([#1148](https://github.com/homeassistant-apps/app-cloudflared/pull/1148))
- cloudflared: support Home Assistant secrets for tunnel tokens @brenner-tobias ([#1167](https://github.com/homeassistant-apps/app-cloudflared/pull/1167))

### 🐛 Bug fixes


- fix: keep tunnel credentials out of startup logs @brenner-bot ([#1132](https://github.com/homeassistant-apps/app-cloudflared/pull/1132))
- fix: preserve spaces in cloudflared run parameters @brenner-bot ([#1134](https://github.com/homeassistant-apps/app-cloudflared/pull/1134))
- fix: skip backoff after the final Cloudflare API attempt @brenner-tobias ([#1138](https://github.com/homeassistant-apps/app-cloudflared/pull/1138))
- fix: wait for DNS before connecting to Cloudflare @brenner-tobias ([#1147](https://github.com/homeassistant-apps/app-cloudflared/pull/1147))
- fix: recover missing local tunnel credentials @brenner-tobias ([#1152](https://github.com/homeassistant-apps/app-cloudflared/pull/1152))
- fix: report Cloudflare login failures clearly @brenner-tobias ([#1153](https://github.com/homeassistant-apps/app-cloudflared/pull/1153))
- Accept trusted proxy ranges that contain the app networks @brenner-tobias ([#1161](https://github.com/homeassistant-apps/app-cloudflared/pull/1161))
- Recover a tunnel created by a failed create attempt @brenner-tobias ([#1162](https://github.com/homeassistant-apps/app-cloudflared/pull/1162))
- Reject duplicate route hostnames @brenner-tobias ([#1163](https://github.com/homeassistant-apps/app-cloudflared/pull/1163))

### 🚀 Enhancements


- refactor: isolate Home Assistant URL detection and define fallback behavior @brenner-tobias ([#1139](https://github.com/homeassistant-apps/app-cloudflared/pull/1139))
- refactor: build local ingress JSON using typed jq arguments @brenner-tobias ([#1140](https://github.com/homeassistant-apps/app-cloudflared/pull/1140))
- enhancement: warn about missing Home Assistant proxy settings @brenner-tobias ([#1151](https://github.com/homeassistant-apps/app-cloudflared/pull/1151))
- enhancement: list ignored routing options for remote tunnels @brenner-tobias ([#1154](https://github.com/homeassistant-apps/app-cloudflared/pull/1154))
- test: share shell test helpers @brenner-tobias ([#1159](https://github.com/homeassistant-apps/app-cloudflared/pull/1159))
- refactor: simplify startup scripts @brenner-tobias ([#1160](https://github.com/homeassistant-apps/app-cloudflared/pull/1160))

### 🧰 Maintenance


- fix: migrate the s6 user bundle to the supported directory @brenner-tobias ([#1146](https://github.com/homeassistant-apps/app-cloudflared/pull/1146))
- build: reuse the dependency layer when startup scripts change @brenner-tobias ([#1142](https://github.com/homeassistant-apps/app-cloudflared/pull/1142))
- ci: check formatting without writing and remove unused workflow wiring @brenner-tobias ([#1143](https://github.com/homeassistant-apps/app-cloudflared/pull/1143))
- ci: publish edge images only from the commit CI tested @brenner-tobias ([#1144](https://github.com/homeassistant-apps/app-cloudflared/pull/1144))
- ci: ShellCheck the health check script @brenner-tobias ([#1158](https://github.com/homeassistant-apps/app-cloudflared/pull/1158))
- Verify the cloudflared binary against pinned checksums @brenner-tobias ([#1164](https://github.com/homeassistant-apps/app-cloudflared/pull/1164))

### 📚 Documentation


- docs: clarify remote tunnel options and catch-all configuration @brenner-tobias ([#1141](https://github.com/homeassistant-apps/app-cloudflared/pull/1141))
- docs: add the IPv6 trusted proxy range @brenner-tobias ([#1145](https://github.com/homeassistant-apps/app-cloudflared/pull/1145))
- docs: fix typos, outdated names and option lists @brenner-tobias ([#1157](https://github.com/homeassistant-apps/app-cloudflared/pull/1157))
- Ask to remove secrets from issue reports @brenner-tobias ([#1165](https://github.com/homeassistant-apps/app-cloudflared/pull/1165))
- Link to the license instead of copying it @brenner-tobias ([#1166](https://github.com/homeassistant-apps/app-cloudflared/pull/1166))

### ⬆️ Dependency updates


- ⬆️ Update ghcr.io/hassio-addons/base Docker tag to v22 @[renovate[bot]](https://github.com/apps/renovate) ([#1149](https://github.com/homeassistant-apps/app-cloudflared/pull/1149))

# Tuya Local Key

Retrieve Smart Life / Tuya device local keys using QR-code login. No Tuya IoT developer account or cloud project is needed.

## Usage

1. Start the app and open it from the Home Assistant sidebar. Only administrators see it. Turn on **Start on boot** to keep it running after a restart, and **Watchdog** to restart it automatically if it stops.
2. Enter your Smart Life user code from **Me > Settings > Account and Security > User Code**.
3. In Smart Life, tap **+ > Scan**, scan the QR code, and confirm login.
4. View, copy, filter, or export your devices. Select a row for device details and local integration setup.
5. Use **Scan network** with your IoT VLAN or subnet, for example `192.168.2.0/24`, to find local IP addresses and protocol versions. The Home Assistant host must reach TCP port 6668 there.
6. Use **Filter** to narrow the list by home, room, status, or device category. **Clear all** resets filters and search, and restores excluded devices.
7. Use the button at the end of the table heading to choose which columns show. The choice is shared everywhere you open the app.
8. Open **Change history** in a device's options to see changes to its key, IP, protocol, and other settings.

The device list is kept across restarts and reused for up to 3 days. Use **Refresh** to fetch it sooner.

## Configuration

Set these options on the app's Configuration page:

| Option | Default | Purpose |
|---|---|---|
| `QR_SCHEME` | `smartlife` | Use `tuyaSmart` for the Tuya Smart app, or if QR login fails. |
| `DEVICE_CACHE` | `on` | Keep devices, scan results, and change history across restarts. Set to `off` to keep them in memory only and delete the saved copies. |
| `CHECK_FOR_UPDATES` | `true` | Turn off **Check for updates** to disable all update checks and notifications. |
| `CHANGE_HISTORY` | `on` | Keep encrypted change history. Set to `off` to delete saved history and its key. |
| `HISTORY_RETENTION_DAYS` | `90` | Days of history to keep, from 1 to 3,650, up to 10,000 entries. |
| `AUTH_USERNAME` / `AUTH_PASSWORD` | _(unset)_ | Optional login for direct port access. Set both. |
| `LAN_SUBNET` | _(unset)_ | Prefill Scan network with your IoT VLAN or subnet. Separate several with commas. |

## Security

Ingress uses Home Assistant authentication. The direct `8000/tcp` port is disabled by default. If you enable it, set both `AUTH_USERNAME` and `AUTH_PASSWORD`. Ingress ignores them.

Login data, cached device keys, and change history are stored in `/data`. Logging out deletes them all.

Home Assistant backups leave out the saved login and the device and network caches. To recover change history after a restore, scan a new QR code and sign in to the same Tuya account. Backups include the encrypted history and its encryption key, so restrict access to trusted Home Assistant users.

## Documentation

Detailed guides are on the [documentation website](https://tuya-local-key.dioss.org/):

- [Device details, local integrations, and Bluetooth](https://tuya-local-key.dioss.org/usage/)
- [Network scanning, VLANs, gateways, and scan statuses](https://tuya-local-key.dioss.org/network-scanning/)
- [Caching, change detection, and change history](https://tuya-local-key.dioss.org/caching-and-changes/)
- [Configuration and security](https://tuya-local-key.dioss.org/configuration/)
- [Troubleshooting](https://tuya-local-key.dioss.org/troubleshooting/)
- [Screenshots](https://tuya-local-key.dioss.org/screenshots/)

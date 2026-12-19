# Telegraf2Hassio

Show the metrics of your servers in Home Assistant: CPU, memory, disks, network,
temperatures and anything else [Telegraf](https://www.influxdata.com/time-series-platform/telegraf/)
can collect.

Telegraf on each server publishes its metrics to the MQTT broker of Home Assistant.
This app (add-on) turns them into MQTT discovery sensors: each server becomes a device in
Home Assistant, with one sensor per metric. No InfluxDB or Grafana needed.

## How it works

```text
 server: Telegraf  --MQTT-->  broker  -->  Telegraf2Hassio  --MQTT discovery-->  Home Assistant
          telegraf/<host>/<plugin>          telegraf2ha/...  homeassistant/sensor/...
```

## Installation

1. Add this repository to Home Assistant:

   [![Add repository](https://my.home-assistant.io/badges/supervisor_add_addon_repository.svg)](https://my.home-assistant.io/redirect/supervisor_add_addon_repository/?repository_url=https%3A%2F%2Fgithub.com%2Fjoaofl%2Fhassio-addons)

   or add `https://github.com/joaofl/hassio-addons` by hand, under **Settings → Apps →
   Install app → ⋮ → Repositories**
   ([instructions](https://www.home-assistant.io/common-tasks/os/apps/#adding-an-app-repository)).
2. If you have no MQTT broker yet, install the **Mosquitto broker** app and the MQTT integration.
3. Install and start **Telegraf2Hassio**. With the Mosquitto broker app, it needs no MQTT settings.
4. Set up Telegraf on your servers, as below.

## Setting up Telegraf

### 1. An MQTT login for Telegraf

Give Telegraf its own login, rather than a Home Assistant user's password: under
**Settings → Apps → Mosquitto broker → Configuration → Logins**, add

```yaml
- username: telegraf
  password: <a long random password, e.g. from: openssl rand -hex 24>
```

then save and restart the Mosquitto broker app.

### 2. Install Telegraf

Install it from [InfluxData's package repositories](https://docs.influxdata.com/telegraf/v1/install/),
so your package manager keeps it updated. Avoid installing a downloaded package directly:
it is never updated.

### 3. Configure it

Start from the example [telegraf.conf](resources/telegraf.conf): it reports about 20
metrics every 30 s. What the app needs from Telegraf:

```toml
[[outputs.mqtt]]
  servers = ["tcp://homeassistant.local:1883"]
  topic = "telegraf/{{ .Hostname }}/{{ .PluginName }}"   # under telegraf_topic
  username = "telegraf"
  password = "${MQTT_PASSWORD}"
  data_format = "json"                                    # required
```

Keep the password out of the config: put `MQTT_PASSWORD=...` in `/etc/default/telegraf`
(loaded by the telegraf service on Fedora, RHEL and Debian), readable by root only:

```sh
sudo install -m 600 /dev/null /etc/default/telegraf
echo 'MQTT_PASSWORD=<the password of step 1>' | sudo tee /etc/default/telegraf >/dev/null
```

Check the config with `telegraf --config /etc/telegraf/telegraf.conf --test`, which
prints the metrics without sending them, then start Telegraf:
`sudo systemctl enable --now telegraf`.

### Keep it small

Every field Telegraf sends becomes an entity in Home Assistant, and every value a row
in its database. A default Telegraf config sends hundreds of fields: send only what you
look at, with `fieldinclude` and `tagpass` (see the example), and an interval of 30 s or
more.

On AMD GPUs, read the driver's sysfs files (see the example) rather than using
`inputs.amd_rocm_smi`: it runs `rocm-smi` on every interval, which was seen leaving the
GPU at 100% load.

## Configuration

All options are optional except `telegraf_topic` and `log_level`.

| Option | Description |
| --- | --- |
| `telegraf_topic` | MQTT topic filter Telegraf publishes to. Default `telegraf/#`. |
| `log_level` | `info` by default; `debug` logs every message received. |
| `mqtt_broker`, `mqtt_port` | An external MQTT broker. Leave out to use Home Assistant's (e.g. the Mosquitto broker app). |
| `mqtt_user`, `mqtt_pass` | Login for that broker. Leave out to use the credentials Home Assistant provides, or for a broker without authentication. |
| `calc_rate` | Comma-separated sensor IDs to add a rate of change for. Prefer Telegraf's derivative aggregator, see below. |
| `expire_after` | Seconds without data after which a sensor shows as unavailable, e.g. when its server is down. A few times the Telegraf interval works well. Off by default. |
| `cleanup_after` | Hours without data after which a sensor is removed from Home Assistant, see below. Off by default; 168 (a week) is a good value. |

### Sensor names

Each Telegraf host becomes a device, and each field a sensor named after the plugin,
the tags that tell its metrics apart (`device`, `interface`, `cpu`, `sensor`, ...) and
the field, e.g.:

| Telegraf metric | Entity |
| --- | --- |
| `cpu,cpu=cpu-total usage_active` | `sensor.myserver_cpu_cpu_total_usage_active` |
| `disk,device=sda1 used_percent` | `sensor.myserver_disk_sda1_used_percent` |
| `net,interface=eth0 bytes_recv` | `sensor.myserver_net_eth0_bytes_recv` |
| `temp,sensor=coretemp_package_id_0 temp` | `sensor.myserver_temp_coretemp_package_id_0_temp` |

Numeric sensors keep long-term statistics, and well known fields get a unit:
percentages, bytes (and fields ending in `_bytes`), byte rates, uptime and temperatures.
Text fields, such as `os` from `inputs.system`, become text sensors.

### Rates

Telegraf reports counters, such as the bytes received by a network interface or read
from a disk. Let Telegraf turn them into rates per second, with its
[derivative aggregator](https://github.com/influxdata/telegraf/tree/master/plugins/aggregators/derivative)
(as in the example config):

```toml
[[aggregators.derivative]]
  period = "30s"          # the agent's interval
  max_roll_over = 10      # lets each rate span from one interval to the next
  namepass = ["net", "diskio"]
```

Each counter gets a rate field ending in `_rate`, e.g.
`sensor.myserver_net_eth0_bytes_recv_rate`, in B/s.

The app can also calculate rates itself, as earlier versions did: list sensor IDs in
`calc_rate`, e.g. `myserver_net_eth0_51_bytes_recv`, and each gets a rate sensor ending
in `_dt`. The ID has a 2-character suffix after the metric name (`51` here), which the
app logs when a sensor is first seen: look for `Added measurement UID:` in its log.
The aggregator is simpler to set up, and keeps the configuration of a server in one
place.

### Removing old sensors (`cleanup_after`)

Home Assistant keeps a discovered sensor until its discovery message is removed, so
sensors of Telegraf inputs, fields or servers you removed would stay forever. With
`cleanup_after`, the app removes sensors that got no data for that many hours, and
their device once it has none left. Sensors it finds when the option is first enabled
get the full period from then on. A removed sensor comes back when it reports again,
but Home Assistant forgets the name or area you gave it: do not set this shorter than
your servers may be off.

## Troubleshooting

- **Nothing shows up.** Check the app's log. With `log_level: debug` it logs every
  message received; no messages means Telegraf does not reach the broker: check
  Telegraf's log (`journalctl -u telegraf`) for `not Authorized` or connection errors,
  and that its MQTT topic is under `telegraf_topic`.
- **A sensor is `unknown` at first.** Home Assistant may miss the first value after a
  sensor is discovered; it fills in at the next Telegraf interval. Some inputs, like
  `cpu`, also only report from their second interval.
- **Entity IDs repeat the host name** (`sensor.myserver_myserver_...`). They were
  created by a version before 0.2.0; new sensors no longer do this, and Home Assistant
  keeps existing entity IDs. Rename them in the entity settings if you like.

## Example dashboard

![Example dashboard](resources/dashboard-example.png)

[example_dashboard.yaml](resources/example_dashboard.yaml) shows the metrics of the
example Telegraf config: gauges, 3 days of CPU, memory, load and disk I/O, network,
temperatures, and 7 and 30 days of averages. It uses
[mini-graph-card](https://github.com/kalkih/mini-graph-card), from HACS, for the graphs.

To use it, add a dashboard (**Settings → Dashboards → Add dashboard → New dashboard from
scratch**), open it, then **⋮ → Edit dashboard → ⋮ → Raw configuration editor**, paste
the YAML below and replace:

- `myserver` with your server's name (Telegraf's host name),
- `eth0` with its network interface, `sda1` with its partition and `sda` with its disk.

Sensors show Telegraf's units (bytes, seconds); for friendlier ones, open each sensor's
settings and pick a display unit, e.g. Mbit/s for network and disk rates, GiB for memory,
TB for disks and d for the uptime.

<details>
<summary>Dashboard YAML</summary>

```yaml
views:
- title: Server
  path: server
  icon: mdi:server
  type: sections
  max_columns: 4
  dense_section_placement: true
  badges:
  - type: entity
    entity: sensor.myserver_system_uptime
    name: Uptime
    show_name: true
    icon: mdi:clock-outline
  - type: entity
    entity: sensor.myserver_system_load1
    name: Load
    show_name: true
  - type: entity
    entity: sensor.myserver_temp_coretemp_package_id_0_temp
    name: CPU
    show_name: true
  - type: entity
    entity: sensor.myserver_mem_available
    name: RAM free
    show_name: true
  sections:
  - type: grid
    cards:
    - type: heading
      heading: myserver
      icon: mdi:server
    - type: gauge
      entity: sensor.myserver_cpu_cpu_total_usage_active
      name: CPU
      min: 0
      max: 100
      needle: true
      severity:
        green: 0
        yellow: 70
        red: 90
      grid_options:
        columns: 6
    - type: gauge
      entity: sensor.myserver_mem_used_percent
      name: RAM
      min: 0
      max: 100
      needle: true
      severity:
        green: 0
        yellow: 70
        red: 90
      grid_options:
        columns: 6
    - type: gauge
      entity: sensor.myserver_swap_used_percent
      name: Swap
      min: 0
      max: 100
      needle: true
      severity:
        green: 0
        yellow: 50
        red: 80
      grid_options:
        columns: 6
    - type: tile
      entity: sensor.myserver_system_load1
      name: Load
      icon: mdi:speedometer
      grid_options:
        columns: 6
    - type: tile
      entity: sensor.myserver_cpu_cpu_total_usage_iowait
      name: I/O wait
      icon: mdi:timer-sand
      grid_options:
        columns: 6
    - type: tile
      entity: sensor.myserver_mem_available
      name: RAM free
      icon: mdi:memory
      grid_options:
        columns: 6
    - type: tile
      entity: sensor.myserver_system_uptime
      name: Uptime
      icon: mdi:clock-outline
      grid_options:
        columns: 6
  - type: grid
    column_span: 2
    cards:
    - type: heading
      heading: History
      icon: mdi:chart-line
    - type: custom:mini-graph-card
      name: CPU
      grid_options:
        columns: 12
      entities:
      - entity: sensor.myserver_cpu_cpu_total_usage_active
        name: CPU
      - entity: sensor.myserver_cpu_cpu_total_usage_iowait
        name: I/O wait
      hours_to_show: 72
      points_per_hour: 4
      line_width: 2
      hour24: true
      decimals: 1
      lower_bound: 0
      height: 90
      font_size: 60
      font_size_header: 13
      show:
        extrema: false
        average: false
        fill: fade
        labels: true
        points: false
        legend: true
        state: true
        name: true
        icon: false
    - type: custom:mini-graph-card
      name: Memory
      grid_options:
        columns: 12
      entities:
      - entity: sensor.myserver_mem_used_percent
        name: RAM
      - entity: sensor.myserver_swap_used_percent
        name: Swap
      hours_to_show: 72
      points_per_hour: 4
      line_width: 2
      hour24: true
      decimals: 1
      lower_bound: 0
      height: 90
      font_size: 60
      font_size_header: 13
      show:
        extrema: false
        average: false
        fill: fade
        labels: true
        points: false
        legend: true
        state: true
        name: true
        icon: false
    - type: custom:mini-graph-card
      name: Load
      grid_options:
        columns: 12
      entities:
      - entity: sensor.myserver_system_load1
        name: 1 min
      - entity: sensor.myserver_system_load5
        name: 5 min
      - entity: sensor.myserver_system_load15
        name: 15 min
      hours_to_show: 72
      points_per_hour: 4
      line_width: 2
      hour24: true
      decimals: 2
      lower_bound: 0
      height: 90
      font_size: 60
      font_size_header: 13
      show:
        extrema: false
        average: false
        fill: fade
        labels: true
        points: false
        legend: true
        state: true
        name: true
        icon: false
    - type: custom:mini-graph-card
      name: Disk read
      grid_options:
        columns: 12
      entities:
      - entity: sensor.myserver_diskio_sda_read_bytes_rate
        name: sda
      hours_to_show: 24
      points_per_hour: 4
      line_width: 2
      hour24: true
      decimals: 1
      lower_bound: 0
      height: 90
      font_size: 60
      font_size_header: 13
      show:
        extrema: false
        average: false
        fill: fade
        labels: true
        points: false
        legend: false
        state: true
        name: true
        icon: false
    - type: custom:mini-graph-card
      name: Disk write
      grid_options:
        columns: 12
      entities:
      - entity: sensor.myserver_diskio_sda_write_bytes_rate
        name: sda
      hours_to_show: 24
      points_per_hour: 4
      line_width: 2
      hour24: true
      decimals: 1
      lower_bound: 0
      height: 90
      font_size: 60
      font_size_header: 13
      show:
        extrema: false
        average: false
        fill: fade
        labels: true
        points: false
        legend: false
        state: true
        name: true
        icon: false
  - type: grid
    cards:
    - type: heading
      heading: Storage
      icon: mdi:harddisk
    - type: gauge
      entity: sensor.myserver_disk_sda1_used_percent
      name: /
      min: 0
      max: 100
      needle: true
      severity:
        green: 0
        yellow: 80
        red: 95
      grid_options:
        columns: 6
    - type: glance
      show_icon: false
      state_color: false
      columns: 1
      entities:
      - entity: sensor.myserver_disk_sda1_free
        name: /
      title: Free space
  - type: grid
    cards:
    - type: heading
      heading: Network
      icon: mdi:lan
    - type: custom:mini-graph-card
      name: eth0
      grid_options:
        columns: 12
      entities:
      - entity: sensor.myserver_net_eth0_bytes_recv_rate
        name: Download
      - entity: sensor.myserver_net_eth0_bytes_sent_rate
        name: Upload
      hours_to_show: 24
      points_per_hour: 4
      line_width: 2
      hour24: true
      decimals: 2
      lower_bound: 0
      height: 90
      font_size: 60
      font_size_header: 13
      show:
        extrema: false
        average: false
        fill: fade
        labels: true
        points: false
        legend: true
        state: true
        name: true
        icon: false
    - type: glance
      show_icon: false
      state_color: false
      columns: 2
      entities:
      - entity: sensor.myserver_net_eth0_bytes_recv
        name: Received
      - entity: sensor.myserver_net_eth0_bytes_sent
        name: Sent
      title: Since boot
  - type: grid
    cards:
    - type: heading
      heading: Temperatures
      icon: mdi:thermometer
    - type: glance
      show_icon: false
      state_color: false
      columns: 2
      entities:
      - entity: sensor.myserver_temp_coretemp_package_id_0_temp
        name: CPU
      - entity: sensor.myserver_temp_nvme_composite_temp
        name: NVMe
    - type: custom:mini-graph-card
      name: Temperatures
      grid_options:
        columns: 12
      entities:
      - entity: sensor.myserver_temp_coretemp_package_id_0_temp
        name: CPU
      - entity: sensor.myserver_temp_nvme_composite_temp
        name: NVMe
      hours_to_show: 72
      points_per_hour: 4
      line_width: 2
      hour24: true
      decimals: 0
      height: 90
      font_size: 60
      font_size_header: 13
      show:
        extrema: false
        average: false
        fill: fade
        labels: true
        points: false
        legend: true
        state: true
        name: true
        icon: false
  - type: grid
    column_span: 2
    cards:
    - type: heading
      heading: Trends
      icon: mdi:calendar-month
    - type: custom:mini-graph-card
      name: Last 7 days, hourly average
      grid_options:
        columns: 12
      entities:
      - entity: sensor.myserver_cpu_cpu_total_usage_active
        name: CPU
      - entity: sensor.myserver_mem_used_percent
        name: RAM
      - entity: sensor.myserver_cpu_cpu_total_usage_iowait
        name: I/O wait
      hours_to_show: 168
      points_per_hour: 1
      line_width: 2
      hour24: true
      decimals: 1
      lower_bound: 0
      height: 90
      font_size: 60
      font_size_header: 13
      show:
        extrema: false
        average: false
        fill: fade
        labels: true
        points: false
        legend: true
        state: true
        name: true
        icon: false
      aggregate_func: avg
    - type: statistics-graph
      title: Last 30 days, daily average
      grid_options:
        columns: 12
      days_to_show: 30
      period: day
      stat_types:
      - mean
      chart_type: line
      entities:
      - entity: sensor.myserver_cpu_cpu_total_usage_active
        name: CPU
      - entity: sensor.myserver_mem_used_percent
        name: RAM
      - entity: sensor.myserver_cpu_cpu_total_usage_iowait
        name: I/O wait
```

</details>

## Development

The bridge has tests, which need only Python 3. From this folder:

```sh
python3 -m unittest discover tests
```

---

**⚠️ This resource is intended to help Chinese Home Assistant users more easily install excellent add-ons. If you are not a Chinese user, please read repository readme first**

**⚠️ 这个资源用来帮助中国Home Assistant用户更容易地安装优秀的插件。如果您不是中国用户，请先阅读仓库的README，以下为收集者（汉化，加速）信息，非原作者信息**

---

## 📱 关注我

扫描下面二维码，关注我。有需要可以随时给我留言：

<img src="https://raw.gitcode.com/ha-china/ha-apps/raw/main/WeChat_QRCode.png" width="50%" /> 📲

## ☕ 赞助支持

如果您觉得我花费大量时间维护这个库对您有帮助，欢迎请我喝杯奶茶，您的支持将是我持续改进的动力！

<div style="display: flex; justify-content: space-between;">
  <img src="https://raw.gitcode.com/ha-china/ha-apps/raw/main/1_readme/Ali_Pay.jpg" height="350px" />
  <img src="https://raw.gitcode.com/ha-china/ha-apps/raw/main/1_readme/WeChat_Pay.jpg" height="350px" />
</div> 💖

感谢您的支持与鼓励！

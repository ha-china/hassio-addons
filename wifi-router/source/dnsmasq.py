"""dnsmasq: DHCP and DNS for the clients."""

import re


def dnsmasq_conf(cfg, lease_file, hosts_file, upstream=None, ipv6_internet=False):
    """The dnsmasq config for cfg (a config.Config). ipv6_internet: the host
    has an IPv6 default route, so the clients get one too."""
    dns = ",".join(cfg.dns_servers) or str(cfg.gateway)
    lines = [
        f"interface={cfg.interface}",
        "bind-dynamic",
        "except-interface=lo",
    ]
    if cfg.mode == "bridge":
        lines += [
            # In bridge mode the Wi-Fi shares the host's LAN address: no DNS
            # server (it would answer on the LAN too), and never DHCP on the LAN
            "port=0",
            *([f"except-interface={upstream}"] if upstream else []),
        ]
    else:
        # Only the AP's address: leaves port 53 of the host's other addresses alone
        lines.append(f"listen-address={cfg.gateway}")
    lines += [
        f"dhcp-range={cfg.dhcp_start},{cfg.dhcp_end},{cfg.network.netmask},{cfg.lease_hours}h",
        f"dhcp-option=option:router,{cfg.gateway}",
        f"dhcp-option=option:dns-server,{dns}",
        # The only DHCP server on this network: answer clients that ask for
        # their old address right away, e.g. after this app was restarted
        "dhcp-authoritative",
        f"dhcp-leasefile={lease_file}",
        # Reserved addresses and names; re-read on SIGHUP
        f"dhcp-hostsfile={hosts_file}",
    ]
    if cfg.ipv6 and cfg.mode != "bridge":
        prefix = cfg.ipv6_prefix.network_address
        lines += [
            f"listen-address={cfg.address6.ip}",
            # Router advertisements: SLAAC addresses (all clients, Android
            # too), and DHCPv6 ones from ::1000 to ::ffff for those that ask
            "enable-ra",
            f"dhcp-range={prefix + 0x1000},{prefix + 0xffff},slaac,64,{cfg.lease_hours}h",
            # Advertise every 60 s; without IPv6 upstream, a router lifetime
            # of 0: the network, but no default route that leads nowhere
            f"ra-param={cfg.interface},60" + ("" if ipv6_internet else ",0"),
            # [::]: dnsmasq's own address
            "dhcp-option=option6:dns-server,[::]",
        ]
    if cfg.mode != "bridge":
        lines += [
            # Client names resolve, as <name> and <name>.lan
            "domain=lan",
            "local=/lan/",
            "expand-hosts",
            "domain-needed",
            "bogus-priv",
            "cache-size=1000",
        ]
    lines.append("log-facility=-")
    # Later lines win for most options: the user's ones override ours
    lines += cfg.dnsmasq_options
    return "\n".join(lines) + "\n"


def hostname(name):
    """A name as a valid DNS host name (letters, digits, '-'), or ''."""
    name = re.sub(r"[^a-z0-9-]+", "-", name.lower()).strip("-")
    return name[:63].strip("-")


def hosts_file(clients):
    """dhcp-hostsfile lines for the clients with a reserved address or a name:
    [mac,][ip,][name]."""
    lines = []
    for mac, client in sorted(clients.items()):
        parts = [mac]
        if client.get("reserved_ip"):
            parts.append(client["reserved_ip"])
        name = hostname(client.get("name") or "")
        if name:
            parts.append(name)
        if len(parts) > 1:
            lines.append(",".join(parts))
    return "\n".join(lines) + ("\n" if lines else "")


def parse_leases(text):
    """{mac: {ip, hostname, expiry}} from a dnsmasq lease file."""
    leases = {}
    for line in text.splitlines():
        parts = line.split()
        if len(parts) < 4 or ":" not in parts[1]:
            continue
        expiry, mac, ip, name = parts[:4]
        leases[mac.lower()] = {
            "ip": ip,
            "hostname": "" if name == "*" else name,
            # 0 means an infinite lease
            "expiry": int(expiry) if expiry.isdigit() else 0,
        }
    return leases

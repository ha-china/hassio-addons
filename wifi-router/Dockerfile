# A multi-platform image: the Supervisor builds it for the host's architecture
FROM ghcr.sparkcr.cn/home-assistant/base:3.24

# Passed by the Supervisor when it builds the app
ARG BUILD_VERSION=dev

LABEL maintainer="João Loureiro <joaofl@gmail.com>"

ENV LANG=C.UTF-8 \
    APP_VERSION=${BUILD_VERSION}

# hostapd (access point), dnsmasq (DHCP and DNS), iptables (both backends: the
# app uses the one the host uses), iproute2, nmcli, and iw for diagnostics.
# paho-mqtt from PyPI in a venv without pip.
COPY requirements.txt /tmp/
RUN apk add --no-cache \
        python3 hostapd dnsmasq iptables iptables-legacy iproute2 networkmanager-cli iw \
    && python3 -m venv /opt/venv \
    && /opt/venv/bin/pip install --no-cache-dir --disable-pip-version-check -r /tmp/requirements.txt \
    && /opt/venv/bin/pip uninstall -y -q pip \
    && rm /tmp/requirements.txt

COPY source/ /opt/wifi-router/
COPY run.sh /
RUN chmod a+x /run.sh

CMD [ "/run.sh" ]

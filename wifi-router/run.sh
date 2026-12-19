#!/usr/bin/with-contenv sh
# with-contenv: the container environment, e.g. SUPERVISOR_TOKEN for the MQTT settings.
# The app reads its options from /data/options.json itself.
exec /opt/venv/bin/python3 /opt/wifi-router/main.py

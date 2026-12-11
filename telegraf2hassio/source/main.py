#!/usr/bin/python3
"""Bridge Telegraf MQTT metrics to Home Assistant MQTT discovery sensors."""

import argparse
import json
import logging
import os
import signal
import threading
import time
import uuid

from paho.mqtt import client as mqtt_client

from bridge import AVAILABILITY_TOPIC, HA_PREFIX, STATE_PREFIX, StaleSensorCleaner, telegraf_mqtt_bridge

# Home Assistant publishes "online" here when it (re)starts
HA_STATUS_TOPIC = "homeassistant/status"

# The add-on's log levels (bashio's) mapped to Python's
LOG_LEVELS = {
    "trace": logging.DEBUG,
    "debug": logging.DEBUG,
    "info": logging.INFO,
    "notice": logging.INFO,
    "warning": logging.WARNING,
    "error": logging.ERROR,
    "fatal": logging.CRITICAL,
}

log = logging.getLogger("telegraf2hassio")


def parse_args():
    # Defaults come from the environment, as set by run.sh
    env = os.environ.get
    all_args = argparse.ArgumentParser()
    all_args.add_argument("--user", default=env("MQTT_USER"))
    all_args.add_argument("--pass", default=env("MQTT_PASS"))
    all_args.add_argument("--broker-ip", default=env("MQTT_HOST", "localhost"))
    all_args.add_argument("--port", type=int, default=int(env("MQTT_PORT") or 1883))
    all_args.add_argument("--topic", default=env("TELEGRAF_TOPIC", "telegraf/#"))
    all_args.add_argument("--calc", default=env("CALC_RATE", ""),
                          help="comma separated measurement UIDs to add a rate of change for")
    all_args.add_argument("--expire-after", type=int, default=int(env("EXPIRE_AFTER") or 0),
                          help="seconds without data after which sensors become unavailable, 0 to disable")
    all_args.add_argument("--cleanup-after", type=float, default=float(env("CLEANUP_AFTER") or 0),
                          help="hours without data after which sensors are removed from HA, 0 to disable")
    all_args.add_argument("--state-file", default=env("STATE_FILE", "/data/telegraf2hassio.json" if os.path.isdir("/data") else None),
                          help="file that keeps when sensors last reported, across restarts")
    all_args.add_argument("--log-level", default=env("LOG_LEVEL", "info"), choices=LOG_LEVELS)
    all_args.add_argument("--version", default=env("ADDON_VERSION", "dev"),
                          help="add-on version, shown as the device's software version")
    return vars(all_args.parse_args())


def make_client():
    return mqtt_client.Client(mqtt_client.CallbackAPIVersion.VERSION2,
                              client_id=f"telegraf2hassio-{uuid.uuid4().hex[:8]}")


def main():
    args = parse_args()

    logging.basicConfig(
        format='[%(asctime)s] %(levelname)-2s %(message)s',
        level=LOG_LEVELS[args['log_level']],
        datefmt='%H:%M:%S')

    client = make_client()
    if args['log_level'] == "trace":
        client.enable_logger(logging.getLogger("paho"))
    if args['user']:
        client.username_pw_set(args['user'], args['pass'])
    # Sensors become unavailable in HA when the add-on loses its connection
    client.will_set(AVAILABILITY_TOPIC, "offline", retain=True)

    cleaner = None
    if args['cleanup_after'] > 0:
        cleaner = StaleSensorCleaner(lambda topic, payload, retain: client.publish(topic, payload, retain=retain),
                                     args['cleanup_after'] * 3600, args['state_file'])
        log.info(f"Removing sensors without data for {args['cleanup_after']:g} h")

    def transmit(topic, payload, retain=False):
        client.publish(topic, payload, retain=retain)
        if cleaner and topic.endswith("/data"):
            try:
                fields = list(json.loads(payload))
            except (ValueError, TypeError):
                fields = []
            cleaner.data_seen(topic, fields)

    # Pass the data transmit callback and the list of values to calculate
    tp = telegraf_mqtt_bridge(transmit, args['calc'], args['version'], args['expire_after'])
    # Callbacks run in paho's thread, the cleanup in the main thread
    lock = threading.Lock()
    # When the current connection started, None while disconnected
    connected_since = None

    def on_connect(client, userdata, flags, reason_code, properties):
        nonlocal connected_since
        if reason_code.is_failure:
            log.error(f"MQTT broker refused the connection: {reason_code}")
            return
        log.info("Connected to MQTT Broker!")
        connected_since = time.monotonic()
        client.publish(AVAILABILITY_TOPIC, "online", retain=True)
        # Subscribe on every connect: after a broker restart the new session
        # has no subscriptions.
        topics = [(args['topic'], 0), (HA_STATUS_TOPIC, 0)]
        if cleaner:
            # The retained discovery configs, to learn which sensors exist
            topics.append((f"{HA_PREFIX}/+/+/config", 0))
        client.subscribe(topics)
        # The broker may have lost the retained discovery configs too
        with lock:
            tp.announce_all()

    def on_disconnect(client, userdata, flags, reason_code, properties):
        nonlocal connected_since
        connected_since = None
        if reason_code.is_failure:
            log.warning(f"Disconnected from MQTT broker ({reason_code}), reconnecting")

    def on_message(client, userdata, msg):
        log.debug(f"Received on {msg.topic}: {msg.payload[:300]!r}")
        try:
            with lock:
                handle_message(msg)
        except Exception:
            # Never let one message stop the loop
            log.exception(f"Failed to handle message on {msg.topic}")

    def handle_message(msg):
        if msg.topic == HA_STATUS_TOPIC:
            if msg.payload == b"online":
                log.info("Home Assistant started, announcing the sensors again")
                tp.announce_all()
            return
        if msg.topic.startswith(f"{HA_PREFIX}/"):
            if cleaner and msg.topic.endswith("/config"):
                cleaner.config_seen(msg.topic, msg.payload)
            return
        # Our own publishes, in case the Telegraf topic filter is broad (e.g. "#")
        if msg.topic.startswith(f"{STATE_PREFIX}/"):
            return
        tp.handle(msg.topic, msg.payload)

    client.on_connect = on_connect
    client.on_disconnect = on_disconnect
    client.on_message = on_message

    stopping = threading.Event()
    signal.signal(signal.SIGTERM, lambda *_: stopping.set())
    signal.signal(signal.SIGINT, lambda *_: stopping.set())

    client.reconnect_delay_set(min_delay=1, max_delay=60)
    # Keep retrying until the broker is up, e.g. while Home Assistant boots
    client.connect_async(args['broker_ip'], args['port'])
    # Runs the network loop in a thread, retrying the first connection too
    client.loop_start()
    log.info("Setup finished")

    # Look for stale sensors every 10 minutes (more often for short test values)
    sweep_interval = min(600, max(5, args['cleanup_after'] * 3600 / 10))
    while not stopping.wait(sweep_interval if cleaner else None):
        # Only while connected, and once the retained configs have arrived:
        # removals published while disconnected would be lost
        since = connected_since
        if since is None or time.monotonic() - since < 30:
            continue
        with lock:
            for topic in cleaner.sweep():
                tp.forget(topic)

    log.info("Stopping")
    if cleaner:
        with lock:
            cleaner.save()
    # A clean disconnect does not trigger the will, so say it ourselves
    client.publish(AVAILABILITY_TOPIC, "offline", retain=True)
    client.disconnect()
    client.loop_stop()


if __name__ == "__main__":
    main()

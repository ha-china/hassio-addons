"""Wi-Fi Router: an access point for Home Assistant, with a web UI."""

import logging
import os
import signal
import sys
import threading

import config
import mqtt_ha
import web
from config import ConfigError
from router import Router

LOG_LEVELS = {"trace": logging.DEBUG, "debug": logging.DEBUG, "info": logging.INFO,
              "notice": logging.INFO, "warning": logging.WARNING, "error": logging.ERROR,
              "fatal": logging.CRITICAL}
log = logging.getLogger("wifi-router")


def main():
    logging.basicConfig(format="[%(asctime)s] %(levelname)s %(message)s", datefmt="%H:%M:%S",
                        level=logging.INFO)
    try:
        cfg = config.load(os.environ.get("OPTIONS_FILE", "/data/options.json"))
    except ConfigError as err:
        log.error(f"Invalid configuration: {err}")
        return 1
    logging.getLogger().setLevel(LOG_LEVELS.get(cfg.log_level, logging.INFO))

    changed = threading.Event()
    router = Router(cfg, data_dir=os.environ.get("DATA_DIR", "/data"), on_change=changed.set)
    stopping = threading.Event()
    signal.signal(signal.SIGTERM, lambda *_: stopping.set())
    signal.signal(signal.SIGINT, lambda *_: stopping.set())

    entities = mqtt_ha.HAEntities(cfg, os.environ.get("APP_VERSION", "dev"))
    try:
        router.start()
    except (ConfigError, RuntimeError, OSError) as err:
        log.error(f"Could not start the access point: {err}")
        router.stop()
        return 1

    # Ingress reaches an app with host networking on the hassio network's
    # gateway address; listening there keeps the UI off the LAN and the Wi-Fi.
    web.serve(router, os.environ.get("INGRESS_HOST", "172.30.32.1"),
              int(os.environ.get("INGRESS_PORT", "8199")))

    broker = mqtt_ha.supervisor_mqtt()
    if broker:
        entities.connect(broker)
    else:
        log.info("No MQTT broker in Home Assistant: no sensors (install the Mosquitto broker app)")

    try:
        while not stopping.is_set():
            router.poll()
            router.supervise()
            entities.publish(router.state())
            changed.clear()
            # Every 30 s, or right away when a client connects or is changed
            for _ in range(30):
                if stopping.wait(1) or changed.is_set():
                    break
    except RuntimeError as err:
        log.error(str(err))
        return_code = 1
    else:
        return_code = 0
    finally:
        log.info("Stopping the access point")
        entities.close()
        router.stop()
    return return_code


if __name__ == "__main__":
    sys.exit(main())

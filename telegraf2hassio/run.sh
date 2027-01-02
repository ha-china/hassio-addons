#!/usr/bin/with-contenv bashio
# ==============================================================================
# Home Assistant Add-on: telegraf2hassio
# Settings are passed to the Python script as environment variables, so that
# values with spaces or special characters (e.g. passwords) arrive intact.
# ==============================================================================

bashio::log.info "Starting Telegraf2Hassio"

MQTT_BROKER=""
if bashio::config.has_value 'mqtt_broker'; then
    MQTT_BROKER=$(bashio::config 'mqtt_broker')
fi

if [[ -z "${MQTT_BROKER}" || "${MQTT_BROKER}" =~ ^(localhost|127\.0\.0\.1)$ ]]; then
    # No broker configured, or "localhost" (the default up to 0.1.4, which
    # relied on host networking): use the MQTT service of Home Assistant,
    # e.g. the Mosquitto broker add-on.
    if ! bashio::services.available 'mqtt'; then
        bashio::exit.nok "No MQTT broker configured, and no MQTT service (e.g. the Mosquitto broker add-on) found"
    fi
    MQTT_HOST=$(bashio::services 'mqtt' 'host')
    MQTT_PORT=$(bashio::services 'mqtt' 'port')
    MQTT_USER=$(bashio::services 'mqtt' 'username')
    MQTT_PASS=$(bashio::services 'mqtt' 'password')
    bashio::log.info "Using the MQTT service at ${MQTT_HOST}:${MQTT_PORT}"
else
    MQTT_HOST="${MQTT_BROKER}"
    MQTT_PORT=1883
    MQTT_USER=""
    MQTT_PASS=""
    if bashio::config.has_value 'mqtt_port'; then
        MQTT_PORT=$(bashio::config 'mqtt_port')
    fi
fi

# Credentials in the configuration take precedence over the service's
if bashio::config.has_value 'mqtt_user'; then
    MQTT_USER=$(bashio::config 'mqtt_user')
    MQTT_PASS=""
    if bashio::config.has_value 'mqtt_pass'; then
        MQTT_PASS=$(bashio::config 'mqtt_pass')
    fi
fi

CALC_RATE=""
if bashio::config.has_value 'calc_rate'; then
    CALC_RATE=$(bashio::config 'calc_rate')
fi

EXPIRE_AFTER=0
if bashio::config.has_value 'expire_after'; then
    EXPIRE_AFTER=$(bashio::config 'expire_after')
fi

CLEANUP_AFTER=0
if bashio::config.has_value 'cleanup_after'; then
    CLEANUP_AFTER=$(bashio::config 'cleanup_after')
fi

export MQTT_HOST MQTT_PORT MQTT_USER MQTT_PASS CALC_RATE EXPIRE_AFTER CLEANUP_AFTER
export TELEGRAF_TOPIC="$(bashio::config 'telegraf_topic')"
export LOG_LEVEL="$(bashio::config 'log_level')"

# exec, so that the script receives SIGTERM when the add-on is stopped
exec /opt/venv/bin/python3 /opt/telegraf2hassio/main.py

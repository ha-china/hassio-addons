# A multi-platform image: the Supervisor builds it for the host's architecture
FROM ghcr.sparkcr.cn/home-assistant/base:3.24

# Passed by the Supervisor when it builds the add-on
ARG BUILD_VERSION=dev

LABEL maintainer="João Loureiro <joaofl@gmail.com>"

ENV LANG=C.UTF-8 \
    ADDON_VERSION=${BUILD_VERSION}

# Python from Alpine, paho-mqtt from PyPI (Alpine still ships 1.6). The venv
# keeps only the requirements: pip is removed once they are installed.
COPY requirements.txt /tmp/
RUN apk add --no-cache python3 \
    && python3 -m venv /opt/venv \
    && /opt/venv/bin/pip install --no-cache-dir --disable-pip-version-check -r /tmp/requirements.txt \
    && /opt/venv/bin/pip uninstall -y -q pip \
    && rm /tmp/requirements.txt

COPY source/ /opt/telegraf2hassio/
COPY run.sh /
RUN chmod a+x /run.sh

CMD [ "/run.sh" ]

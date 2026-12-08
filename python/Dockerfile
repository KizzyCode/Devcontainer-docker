FROM debian:stable-slim AS codex

ENV APT_PACKAGES ca-certificates curl
ENV DEBIAN_FRONTEND noninteractive
RUN apt-get update \
    && apt-get upgrade --yes \
    && apt-get install --yes --no-install-recommends ${APT_PACKAGES}

RUN useradd --system --uid=10000 container
USER container
WORKDIR /tmp

RUN curl --location --tlsv1.2 --output codex-`uname -m`-unknown-linux-musl.tar.gz \
    https://github.com/openai/codex/releases/latest/download/codex-package-`uname -m`-unknown-linux-musl.tar.gz
RUN tar -xvf codex-`uname -m`-unknown-linux-musl.tar.gz


FROM debian:stable-slim

ENV APT_PACKAGES bubblewrap build-essential ca-certificates curl git nano openssh-client python3 python3-pip python3-venv rsync sudo
ENV DEBIAN_FRONTEND noninteractive
RUN apt-get update \
    && apt-get upgrade --yes \
    && apt-get install --yes --no-install-recommends ${APT_PACKAGES} \
    && apt-get autoremove --yes \
    && apt-get clean

RUN useradd --shell=/usr/bin/bash --uid=10000 container \
    && echo 'container ALL=(root) NOPASSWD: /usr/bin/apt, /usr/bin/apt-get' > /etc/sudoers.d/container-apt \
    && chmod 0440 /etc/sudoers.d/container-apt \
    && visudo --check --file=/etc/sudoers.d/container-apt
USER container
WORKDIR /home/container/

COPY --from=codex --chown=0:0 --chmod=u=rwx,g=rx,o=rx /tmp/bin/codex* /usr/bin/

RUN mkdir .config

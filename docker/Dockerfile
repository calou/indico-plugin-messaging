FROM python:3.12-slim-trixie

ENV INDICO_CONFIG="/opt/indico/etc/indico.conf"

USER root

RUN apt-get update && \
	groupadd -r indico && \
	useradd -r -g indico -m -d /opt/indico indico

RUN apt-get -y install git gcc libpq-dev postgresql-client gettext libglib2.0-dev libpango-1.0-0  libpangoft2-1.0-0 libldap2-dev && \
  apt-get clean

COPY docker/uwsgi.ini /etc/uwsgi.ini

WORKDIR /opt/indico

RUN set -ex && \
    mkdir -p --mode=750 /opt/indico/etc && \
    mkdir -p --mode=777 /opt/indico/tmp && \
    mkdir -p --mode=750 /opt/indico/log && \
    mkdir -p --mode=750 /opt/indico/cache && \
    mkdir -p --mode=750 /opt/indico/archive && \
    mkdir -p --mode=750 /opt/indico/static-shared && \
    chown -R indico:indico /opt/indico

# all the installations etc can be done using the unprivileged indico user
USER indico

RUN set -ex && \
  python -m venv .venv && \
  . .venv/bin/activate && \
  pip install --upgrade pip setuptools wheel uwsgi indico


RUN .venv/bin/indico setup create-symlinks /opt/indico

COPY --chown=indico:indico docker/run_indico.sh docker/docker_entrypoint.sh /opt/indico/
RUN chmod 755 /opt/indico/*.sh

COPY --chown=indico:indico . /indico-plugin-messaging
RUN . .venv/bin/activate && \
    pip install /indico-plugin-messaging


ENTRYPOINT ["/opt/indico/docker_entrypoint.sh"]


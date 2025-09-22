import os
import json
import pika
from indico.core.plugins import IndicoPlugin, IndicoPluginBlueprint
from indico.core import signals
from indico.modules.events.registration.models.registrations import Registration
from indico.modules.events.models.events import Event


class MessagingPlugin(IndicoPlugin):
    """Messaging plugin

    Plugin to allows broadcasting Indico events and registrations
    """

    def init(self):
        super().init()
        self.queue_name = "indico"
        self.connect(signals.event.updated, self._event_changed)
        self.connect(signals.event.registration_created, self._registration_created)

    def get_blueprints(self):
        return IndicoPluginBlueprint("indico-plugin-messaging", __name__)

    def _event_changed(self, event: Event, changes, **kwargs):
        self.send_message("event", json.dumps(changes))

    def _registration_created(self, registration: Registration, **kwargs):
        print(registration)

    def send_message(self, routing_key, body):
        host = os.environ.get("RABBITMQ_HOST")
        connection = pika.BlockingConnection(pika.ConnectionParameters(host))
        channel = connection.channel()
        channel.queue_declare(queue=self.queue_name)
        channel.basic_publish(exchange="", routing_key=routing_key, body=body)
        print(body)
        connection.close()

import json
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
        self.connect(signals.event.updated, self._event_changed)
        self.connect(signals.event.registration_created, self._registration_created)

    def get_blueprints(self):
        return IndicoPluginBlueprint("indico-plugin-messaging", __name__)

    def _event_changed(self, event: Event, changes, **kwargs):
        print(event)
        print(json.dumps(changes))

    def _registration_created(self, registration: Registration, **kwargs):
        print(registration)

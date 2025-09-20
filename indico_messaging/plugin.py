import json
from indico.core.plugins import IndicoPlugin, IndicoPluginBlueprint
from indico.core import signals


class MessagingPlugin(IndicoPlugin):
    """Messaging plugin

    Plugin to allows broadcasting Indico events and registrations
    """

    def init(self):
        super().init()
        self.connect(signals.event.updated, self._event_changed)

    def get_blueprints(self):
        return IndicoPluginBlueprint("indico-plugin-messaging", __name__)

    def _event_changed(self, event, changes, **kwargs):
        print(event)
        print(json.dumps(changes))

    def _booking_created(self, event, changes, **kwargs):
        print(event)
        print(json.dumps(changes))

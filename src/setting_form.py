from indico.web.forms.fields import StringField


class SettingsForm(IndicoForm):
    dummy_message = StringField("Dummy Message")

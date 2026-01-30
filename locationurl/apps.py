"""Django config for the LocationURL plugin."""

from django.apps import AppConfig


class LocationURLConfig(AppConfig):
    """Config class for the LocationURL plugin."""

    name = "locationurl"

    def ready(self):
        """This function is called whenever the LocationURL plugin is loaded."""
        ...

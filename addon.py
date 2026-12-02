import time

from interfaces.base_addon import BaseAddon
from .words import greeting

VERSION = "0.2.0"


class Greeting(BaseAddon):
    def activate(self, context):
        context.notify(greeting(VERSION, time.strftime("%H:%M")))

    def deactivate(self):
        pass

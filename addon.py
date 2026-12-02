from interfaces.base_addon import BaseAddon

VERSION = "0.1.0"


class Greeting(BaseAddon):
    def activate(self, context):
        context.notify(f"Hola desde la {VERSION}")

    def deactivate(self):
        pass

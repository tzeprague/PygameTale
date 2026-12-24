class EventManager:
    def __init__(self):

        self.listeners = {}

    def emit(self, event_name, *args, **kwargs):
        for callback in self.listeners.get(event_name, [])[:]:
            callback(*args, **kwargs)

    def subscribe(self, event_name, callback):
        self.listeners.setdefault(event_name, []).append(callback)

    def unsubscribe(self, event_name, r_callback):
        callbacks = self.listeners.get(event_name, [])

        if not callbacks:
            return

        if r_callback in callbacks:
            callbacks.remove(r_callback)


event_manager = EventManager()

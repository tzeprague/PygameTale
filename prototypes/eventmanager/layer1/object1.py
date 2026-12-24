from game_files.game_scripts.core.event_manager import event_manager


class Door:
    def __init__(self, eventmanager):
        self.event_manager = eventmanager

        self.event_manager.subscribe("click", self.open)
        self.event_manager.subscribe("hello!", self.doormaxx)

    def open(self):
        print("door unlocked")
        self.event_manager.unsubscribe("click")
        self.event_manager.subscribe("click", self.explode)

    def explode(self):
        print("die")

    def doormaxx(self, name, colour):
        print(name, colour)


door = Door(event_manager)

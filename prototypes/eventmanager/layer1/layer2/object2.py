from game_files.game_scripts.core.event_manager import event_manager


class Switch:
    def __init__(self, eventmanager):
        self.event_manager = eventmanager

    def click(self):
        self.event_manager.emit("click")

    def clickbutworse(self):
        self.event_manager.emit("hello!", "red", colour="cheese")


switch = Switch(event_manager)

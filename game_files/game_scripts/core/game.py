
from game_files.game_scripts.core.input_controller import input_manager
from game_files.game_scripts.core.flag_manager import flag_manager
from game_files.game_scripts.core.event_manager import event_manager


class GameController:
    def __init__(self, event_controller, flag_controller, input_controller):
        self.event_manager = event_controller
        self.flag_manager = flag_controller
        self.input_controller = input_controller
        self.dt = 0

    def update(self, events, dt):
        self.dt = dt

        self.flag_manager.update()
        self.input_controller.update(events)


game_controller = GameController(
    event_controller=event_manager,
    flag_controller=flag_manager,
    input_controller=input_manager
    )


def update_game(window, dt, events):
    game_controller.update(events, dt)

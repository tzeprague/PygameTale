import pygame
import json
from pathlib import Path
pygame.init()


def input_allocation(arg):
    match arg:
        case "test":
            print("Test key works.")


class InputsManager:
    def __init__(self):
        self.file = Path(__file__).parent.parent.parent / "data" / "core_files" / "inputs.json"
        self.inputs = {}
        self.shadow_inputs = {}
        self.dirty = False
        self.load_inputs()

    def load_inputs(self):
        try:
            with open(self.file, "r") as json_file:
                inputs = json.load(json_file)

        except json.decoder.JSONDecodeError:
            print(f"File \"{self.file}\" does not contain valid json data.")
            inputs = {}

        except FileNotFoundError:
            print(f"File \"{self.file}\" does not exist.")
            inputs = {}

        self.inputs = inputs
        self.shadow_inputs = self.inputs.copy()

    def overwrite_input(self, old_key, new_key):
        try:
            old_key_data = self.inputs.get(old_key)
            callback = old_key_data["callback"]
            held = old_key_data["held"]
            if callback is None:
                print(f"Callback does not exist for \"{old_key}\"")
                return
            if held is None:
                print(f"Hold does not exist for \"{old_key}\"")
                return
            self.inputs.pop(old_key)
            self.inputs.update({
                new_key: {
                    "callback": callback,
                    "held": held
                }
            })

            self.dirty = True

        except TypeError:

            print(f"\"{old_key}\" does not exist.")

        except KeyError:

            print(f"\"{old_key}\" does not contain valid data.")

    def write_inputs(self):

        with open(self.file, "w") as json_file:

            inputs = self.inputs

            json.dump(inputs, json_file, indent=4)

        self.shadow_inputs = self.inputs.copy()
        self.dirty = False

    def update(self, events):

        def data_removal(key):
            print(f"{key} is missing data, being removed...")
            self.inputs.pop(key)

        keys_pressed = pygame.key.get_pressed()

        for input_key in list(self.inputs.keys()):
            try:
                try:
                    key_code = pygame.key.key_code(input_key)

                except ValueError:
                    print("Key code is invalid.")
                    data_removal(input_key)
                    continue

                except TypeError:
                    print("Key code is invalid.")
                    data_removal(input_key)
                    continue

                key_input = self.inputs.get(input_key)
                if "callback" in key_input:

                    if "held" in key_input:
                        held = key_input["held"]
                        if held:
                            if keys_pressed[key_code]:
                                input_allocation(key_input["callback"])
                        else:
                            for event in events:
                                if event.type == pygame.KEYDOWN:
                                    if event.key == key_code:
                                        input_allocation(key_input["callback"])
                    else:
                        data_removal(input_key)
                else:
                    data_removal(input_key)
            except TypeError:
                print("Error occurred due to missing data within key.")

        self.dirty = (self.shadow_inputs != self.inputs)


input_manager = InputsManager()

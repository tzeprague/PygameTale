import json
from pathlib import Path


class FlagManager:
    def __init__(self):
        self.file = Path(__file__).parent.parent.parent / "data" / "core_files" / "flags.json"
        self.persistent_flags = {}
        # persistent flags but it shadows, ie it's a copy for comparison
        self.shadow_flags = {}
        self.temp_flags = {}
        self.dirty = False

        self.load_persistent_flags()

    def update(self):

        self.dirty = (self.persistent_flags != self.shadow_flags)

    def load_persistent_flags(self):

        try:
            with open(self.file, "r") as json_file:
                persistent_flags = json.load(json_file)

        except json.decoder.JSONDecodeError:
            print(f"File \"{self.file}\" does not contain valid json data.")
            persistent_flags = {}

        except FileNotFoundError:
            print(f"File \"{self.file}\" does not exist.")
            persistent_flags = {}

        self.persistent_flags = persistent_flags
        self.shadow_flags = self.persistent_flags.copy()

        self.dirty = False

    def write_to_persistent_flag(self, flag_name, new_value):
        self.persistent_flags[flag_name] = new_value

        self.dirty = True

    def set_temporary_flag(self, flag_name, new_value):
        self.temp_flags[flag_name] = new_value

    def write_dirty_flags(self):

        # only applicable to persistent flags
        if self.persistent_flags != {} and self.dirty:
            with open(self.file, "w") as json_file:
                json.dump(self.persistent_flags, json_file, indent=4)
            self.shadow_flags = self.persistent_flags.copy()
            self.dirty = False
        else:
            if self.dirty:
                print("Persistent flags do not contain required data for overwrite.")
            else:
                print("The persistent flags do not need to overwrite.")

    def pull_temp_flags(self):
        return self.temp_flags.copy()

    def pull_persistent_flags(self):
        return self.persistent_flags.copy()


flag_manager = FlagManager()




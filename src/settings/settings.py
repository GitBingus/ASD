import json
from pathlib import Path
from typing import Any
from ..gui.gui import *

# settings.json sits in the project root (ASD/), two levels above this file's folder
SETTINGS_PATH = Path(__file__).resolve().parents[2] / "settings.json"
DEFAULT_SETTINGS = {
    "theme": "Dark",
    "font": {
        "font-family": "Helvetica",
        "font-size": 14
    },
    "useScreenDimsForWH": True,
    "dims": [1280, 720],
}

class Handler:
    filename = SETTINGS_PATH


class Read(Handler):
    def read(self) -> Any:
        with open(self.filename, "r", encoding="utf-8") as f:
            return json.load(f)


class Write(Handler):
    def write(self, data: Any) -> bool:
        with open(self.filename, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=4)

        return True


    def setDefaults(self) -> bool:
        return self.write(DEFAULT_SETTINGS)
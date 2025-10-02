import platform
import os
import json
from typing import Any


class Config:

    def __init__(self):
        if platform.system() == 'Windows':
            self.base_dir = os.path.join(os.getenv('APPDATA'), "QuickHost")
        elif platform.system() == 'Darwin':  # macOS
            self.base_dir = os.path.expanduser(f'~/Library/Application Support/QuickHost')
        elif platform.system() == 'Linux':
            self.base_dir = os.path.expanduser(f'~/.local/share/QuickHost')
        os.makedirs(self.base_dir, exist_ok=True)
        if os.path.exists(os.path.join(self.base_dir, 'config.json')):
            self._config =  json.loads(self.read_file(os.path.join(self.base_dir, 'config.json')))
        else:
            os.makedirs(os.path.join(self.base_dir, "SharedFiles"), exist_ok=True)
            self._config = {"ngrok_auth_token": "", "file_sharing_path": os.path.join(self.base_dir, "SharedFiles")}


    @staticmethod
    def read_file(path: str) -> str:
        with open(path, 'r') as file:
            return file.read()


    def write_file(self, name: str, content: str):
        with open(os.path.join(self.base_dir, name), 'w') as file:
            file.write(content)

    def get_config(self) -> dict[str, Any]:
        return self._config

    def update_config(self, key: str, value: Any):
        self._config[key] = value
        self.write_file('config.json', json.dumps(self._config, indent=4))
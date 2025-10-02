import os

from config import Config


class FileManager:
    def __init__(self, config: Config):
        self.path = config.get_config()["file_sharing_path"]
        self.files = []
        self.curate_files()

    def curate_files(self):
        index = 0
        for file in self.list_files():
            index += 1
            file_path = os.path.join(self.path, file)
            if os.path.isfile(file_path):
                self.files.append({
                    "ID": index,
                    "name": file,
                    "path": file_path,
                })
        return self.files

    def list_files(self):
        return os.listdir(self.path)

    @staticmethod
    def get_upload_cmd(filename: str, tunnel_url: str) -> str:
        return f'curl -F "file=@{filename}" https://{tunnel_url}/{filename}'

    @staticmethod
    def get_download_cmd(filename: str, tunnel_url: str) -> str:
        return f'curl -O https://{tunnel_url}/{filename}'

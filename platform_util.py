import os
import subprocess
import platform


class PlatformUtil:


    @staticmethod
    def get_platform_name():
        return platform.system()

    @staticmethod
    def open_folder(path: str):
        if platform.system() == 'Windows':
            os.startfile(path)
        elif platform.system() == 'Darwin':  # macOS
            subprocess.run(['open', path])
        elif platform.system() == 'Linux':
            subprocess.run(['xdg-open', path])
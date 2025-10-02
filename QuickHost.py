from config import Config
from file_manager import FileManager
from ngrok import NgrokProvider
from platform_util import PlatformUtil

if "__main__" == __name__:
    config = Config()
    ngrok = NgrokProvider(config)
    file_manager = FileManager(config)
    print(ngrok.get_tunnel("http"))
    PlatformUtil.open_folder(config.get_config()["file_sharing_path"])
    if file_manager.files != [{}]:
        print(file_manager.files)
        for file in file_manager.files:
            print(f"[{file['ID']}] - {file['name']}")
        input("Enter the ID of the file you want to share and press Enter: ")
        file_id = input("File ID: \n").strip()
        selected_file = next((file for file in file_manager.files if file["ID"] == file_id), None)
        if selected_file:
            print("Upload Command:")
            print(FileManager.get_upload_cmd(selected_file["path"], ngrok.get_tunnel("http").replace("http://", "").replace("https://", "")))
            print("Download Command:")
            print(FileManager.get_download_cmd(selected_file["name"], ngrok.get_tunnel("http").replace("http://", "").replace("https://", "")))
        else:
            print("Invalid file ID.")
    else:
        print("No files found in the shared directory.")
        while file_manager.files == [{}]:
            file_manager.curate_files()
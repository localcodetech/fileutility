


import os
import shutil

def main():
    print()

def youtube_downloader():
    import yt_dlp
    url = input(" enter URL here: \n")
    yt_options = {
        'format': 'best',
        'cookiefile': 'youtube_cookies.txt',
         'nocheckcertificate': True
    }
    try:
        with yt_dlp.YoutubeDL(yt_options) as stream:
            stream.download(url_list=[url])
            print("files downloaded successfully")
    except Exception as e:
        print(f"{e}...\n sorry DOWNLOAD FAILED ...")
     
        current_path = os.path.curdir
        root_folder = os.path.expanduser("~/Downloads")
        list_dir = os.listdir(current_path)
        for downloaded_file in list_dir:
            if downloaded_file.endswith((".mkv", ".mp4", ".avi", ".mov", ".wmv", ".flv", ".webm")):
                shutil.move(src=f"{current_path}/{downloaded_file}", dst=root_folder)
                print("downloaded file has been moved to Root Downloads Folder")
            else:
                print("no new video file downloaded")



if __name__ == "__main__":
    main()
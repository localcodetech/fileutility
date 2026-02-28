

import os
import shutil


def main():
    print(" Organising your Download folder for you. please wait ")


def sorting_operations_Downloads():

    

    
    
    path = os.path.expanduser("~/Downloads")
    downloads  =os.listdir(path)
    # print(downloads)

    for file in downloads:
            if file.endswith((".mkv", ".mp4", ".avi", ".mov", ".wmv", ".flv", ".webm")):
                # print(file, "Moved Successfully")
                try:
                    shutil.move(src=f"{path}/{file}", dst=f"{path}/MOVIES_FILES")
                except (FileExistsError, FileNotFoundError) as e:
                    print(e)
            elif file.endswith((".mp3", ".wav", ".aac", ".ogg", ".flac", ".m4a")):
                # print(file, "Moved Successfully")
                try:
                    shutil.move(src=f"{path}/{file}", dst=f"{path}/MUSIC_FILES")
                except (FileExistsError, FileNotFoundError) as e:
                    print(e)

            elif  file.endswith((".zip", ".iso", ".msi", ".dmg", ".exe", ".rar", "7z")):
                # print(file, "Moved Successfully")
                try:
                    shutil.move(src=f"{path}/{file}", dst=f"{path}/SOFTWARE_FILES")
                except (FileExistsError, FileNotFoundError) as e:
                    print(e)
            elif file.endswith((".pdf", ".txt", ".csv", ".docx", ".xlsx", ".pptx", ".odt")):
                # print(file, "move successfully")
                try:
                    shutil.move(src=f"{path}/{file}", dst=f"{path}/DOCUMENT_FILES")
                except (FileExistsError, FileNotFoundError) as e:
                    print(e)
            elif file.endswith((".jpg", ".jpeg", ".png", ".gif", ".bmp", "webp", ".tiff", ".svg")):
                try:
                    shutil.move(src=f"{path}/{file}", dst=f"{path}/PICTURE_FILES")
                except (FileExistsError, FileNotFoundError) as e:
                    print(e)
            

    return "Files Movies Successfully"



if __name__ == "__main__":
    main()
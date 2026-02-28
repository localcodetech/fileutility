



import os


def main():
    print("my task to create folder in Root download folder \n")
    

def file_sorter():

    root_downloads_folder = os.path.expanduser("~/Downloads")
    path = os.listdir(root_downloads_folder)

    
    try:
        if "MOVIE_FILES" not in path:
            movie = os.mkdir(f"{root_downloads_folder}/MOVIES_FILES")
        else:
            return "movie folder exist"
            
        if "MUSIC_FILES" not in path:
            music = os.mkdir(f"{root_downloads_folder}/MUSIC_FILES")
        else:
            return "music folder found"
        
        if "DOCUMENT_FILES" not in path:
            document = os.mkdir(f"{root_downloads_folder}/DOCUMENT_FILES")
        else:
            return "document folder found"
        if "SOFTWARE_FILES" not in path:
            software = os.mkdir(f"{root_downloads_folder}/SOFTWARE_FILES")
        else:   
            return "software  folder found "
        
        if "PICTURE_FILES" not in path:
            picture = os.mkdir(f"{root_downloads_folder}/PICTURE_FILES")
        else:
            return "picture folder found"
            
    except (FileExistsError):
        return "file exist"
    
    return movie ,music, document, software, picture


if __name__ == "__main__":
    main()




import sys

from os_utility import working_with_debian_os, working_with_windows_os
from os_checker import operating_system_checker
from youtube_downloader import youtube_downloader
from sorting_module import sorting_operations_Downloads
from folder_creating import file_sorter
from listing_folder_files import file_folder_scanner


def main():
    
    header = f"*"*10 + " QuickFile Utility " + "*"*10

    message = input(
        f"\n{header}\n"
        "1: scan files \n"
        "2: Sort files in Download folder\n"
        "3: Youtube Downloader\n"
        "select option to continue or 'n' to exit program: \n"
    ).strip().lower()

    match message:
        case "n":
            sys.exit()
        case "1":
            return file_folder_scanner()
        case "2":
            file_sorter()
            
            sorting_operations_Downloads()
            return "operation done successfuly"
        case "3":
            return downloader_files()
        case _:
            return "invalid user choice! "
        





def downloader_files():

    check = operating_system_checker()
    first_time_installer = input(
        "\nFirst time installer: \n"
        "[y]es or [n]o"
        "type 'y' or 'n' to continue\n"
    ).strip().lower()


    match check:
        case "Computer is a Debian OS(Ubuntu)":
            if first_time_installer in ["yes", "y"]:
                 working_with_debian_os()
                 youtube_downloader()
                 print()
            else:
                youtube_downloader()
            

           

        case "Computer is Windows":
            if first_time_installer in ["yes", "y"]:
                working_with_windows_os
                youtube_downloader
            else:
                youtube_downloader()




if __name__ == "__main__":
    main()
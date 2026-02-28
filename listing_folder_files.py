




import os


def main():

    print()




def file_folder_scanner():

    messge = input (
        "\nselect the ROOT folder you want to scan it's content\n"
        "1: Documents\n"
        "2: Downloads \n"
        "3: Videos\n"
        "4: Pictures\n"
    )

    match messge:
        case "1":
            path = os.path.expanduser("~/Documents")
            scan = os.listdir(path)
            for file in scan:
                print(file)
        case "2":
            path = os.path.expanduser("~/Downloads")
            scan = os.listdir(path)
            for file in scan:
                print(file)
        case "3":
            path = os.path.expanduser("~/Videos")
            scan = os.listdir(path)
            for file in scan:
                print(file)
        case "4":
            path = os.path.expanduser("~/Pictures")
            scan = os.listdir(path)
            for file in scan:
                print(file)
        case _:
            return "invalid user choice"
        



if __name__ == "__main__":
    main()
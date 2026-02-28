



import sys


def main():
    print()

def operating_system_checker():

    check = sys.platform
    if check == "linux":
        return "Computer is a Debian OS(Ubuntu)"
    
    elif check == "win32":
        return "Computer is Windows"

    elif check =="darwin":
        return "computer is a MacOS"
    
    return check




if __name__ == "__main__":
    main()
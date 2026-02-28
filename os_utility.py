


import shutil
import subprocess


def main():
    print()


def working_with_debian_os():

    print("Please wait while we update & upgrade US OS ....")
    command = ["sudo", "apt", "update"]
    command_2 = ["sudo","apt", "upgrade", "-y"]
    subprocess.run(command)
    subprocess.run(command_2)
   
   


    ffmpeg =shutil.which("ffmpeg")
    if ffmpeg == True:
        print("ffmpeg is Found on Pc Skipping to next Dependencies .\n")
    else:
        subprocess.run(["sudo", "apt", "install", "ffmpeg"])
        print("ffmpeg installed successfully")
    


    ytdlp = shutil.which("yt-dlp")
    if ytdlp == True:
        print("Proceeding to next ...\n")
    else:
        command_3 = ["sudo","add-apt-repository","https://github.com", "ppa:tomtomtom/yt-dlp"]
        subprocess.run(command_3)
        subprocess.run(["sudo", "apt", "update"])
        subprocess.run(["sudo", "apt", "install", "yt-dlp"])

    


def working_with_windows_os():
    ffmpeg =shutil.which("ffmpeg")
    if ffmpeg == True:
        print("ffmpeg is Found on Pc Skipping to next Dependencies .\n")
    else:
        print("installing ffmpeg .... .")
        subprocess.run(["winget", "install", "ffmpeg"])
        print("ffmpeg installed successfully")
    
    ytdlp = shutil.which("yt-dlp")
    if ytdlp == True:
        print("Proceeding to next ...\n")
    else:
        subprocess.run(["winget", "install", "yt-dlp"])




if __name__ == "__main__":
    main()
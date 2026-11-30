import os
import shutil
import datetime
import schedule
import time

source_dir = "/home/user/Pictures/Screenshots"
destination_dir = "/home/user/Pictures/backups"

#defining function and its parameters
def copy_folder_to_directory(source, destination):
    today = datetime.date.today()
    dest_dir = os.path.join(destination, str(today))

    try:
        shutil.copytree(source, dest_dir)
        print(f"copied to: {dest_dir}")

    except FileExistsError:
        print(f"Folder already exists in: {destination}")

schedule.every().week.at("8:15").do(lambda: copy_folder_to_directory(source_dir, destination_dir)) #function to delay execution

copy_folder_to_directory(source_dir, destination_dir)

# this loop allows the scheduling to work. It wouldn't work without run_pending()
while True:
    schedule.run_pending()
    time.sleep(60) # it stops the program for 60 seconds every time it runs (to not use unnecessary RAM memory).
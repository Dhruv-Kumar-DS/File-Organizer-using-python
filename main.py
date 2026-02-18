import os
import shutil

# folder paths you want to organize
FOLDER_PATH = os.getcwd() # current working directory

# file type mapping 
FILE_TYPES = {
    'Images': ['.jpg', '.jpeg', '.png', '.gif', '.bmp'],
    'Documents': ['.pdf', '.docx', '.txt', '.xlsx', '.pptx'],
    'Audio': ['.mp3', '.wav', '.aac'],
    'Videos': ['.mp4', '.avi', '.mkv'],
    'Archives': ['.zip', '.rar', '.tar.gz'],
    'scripts': ['.js', '.html', '.css'],
    'text_files': ['.txt', '.md', '.log'],
    'exefiles': ['.exe', '.msi', '.bat']
}

# create folders if they don't exist
for folder in FILE_TYPES.keys(): # create folder for each file type 
    folder_path = os.path.join(FOLDER_PATH, folder)
    if not os.path.exists(folder_path):     # os.path.exists() checks if the folder already exists
        os.makedirs(folder_path)

# organize files
for file in os.listdir(FOLDER_PATH): # list all files in the folder
    file_path = os.path.join(FOLDER_PATH, file)
    
    # skip folders
    if os.path.isdir(file_path):
        continue

    # get file extension
    # print(os.path.splitext(file)) # prints the file name and extension as a tuple
    file_ext = os.path.splitext(file)[1].lower() # os.path.splitext() splits the file name and extension

    for folder, extensions in FILE_TYPES.items():
        if file_ext in extensions:
            shutil.move(file_path, os.path.join(FOLDER_PATH, folder, file)) # move the file to the corresponding folder

print("Files organized successfully✅")
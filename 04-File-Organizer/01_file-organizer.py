import os
import shutil


# Folder path you want to organize
folder_path = os.getcwd()  # Current working directory


# File type mapping
file_types = {
    'Images': ['.jpg', '.jpeg', '.png', '.gif', '.bmp'],
    'Documents': ['.pdf', '.docx', '.txt', '.xlsx', '.pptx', '.csv'],
    'Audio': ['.mp3', '.wav', '.aac'],
    'Video': ['.mp4', '.avi', '.mkv'],
    'Archives': ['.zip', '.rar', '.tar', '.gz'],
    'Scripts': ['.js', '.html', '.css', '.sh', '.bat'],
    'Applications': ['.exe', '.msi', '.apk']
}

# Create folders if they don't exist
for folder in file_types.keys():    # create folders for each file type category
    folder_dir = os.path.join(folder_path, folder)
    if not os.path.exists(folder_dir):  # os.path.exists() checks if the folder already exists
        os.makedirs(folder_dir)


# Organize files into respective folders
for file in os.listdir(folder_path):
    file_path = os.path.join(folder_path, file)

    # skip folders
    if os.path.isdir(file_path):
        continue

    # Get file extension
    print(os.path.splitext(file))
    file_ext = os.path.splitext(file)[1].lower()  # Get the file extension and convert to lowercase

    for folder, extensions in file_types.items():
        if file_ext in extensions:
            shutil.move(file_path, os.path.join(folder_path, folder, file))  # Move the file to the respective folder
            break  # Break the loop once the file is moved


print("Files organized successfully!")
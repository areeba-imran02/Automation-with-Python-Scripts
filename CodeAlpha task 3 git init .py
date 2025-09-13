
#TASK 3: Task Automation with Python Scripts
# Automate a small, real-life repetitive task.

import os
import shutil

# Define folder paths (on Desktop)
source_folder = 'C:/Users/Areeba/Desktop/source'
destination_folder = 'C:/Users/Areeba/Desktop/Destination'

# Create destination folder if it does not exist
if not os.path.exists(destination_folder):
    os.makedirs(destination_folder)
    print(f" Created folder {destination_folder}")
moved_count = 0

# Loop through all files in source folder
for file_name in os.listdir(source_folder):

    # Only process .jpg files (case-insensitive)

    if file_name.lower().endswith('.jpg'):
        source_path = os.path.join(source_folder, file_name)
        destination_path = os.path.join(destination_folder, file_name)

        # Move the file from source to destination
        shutil.move(source_path, destination_path)
        print(f"Moved {file_name} to {destination_folder}")
        moved_count += 1

# Print the result
if moved_count == 0:
    print("No '.jpg' files found in the source folder.")
else:
    print(f"Successfully moved {moved_count} image(s).")

# Optional: open the destination folder automatically
os.startfile(destination_folder)


#Why only .jpg?

"""".jpg is a very common image file extension.
Sometimes people want to move only JPEG images, so the code filters 
files by that extension.
It helps avoid moving other file types 
(like .png, .txt, etc.) accidentally."""
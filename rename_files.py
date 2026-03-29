import os

folder_path = input("Enter folder path: ")
prefix = input("Enter prefix to add: ")

if not os.path.isdir(folder_path):
    print("Invalid folder path")
else:
    for file in os.listdir(folder_path):
        old_path = os.path.join(folder_path, file)

        if os.path.isfile(old_path):
            new_name = prefix + file
            new_path = os.path.join(folder_path, new_name)
            os.rename(old_path, new_path)

    print("Files renamed successfully.")

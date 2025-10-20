import os
import shutil

def move_images(src_folder, dest_folder):
    if not os.path.exists(dest_folder):
        os.makedirs(dest_folder)

    for file in os.listdir(src_folder):
        if file.endswith(".jpg"):
            shutil.move(os.path.join(src_folder, file), os.path.join(dest_folder, file))
            print(f"Moved: {file}")

    print("\n✅ All .jpg files moved successfully!")

# Example usage:
move_images("C:/Users/Abhishek/Desktop/source_folder", "C:/Users/Abhishek/Desktop/destination_folder")

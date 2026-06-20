#!/usr/bin/env python3
"""
Image File Organizer
--------------------
A Python automation script that scans a source folder for image files with the
'.jpg' extension and moves them to a destination folder.

Author: Naveena C B
Task: CodeAlpha Python Programming Internship Task 3
"""

import os
import shutil

def organize_images():
    print("=" * 60)
    print("                IMAGE FILE ORGANIZER")
    print("=" * 60)
    print("This script moves all '.jpg' images from a source folder")
    print("to a destination folder. Press Enter to use the default paths.")
    print("-" * 60)

    # 1. Prompt user for source and destination directories with sensible defaults
    source_dir = input("Enter the source folder path [default: source_images]: ").strip()
    if not source_dir:
        source_dir = "source_images"

    dest_dir = input("Enter the destination folder path [default: destination_images]: ").strip()
    if not dest_dir:
        dest_dir = "destination_images"

    print("-" * 60)

    try:
        # 2. Check if the source folder exists
        if not os.path.exists(source_dir):
            print(f"Error: The source folder '{source_dir}' does not exist.")
            print("Please create the folder or check the path and try again.")
            return

        # Ensure that the source path is actually a directory
        if not os.path.isdir(source_dir):
            print(f"Error: The path '{source_dir}' is not a directory.")
            return

        # 3. Create the destination folder if it does not exist
        if not os.path.exists(dest_dir):
            print(f"Destination folder '{dest_dir}' not found. Creating it...")
            os.makedirs(dest_dir)
            print(f"Created folder: '{dest_dir}'")

        # 4. Scan the source folder for files ending with '.jpg'
        # We perform a case-insensitive check to catch both '.jpg' and '.JPG'
        all_files = os.listdir(source_dir)
        jpg_files = []
        for file in all_files:
            file_path = os.path.join(source_dir, file)
            # Only consider files (skip directories) that end with '.jpg'
            if os.path.isfile(file_path) and file.lower().endswith('.jpg'):
                jpg_files.append(file)

        # 5. Handle case where no .jpg files are found
        if not jpg_files:
            print(f"No '.jpg' files found in the source folder '{source_dir}'.")
            print("No files were moved.")
            return

        print(f"Found {len(jpg_files)} '.jpg' file(s) in '{source_dir}'. Starting transfer...")
        print("-" * 60)

        # 6. Move files and display the names of the files that were moved
        moved_count = 0
        for file_name in jpg_files:
            source_file = os.path.join(source_dir, file_name)
            destination_file = os.path.join(dest_dir, file_name)

            # Move the file from source to destination
            shutil.move(source_file, destination_file)
            moved_count += 1
            print(f"[{moved_count}] Moved: {file_name} -> {dest_dir}/")

        # 7. Print a success message after all files have been moved
        print("-" * 60)
        print("SUCCESS: All '.jpg' files have been successfully organized!")
        print(f"Total files moved: {moved_count}")
        print("=" * 60)

    # 8. Include exception handling to prevent crashes
    except PermissionError:
        print("Error: Permission denied. Please check your read/write permissions for the folders.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

if __name__ == "__main__":
    organize_images()

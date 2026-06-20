# 📂 Image File Organizer

## CodeAlpha Python Programming Internship - Task 3

### Project Title

**Image File Organizer**

---

## Description

The Image File Organizer is a Python automation script that automatically organizes image files by moving all `.jpg` files from a source directory to a destination directory. If the destination folder does not exist, the script creates it automatically. This project demonstrates the use of Python's file handling and automation capabilities.

---

## Features

* Automatically creates the destination folder if it does not exist.
* Scans the source folder for `.jpg` files.
* Supports case-insensitive extensions (`.jpg`, `.JPG`).
* Moves image files safely using the `shutil` module.
* Displays the names of moved files.
* Provides a summary after completion.
* Includes exception handling for missing folders and permission errors.
* Allows users to specify custom folder paths.

---

## Technologies Used

* Python 3

### Modules Used

* `os`
* `shutil`

---

## Concepts Used

* File Handling
* Path Manipulation
* Loops
* If-Else Statements
* Exception Handling
* Console Input and Output

---

## Algorithm

1. Start the program.
2. Ask the user for source and destination folders.
3. Use default folders if no input is provided.
4. Verify that the source folder exists.
5. Create the destination folder if necessary.
6. Scan the source folder.
7. Find files ending with `.jpg`.
8. Move image files to the destination folder.
9. Display the names of moved files.
10. Print the total number of files transferred.
11. End the program.

---

## Folder Structure

```text
IMAGE_FILE_ORGANIZER/
│
├── file_organizer.py
├── source_images/
│   ├── image1.jpg
│   ├── image2.jpg
│   └── image3.jpg
│
├── destination_images/
│
└── README.md
```

---

## Sample Input

```text
Enter source folder (Press Enter for default): source_images

Enter destination folder (Press Enter for default): destination_images
```

---

## Sample Output

```text
Moved: image1.jpg
Moved: image2.jpg
Moved: image3.jpg

Successfully moved 3 image files.

All JPG files have been organized successfully!
```

---

## How to Run

Open Terminal or Command Prompt and execute:

```bash
python file_organizer.py
```

or

```bash
py file_organizer.py
```

---

## Project Structure

```text
IMAGE_FILE_ORGANIZER/
│
├── file_organizer.py
├── source_images/
├── destination_images/
└── README.md
```

---

## Author

**Naveena C B**

CodeAlpha Python Programming Internship

Task 3 – Image File Organizer

---

## Conclusion

This project demonstrates how Python can be used to automate repetitive file management tasks. It highlights the use of file handling, loops, conditional statements, and exception handling to create a practical and user-friendly automation utility.

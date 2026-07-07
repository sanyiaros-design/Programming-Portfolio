# File Organizer

## Description

This project automatically organizes files into folders based on their file extensions. It also checks for duplicate files using SHA-256 hashes and moves duplicate files into a separate folder.

## Features

* Organizes files by file extension.
* Creates destination folders automatically if they do not exist.
* Detects duplicate files using SHA-256 hashing.
* Moves duplicate files into a dedicated **Duplicates** folder.
* Displays how many files are stored in each folder.
* Continuously monitors the source folder.

## Technologies

* Python 3
* os
* shutil
* hashlib
* time

## How to Use

1. Open the project in Visual Studio Code.
2. Edit the source and destination folder paths in the Python file.
3. Run the program.
4. Place files into the source folder.
5. The program will automatically organize the files.

## Author

Created by Sanyi as a Python portfolio project.

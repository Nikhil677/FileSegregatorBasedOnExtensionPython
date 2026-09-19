# File Segregator Based on Extension (Python)

A simple Python script that organizes files in a directory by file extension. It scans a selected folder, creates subfolders for each extension, and moves matching files into their respective folders.

## Overview

This project is useful when a folder contains mixed file types such as images, documents, videos, archives, and Python scripts. Instead of manually sorting files, the script automatically places them into extension-based directories.

## Features

- Detects file extensions automatically
- Creates destination folders based on file types
- Moves files without changing their names
- Works with nested or mixed file collections in a target directory
- Simple command-line usage

## Requirements

- Python 3.x
- A folder containing files to be organized

## Usage

Run the script from the terminal:

```bash
python file_segregator.py <directory_path>
```

Example:

```bash
python file_segregator.py /path/to/downloads
```

The script will:

1. Read all files in the given folder
2. Get each file's extension
3. Create a folder for that extension if it does not already exist
4. Move the file into the matching folder

## Example

Before:

```text
Downloads/
├── notes.pdf
├── image.png
├── photo.jpg
├── script.py
└── archive.zip
```

After running the script:

```text
Downloads/
├── .pdf/
│   └── notes.pdf
├── .png/
│   └── image.png
├── .jpg/
│   └── photo.jpg
├── .py/
│   └── script.py
├── .zip/
│   └── archive.zip
```

## Project Structure

```text
FileSegregatorBasedOnExtensionPython/
├── README.md
├── file_segregator.py
├── other project files...
```

## Notes

- The script is designed to keep the project lightweight and easy to use.
- You can customize the logic to ignore specific files or handle extensions differently.
- If you want to modify the behavior, update the file-extension mapping logic in the script.

## Contributing

Contributions are welcome. If you improve the script or add new features, feel free to fork the repository and submit a pull request.

## Author

Built as a Python utility for automatic file organization based on file extension.

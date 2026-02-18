# 📂 Python File Organizer

A simple Python script that automatically organizes files in the current working directory into categorized folders based on file extensions.

## 🚀 Features

- Automatically creates folders if they don't exist
- Sorts files into categories like:
  - Images
  - Documents
  - Audio
  - Videos
  - Archives
  - Scripts
  - Text Files
  - Executable Files
- Uses built-in Python modules (`os`, `shutil`)
- Works on the current working directory

## 🛠 Technologies Used

- Python 3.x
- os module
- shutil module

## 📁 How It Works

1. The script scans the current directory.
2. It checks each file’s extension.
3. It creates folders (if not already created).
4. It moves files into their respective folders.

## ▶️ How to Run

1. Make sure Python is installed.
2. Place the script inside the folder you want to organize.
3. Open terminal in that folder.
4. Run:

```bash
python filename.py

After running, your files will be automatically organized.

📌 Example

Before:

file.jpg
document.pdf
song.mp3
video.mp4

After:

Images/file.jpg
Documents/document.pdf
Audio/song.mp3
Videos/video.mp4

👨‍💻 Author

Your Dhruv kumar


📄 License

This project is open-source and free to use.
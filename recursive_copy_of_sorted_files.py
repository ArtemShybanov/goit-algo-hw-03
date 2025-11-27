"""
This function leverage recursive for exploring input directory content 
(as well as all nested dirs), recognize file types in it and move their copies
to new output directory destination.
"""

from shutil import copy
from pathlib import Path

# ----- CREATE TEST DIRECTORY -----

test_dir_tree = {
    "docs": ["report1.docx", "report2.docx", "notes.txt"],
    "images": {
        "": ["photo1.jpg", "photo2.png"],
        "icons": ["icon1.svg", "icon2.svg"]
    },
    "code": {
        "": ["main.py", "utils.py"],
        "old": ["legacy.c", "legacy.h"],
        "empty_dir": []
    },
    "archives": {
        "": ["data.zip", "backup.tar.gz"],
        "raw": ["data2.zip"]
    },
    "audio": {
        "": ["sound1.mp3", "sound2.wav"],
        "voice": ["voice1.ogg"]
    },
    "misc": ["README", ".hiddenfile", "config.json", "data.csv"],
    "root_files": ["file1.txt", "file2.md", "script.sh"]
}

root = "test_dir"

# Create a function to populate test directory structure in current folder
def create_test_dir(base: str, structure: list | dict):
    path = Path(base)
    path.mkdir(parents=True, exist_ok=True)


    if isinstance(structure, list):
        for file in structure:
            with open(path / file, 'w'):
                pass
    
    elif isinstance(structure, dict):
        for subdir, content in structure.items():
            sub_path = path / subdir
            sub_path.mkdir(parents=True, exist_ok=True)
            create_test_dir(sub_path, content)

create_test_dir(root, test_dir_tree)

# ----- RECURSIVE COPY PRICESSING -----

def recursive_copy(input_dir_name: str | Path = "test_dir", output_dir_name: str = "dist"):
    # Create target paths
    in_path = Path(input_dir_name)
    out_path = Path(output_dir_name)
    # Try to create main output dir
    try:
        out_path.mkdir(parents=True, exist_ok=True)
    except Exception as e:
        print(f"Cannot create output directory '{out_path}': {e}")
        return

    for el in in_path.iterdir():
        # To ignore hidden folders
        if el.name.startswith("."):
            continue
        # File workflow
        if el.is_file():
            subdir_name = el.suffix[1:] or "unknown"
            target_copy_dir = out_path / subdir_name
            #Create subdir if doesnt exist
            try:
                target_copy_dir.mkdir(parents=True, exist_ok=True)
            except Exception as e:
                print(f"Cannot create directory '{target_copy_dir}': {e}")
                continue
            # And copy the file in it
            try:
                copy(el, target_copy_dir)
                print(f"Copied '{el}' to '{target_copy_dir}'")
            except Exception as e:
                print(f"Cannot copy file '{el}' to '{target_copy_dir}': {e}")
                continue

        elif el.is_dir():
            # Call recursive
            recursive_copy(el, output_dir_name)

if __name__ == "__main__":
    recursive_copy()

import csv
import shutil
from pathlib import Path

# Project folders
BASE_DIR = Path(__file__).resolve().parent.parent
INPUT_DIR = BASE_DIR / "input"
OUTPUT_DIR = BASE_DIR / "output"

# Create output folder if needed
OUTPUT_DIR.mkdir(exist_ok=True)

# Original and working file
original_file = INPUT_DIR / "practice-data.csv"
working_file = OUTPUT_DIR / "working-copy.csv"

# Check original file
if not original_file.exists():
    raise FileNotFoundError("practice-data.csv not found in input folder!")

# Create a separate working copy
shutil.copy2(original_file, working_file)

# Read and inspect the working copy
with open(working_file, "r", encoding="utf-8-sig", newline="") as file:
    reader = csv.DictReader(file)
    rows = list(reader)

print("Working copy created successfully!")
print("Total records:", len(rows))
print("Columns:", reader.fieldnames)
print("Original file remains unchanged.")

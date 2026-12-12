
"""
Splits a combined text file of blocklist filters.
"""

# Version 1.0.2
# Edited: 2026-12-12 18:18:08 +11:00

# Generated using AI (duck.ai)
# Tested on local PC and on GitHub

# IMPORTS
import os

def split_file_by_size(filename, chunk_size_mb=47):
    """
    Splits a file into chunks of specified size (in MB).
    Output files are named: *_000.txt, *_001.txt, etc.
    """
    chunk_size = chunk_size_mb * 1024 * 1024  # Convert MB to bytes
    file_number = 0
    current_size = 0

    with open(filename, 'rb') as f_in:
        f_out = open(f"{filename}_{file_number:03d}.txt", 'wb')
        for line in f_in:
            if current_size + len(line) > chunk_size and current_size > 0:
                f_out.close()
                print(f"Created {f_out.name} ({current_size} bytes)")
                file_number += 1
                f_out = open(f"{filename}_{file_number:03d}.txt", 'wb')
                current_size = 0
            f_out.write(line)
            current_size += len(line)
        f_out.close()
        print(f"Created {f_out.name} ({current_size} bytes)")

# Usage
BLOCKLIST_COMBINED = 'blocklist_combined_filterlist.txt'
split_file_by_size(BLOCKLIST_COMBINED, 47)

try:
    os.remove(BLOCKLIST_COMBINED)
    print(f"{BLOCKLIST_COMBINED} deleted successfully.")
except FileNotFoundError:
    print(f"{BLOCKLIST_COMBINED} does not exist.")
except PermissionError:
    print(f"Permission denied to delete {BLOCKLIST_COMBINED}.")

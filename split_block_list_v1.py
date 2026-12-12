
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
    Splits a file into chunks of specified size (in MB),
    breaking only at line boundaries.
    """
    chunk_size = chunk_size_mb * 1024 * 1024
    file_number = 0
    buffer = []
    buffer_size = 0

    with open(filename, 'rb') as f_in:
        for line in f_in:
            if buffer_size + len(line) > chunk_size and buffer_size > 0:
                out_filename = f"{filename}_{file_number:03d}.txt"
                with open(out_filename, 'wb') as f_out:
                    f_out.writelines(buffer)
                print(f"Created {out_filename} ({buffer_size} bytes)")
                file_number += 1
                buffer = []
                buffer_size = 0
            buffer.append(line)
            buffer_size += len(line)

    # Write remaining lines
    if buffer:
        out_filename = f"{filename}_{file_number:03d}.txt"
        with open(out_filename, 'wb') as f_out:
            f_out.writelines(buffer)
        print(f"Created {out_filename} ({buffer_size} bytes)")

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

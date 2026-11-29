#!/usr/bin/env python3
"""Simple tool to batch rename files by adding a prefix."""

import os
import sys

def rename_files(directory, prefix):
    if not os.path.isdir(directory):
        print(f"Error: {directory} is not a directory")
        return
    
    for filename in os.listdir(directory):
        old_path = os.path.join(directory, filename)
        if os.path.isfile(old_path):
            new_filename = prefix + filename
            new_path = os.path.join(directory, new_filename)
            os.rename(old_path, new_path)
            print(f"Renamed: {filename} -> {new_filename}")

if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage: python rename_files.py <directory> <prefix>")
        sys.exit(1)
    
    directory = sys.argv[1]
    prefix = sys.argv[2]
    rename_files(directory, prefix)

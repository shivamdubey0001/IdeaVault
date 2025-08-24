"""
utils.py
---------
This file contains helper / utility functions that are used across the project.
The goal is to keep the code clean, reusable, and safe.

All functions are written in a simple, human-style way.
"""

import json
import os
import time


def safe_load_json(file_path, default_data=None):
    """
    Safely load data from a JSON file.
    If file is missing or corrupted, return default_data instead.
    """
    if default_data is None:
        default_data = {}

    try:
        with open(file_path, "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return default_data
    except json.JSONDecodeError:
        print(f"⚠️ Warning: {file_path} is corrupted, using default data.")
        return default_data
    except Exception as e:
        print(f"Unexpected error while loading {file_path}: {e}")
        return default_data


def safe_save_json(file_path, data):
    """
    Safely save data into a JSON file.
    If something goes wrong, show an error instead of crashing.
    """
    try:
        with open(file_path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=4, ensure_ascii=False)
    except Exception as e:
        print(f"❌ Failed to save {file_path}: {e}")


def clear_screen():
    """
    Clear the terminal screen for better user experience.
    Works on Windows, Mac, and Linux.
    """
    os.system("cls" if os.name == "nt" else "clear")


def wait_with_dots(seconds=2, message="Processing"):
    """
    Show a small waiting animation with dots.
    Example: "Processing." → "Processing.." → "Processing..."
    """
    for i in range(seconds):
        print(f"\r{message}{'.' * (i % 3 + 1)}", end="", flush=True)
        time.sleep(1)
    print("\r", end="", flush=True)  # clear the line


def get_user_choice(prompt, valid_choices):
    """
    Get user input safely, only accept values from valid_choices.
    Keeps asking until user gives a correct input.
    """
    while True:
        choice = input(prompt).strip().lower()
        if choice in valid_choices:
            return choice
        print(f"❌ Invalid choice. Please choose from {valid_choices}.")


def print_divider(char="-", length=40):
    """
    Print a clean divider line in terminal.
    Useful for better UI look.
    """
    print(char * length)

"""
favorites.py
-------------
This file is responsible for handling user's favorite items in the project.  
It stores, shows, adds, and removes favorite items in a simple and safe way.

Everything is written in a human-style manner, so it's easy to understand even for a beginner.
"""

import json
import os

FAV_FILE = "favorites.json"


def load_favorites():
    """
    Load all favorite items from the JSON file.
    If the file does not exist or is empty, return an empty list.
    """
    if not os.path.exists(FAV_FILE):
        return []

    try:
        with open(FAV_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
            if isinstance(data, list):
                return data
            return []  # fallback if file content is corrupted
    except (json.JSONDecodeError, FileNotFoundError):
        return []


def save_favorites(favorites):
    """
    Save all favorite items safely into the JSON file.
    """
    try:
        with open(FAV_FILE, "w", encoding="utf-8") as f:
            json.dump(favorites, f, indent=4, ensure_ascii=False)
    except Exception as e:
        print(f"⚠️ Error while saving favorites: {e}")


def add_favorite(item):
    """
    Add a new item to favorites list.
    Avoid duplicates (same item not added twice).
    """
    favorites = load_favorites()
    if item not in favorites:
        favorites.append(item)
        save_favorites(favorites)
        return f"✅ '{item}' has been added to your favorites."
    else:
        return f"ℹ️ '{item}' is already in your favorites."


def remove_favorite(item):
    """
    Remove an item from favorites list if it exists.
    """
    favorites = load_favorites()
    if item in favorites:
        favorites.remove(item)
        save_favorites(favorites)
        return f"❌ '{item}' has been removed from your favorites."
    else:
        return f"⚠️ '{item}' was not found in your favorites."


def list_favorites():
    """
    Show all favorite items in a clean format.
    """
    favorites = load_favorites()
    if not favorites:
        return "📭 Your favorites list is empty."
    return "⭐ Your Favorites:\n- " + "\n- ".join(favorites)


# Simple test when running directly (not imported)
if __name__ == "__main__":
    print("🔍 Favorites Testing Mode\n")
    print(add_favorite("Python Project"))
    print(add_favorite("Music"))
    print(list_favorites())
    print(remove_favorite("Music"))
    print(list_favorites())

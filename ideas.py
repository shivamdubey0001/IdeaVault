# ideas.py

# --- Imports ---
# We need the 'json' library to work with our JSON database file.
# We need 'datetime' to add a timestamp to each idea.
import json
from datetime import datetime

# --- Constants ---
# Storing the filename in one place makes it easy to change later if we need to.
FILE_PATH = "ideas.json"

# --- Helper Functions for Data Handling ---

def load_ideas():
    """
    Loads all ideas from the ideas.json file.
    This is our safety net to prevent crashes.
    """
    # We use a 'try...except' block to handle potential errors safely.
    try:
        # We open the file in read mode ('r').
        with open(FILE_PATH, 'r') as f:
            # We try to load the JSON data from the file.
            ideas_list = json.load(f)
            return ideas_list
    # This error happens if the 'ideas.json' file doesn't exist at all.
    except FileNotFoundError:
        # If the file doesn't exist, it means there are no ideas yet.
        # So, we return an empty list. No crash!
        return []
    # This error happens if the file is empty or the data is broken.
    except json.JSONDecodeError:
        # If the file is empty or corrupted, we also return an empty list. Still no crash!
        return []

def save_ideas(ideas_list):
    """
    Saves the provided list of ideas back to the ideas.json file.
    """
    # We open the file in write mode ('w'). This will overwrite the old file
    # with our new, updated list of ideas.
    with open(FILE_PATH, 'w') as f:
        # We dump the Python list into the file as a JSON string.
        # 'indent=4' makes the JSON file nicely formatted and easy for a human to read.
        json.dump(ideas_list, f, indent=4)

def get_next_id(ideas_list):
    """
    Calculates the next unique ID for a new idea.
    """
    # If the list is empty, the first idea should have an ID of 1.
    if not ideas_list:
        return 1
    # Otherwise, we find the highest ID among all existing ideas and add 1 to it.
    # This ensures we never have duplicate IDs, even if ideas are deleted later.
    max_id = max(idea['id'] for idea in ideas_list)
    return max_id + 1

# --- Main Functions for the User ---

def add_new_idea():
    """
    Guides the user to add a new idea and saves it.
    """
    # First, get the current list of ideas from the file.
    all_ideas = load_ideas()

    # --- Get Idea Details from User ---

    # We ask for the main idea text. We loop until the user enters something.
    idea_text = ""
    while not idea_text:
        idea_text = input("  > What's your brilliant idea?: ").strip()
        if not idea_text:
            print("  ❌ An idea can't be empty! Please write something.")

    # We ask for tags, providing an example of how to enter them.
    tags_input = input("  > Add some tags (e.g., project, startup, content): ").strip()
    # We split the input string by commas to get a list of tags.
    # We also remove extra spaces from each tag and filter out any empty ones.
    tags = [tag.strip() for tag in tags_input.split(',') if tag.strip()]

    # --- Create and Save the New Idea ---

    # We build a dictionary for our new idea.
    new_idea = {
        "id": get_next_id(all_ideas),
        "text": idea_text,
        "tags": tags,
        "favorite": False, # A new idea is not a favorite by default.
        "timestamp": datetime.now().isoformat() # We add the current date and time.
    }

    # Add our newly created idea to the main list.
    all_ideas.append(new_idea)
    # Save the entire updated list back to the file.
    save_ideas(all_ideas)

    print("\n  ✅ Success! Your idea has been saved.")

def view_all_ideas():
    """
    Displays all the saved ideas in a clean format.
    """
    # Load all ideas from our JSON file.
    all_ideas = load_ideas()

    # Check if there are any ideas to show.
    if not all_ideas:
        print("  🤔 You don't have any ideas saved yet. Try adding one!")
        return # Exit the function early.

    # If there are ideas, we loop through each one and print its details.
    for idea in all_ideas:
        # A star is added to the ID if the idea is a favorite.
        fav_marker = "⭐" if idea.get('favorite', False) else "  "

        print(f"  {fav_marker} ID: {idea['id']}")
        print(f"     Idea: {idea['text']}")
        # We check if there are any tags before trying to print them.
        if idea['tags']:
            # '.join' is a nice way to display a list of strings.
            print(f"     Tags: {', '.join(idea['tags'])}")
        print("     --------------------")
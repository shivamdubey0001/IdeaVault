# search.py

# --- Imports ---
# We need the load_ideas function from our ideas.py file to get the data.
from ideas import load_ideas

# --- Helper Function for Displaying Results ---

def _display_results(results_list, keyword):
    """
    A private helper function to display search results in a clean format.
    The underscore (_) at the beginning suggests this function is for internal use in this file.
    """
    # First, let's tell the user how many results we found.
    print(f"\n✅ Found {len(results_list)} idea(s) matching '{keyword}':")
    print("----------------------------------------")

    # Now, we loop through the list of found ideas and print each one.
    for idea in results_list:
        # Just like in ideas.py, we add a star for favorite items.
        fav_marker = "⭐" if idea.get('favorite', False) else "  "

        print(f"  {fav_marker} ID: {idea['id']}")
        print(f"     Idea: {idea['text']}")
        if idea['tags']:
            print(f"     Tags: {', '.join(idea['tags'])}")
        print("     --------------------")


# --- Main Search Function ---

def search_ideas():
    """
    Asks the user for a keyword and searches for it in all saved ideas.
    """
    # Step 1: Load all the ideas we have saved.
    all_ideas = load_ideas()

    # Step 2: Handle the case where there are no ideas to search.
    if not all_ideas:
        print("  🤔 You don't have any ideas to search through yet. Add an idea first!")
        return # Exit the function since there's nothing to do.

    # Step 3: Get the search keyword from the user.
    keyword = input("  > Enter a keyword to search for: ").strip().lower()

    # If the user just presses Enter without typing anything, we stop.
    if not keyword:
        print("  ❌ Search keyword cannot be empty.")
        return

    # Step 4: Find all matching ideas.
    # We create an empty list to hold the ideas that match our search.
    found_ideas = []

    # We go through each idea one by one.
    for idea in all_ideas:
        # We check if the keyword is in the idea's main text (ignoring case).
        is_in_text = keyword in idea['text'].lower()

        # We also check if the keyword is in any of the tags (ignoring case).
        # This checks each tag in the list for a match.
        is_in_tags = any(keyword in tag.lower() for tag in idea['tags'])

        # If the keyword was found in either the text OR the tags, it's a match!
        if is_in_text or is_in_tags:
            # We add the matching idea to our results list.
            found_ideas.append(idea)

    # Step 5: Display the results to the user.
    # If our list of found ideas is not empty...
    if found_ideas:
        # ...we call our helper function to print them nicely.
        _display_results(found_ideas, keyword)
    # Otherwise, if the list is still empty...
    else:
        # ...we let the user know that nothing was found.
        print(f"\n  😔 Sorry, no ideas found matching '{keyword}'.")
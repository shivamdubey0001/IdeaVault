# main.py

# --- Imports ---
# We are importing the other files we will create.
# Each file will handle a specific job.
import ideas
import search
import favorites
import export
import utils
import time # A built-in library to add small delays for a better feel.

# --- Main Menu Function ---
# This function will display the menu and handle user choices.
def main_menu():
    """
    Displays the main menu and directs the user to the correct function
    based on their choice.
    """
    # A simple, friendly welcome message when the app starts.
    print("🚀 Welcome to IdeaVault - Your Personal Idea Organizer!")
    print("-" * 60)

    # This is the main loop. It will keep running, showing the menu
    # again and again, until the user chooses to exit.
    while True:
        # The menu options are printed for the user to see.
        menu_text = """
What would you like to do?
  1. Add a New Idea 💡
  2. View All Ideas 📂
  3. Search Ideas 🔍
  4. Show Favorite Ideas ⭐
  5. Get a Random Idea (Inspiration Mode) ✨
  6. Export All Ideas 💾
  7. Exit 👋
"""
        print(menu_text)

        # We ask the user for their choice and store it.
        # .strip() removes any accidental spaces before or after the input.
        choice = input("Enter the number of your choice: ").strip()
        print("-" * 60) # A separator line for cleaner looks.

        # --- Handling User's Choice ---

        # If choice is '1', we'll call the function to add an idea.
        if choice == '1':
            print("Okay, let's add a new idea...")
            # This function will be in your 'ideas.py' file.
            ideas.add_new_idea()

        # If choice is '2', we'll show all saved ideas.
        elif choice == '2':
            print("Showing all your saved ideas...")
            # This function will also be in 'ideas.py'.
            ideas.view_all_ideas()

        # If choice is '3', we'll start the search process.
        elif choice == '3':
            print("Let's find a specific idea...")
            # This function will be in your 'search.py' file.
            search.search_ideas()

        # If choice is '4', we'll show only the favorite ideas.
        elif choice == '4':
            print("Here are your favorite ideas...")
            # This function will be in your 'favorites.py' file.
            favorites.show_favorites()

        # If choice is '5', we'll show a random idea.
        elif choice == '5':
            print("Looking for some inspiration...")
            # This function will be in your 'utils.py' or 'ideas.py'. Let's plan for utils.
            utils.show_random_idea()

        # If choice is '6', we'll export the ideas to a file.
        elif choice == '6':
            print("Exporting your ideas...")
            # This function will be in your 'export.py' file.
            export.export_ideas()

        # If choice is '7', we exit the program.
        elif choice == '7':
            print("Thank you for using IdeaVault. Goodbye! 👋")
            time.sleep(1) # Wait for 1 second before closing.
            break # This keyword breaks out of the 'while' loop, ending the program.

        # If the user enters anything else, we show an error message.
        else:
            print("❌ Oops! That's not a valid option. Please enter a number from 1 to 7.")

        # A final separator line before the menu is shown again.
        print("-" * 60)
        time.sleep(1.5) # A small pause to make the experience smoother.


# --- Program Start ---
# This is a standard Python practice. It checks if this file is being run directly.
# If it is, then it calls our main_menu() function to start the app.
if __name__ == "__main__":
    main_menu()
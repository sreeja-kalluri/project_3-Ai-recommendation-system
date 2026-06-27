# -------------------------------------------
# AI Recommendation System
# Project 3 - DecodeLabs
# -------------------------------------------

# Dictionary containing categories and items
recommendation_data = {
    "Action": [
        "Avengers",
        "John Wick",
        "Mission Impossible",
        "The Dark Knight"
    ],

    "Comedy": [
        "Friends",
        "The Office",
        "Brooklyn Nine-Nine",
        "Mr. Bean"
    ],

    "Horror": [
        "The Conjuring",
        "Annabelle",
        "Insidious",
        "The Nun"
    ],

    "Science Fiction": [
        "Interstellar",
        "Inception",
        "The Matrix",
        "Avatar"
    ],

    "Animation": [
        "Toy Story",
        "Frozen",
        "Finding Nemo",
        "Kung Fu Panda"
    ]
}

print("="*50)
print("      AI Recommendation System")
print("="*50)

print("\nAvailable Categories:\n")

for category in recommendation_data:
    print("-", category)

# User Input
choice = input("\nEnter your favorite category: ")

# Remove extra spaces
choice = choice.strip()

print("\nSearching Recommendations...\n")

# Recommendation Logic
if choice in recommendation_data:

    print("Recommended Items:\n")

    for item in recommendation_data[choice]:
        print("✓", item)

else:

    print("Sorry!")
    print("Category not found.")

    print("\nTry one of these categories:")

    for category in recommendation_data:
        print("-", category)

print("\nThank You!")
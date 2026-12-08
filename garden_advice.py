# -------------------------------------------------------------
# Garden Advice App
# Gives simple gardening tips based on the season and the type
# of plant the user enters
# -------------------------------------------------------------

# Get the season and plant type from the user
# .strip() removes extra spaces and .lower() makes the input
# lowercase, so "Summer" and "summer" are treated the same.
season = input("Enter the season (summer/winter): ").strip().lower()
plant_type = input(
    "Enter the plant type: (flower/vegetable): "
).strip().lower()

# Start with an empty string; advice is added to it below.
advice = ""

# --- Season Advice ---
# Check the season and add the matching tip.
# "\n" adds a new line so the plant advice prints on its own line.
if season == "summer":
    advice += "Water your plants regularly and provide some shade.\n"
elif season == "winter":
    advice += "Protect your plants from frost with covers.\n"
else:
    # Any season other than summer or winter isn't supported yet.
    advice += "No advice for this season.\n"

# --- Plant Advice ---
# Check the plant type and add the matching tip.
if plant_type == "flower":
    advice += "Use fertiliser to encourage blooms."
elif plant_type == "vegetable":
    advice += "Keep an eye out for pests!"
else:
    # Any plant type other than flower or vegetable isn't supported yet.
    advice += "No advice for this type of plant."

# Display the combined advice to the user.
print(advice)

# TODO: Examples of possible features to add:
# - Refactor the code into functions for better readability and modularity.
# - Store advice in a dictionary for multiple plants and seasons.
# - Recommend plants based on the entered season.

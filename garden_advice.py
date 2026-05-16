# --- Functions sections ----------

def seasonal_advice(season):
    """
    This function returns advice based on the season

    args:
        season : The current season based on user input.

    return : advice - based on the current season.
    """
    # Return the appropriate advice based on the season.
    if season == "summer":
        advice = "Water your plants regularly and provide some shade.\n"
    elif season == "winter":
        advice = "Protect your plants from frost with covers.\n"
    else:
        advice = "No advice for this season.\n"

    return advice


def plant_type_advice(plant_type):
    """
    This functions return advice based on the plant type.

    args:
        plant_type - the plant_type provided by user input.

    return : advice - based on the plant type.
    """
    # Find appropriate advice based on user input.
    if plant_type == "flower":
        advice = "Use fertilizer to encourage blooms."
    elif plant_type == "vegetable":
        advice = "Keep an eye out for pests!"
    else:
        advice = "No advice for this type of plant."

    return advice


# Get variables from user input.
season = input("Please enter the current season (Summer/Winter): ").lower()
plant_type = input("Please enter the plant type (Flower/Vegetable): ").lower()

# Variable to hold gardening advice
advice = ""

# Add the seasonal and plant_type advice to the advice variable.
advice += seasonal_advice(season)
advice += plant_type_advice(plant_type)

# Print the generated advice
print(advice)

# TODO: Examples of possible features to add:
# - Store advice in a dictionary for multiple plants and seasons.
# - Recommend plants based on the entered season.

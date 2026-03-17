import re

def parse_nutrition(text):

    nutrients = {}

    patterns = {
        "energy": r"energy.*?(\d+\.?\d*)",
        "sugar": r"sugars?.*?(\d+\.?\d*)",
        "fat": r"fat.*?(\d+\.?\d*)",
        "protein": r"protein.*?(\d+\.?\d*)",
        "sodium": r"sodium.*?(\d+\.?\d*)",
        "calcium": r"calcium.*?(\d+\.?\d*)",
        "potassium": r"potassium.*?(\d+\.?\d*)"
    }

    for nutrient, pattern in patterns.items():

        match = re.search(pattern, text.lower())

        if match:
            nutrients[nutrient] = float(match.group(1))

    return nutrients
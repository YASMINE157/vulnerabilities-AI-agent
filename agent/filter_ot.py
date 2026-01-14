# OT keyword filter for agents
OT_KEYWORDS = [
    "scada",
    "plc",
    "hmi",
    "ics",
    "industrial",
    "siemens",
    "rockwell",
    "schneider",
    "modbus",
    "dnp3"
]

# Function to check if a given text is OT-related
def is_ot_related(description):
    """
    Check if the provided description contains any OT-related keywords.

    Args:
        text (str): The text to check.

    Returns:
        bool: True if any OT keyword is found, False otherwise. 
        """
    description_lower = description.lower()
    for keyword in OT_KEYWORDS:
        if keyword in description_lower:
            return True
    return False

# Example usage
if __name__ == "__main__":
    test_description = "This vulnerability affects Siemens PLCs used in industrial control systems."
    if is_ot_related(test_description):
        print("The description is OT-related.")
    else:
        print("The description is not OT-related.")

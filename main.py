import re
import json


# ----------------------------------
# Read the input text from file
# ----------------------------------

with open("sample_input.txt", "r", encoding="utf-8") as file:
    text = file.read()


# ----------------------------------
# Regular Expression Patterns
# ----------------------------------

# Pattern for email addresses
EMAIL_PATTERN = r"\b[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}\b"

# Pattern for website URLs
URL_PATTERN = r"\bhttps?:\/\/[^\s]+\b"

# Pattern for phone numbers
PHONE_PATTERN = r"\b(\(\d{3}\)\s?\d{3}-\d{4}|\d{3}-\d{3}-\d{4})\b"

# Pattern for credit card numbers
CARD_PATTERN = r"\b(\d{4}[\s-]?){3}\d{4}\b"


# ----------------------------------
# Security Check
# ----------------------------------

def check_if_safe(text):
    """
    Look for dangerous content in the input.
    If found, we warn the user.
    """

    dangerous_items = [
        r"<script>",
        r"</script>",
        r"DROP\s+TABLE",
        r"INSERT\s+INTO",
        r"--"
    ]

    for item in dangerous_items:
        if re.search(item, text, re.IGNORECASE):
            return False

    return True


# ----------------------------------
# Hide Credit Card Numbers
# ----------------------------------

def hide_card_number(card):
    """
    Replace most digits with stars
    Example: **** **** **** 3456
    """

    last_four = card[-4:]
    return "**** **** **** " + last_four


# ----------------------------------
# Extract Information
# ----------------------------------

def extract_data(text):

    # Check for unsafe input
    if not check_if_safe(text):
        print("Warning: Unsafe or suspicious content detected.\n")

    # Find data using regex
    emails = re.findall(EMAIL_PATTERN, text)
    urls = re.findall(URL_PATTERN, text)
    phones = re.findall(PHONE_PATTERN, text)
    cards = re.findall(CARD_PATTERN, text)

    # Mask card numbers
    safe_cards = [hide_card_number(card) for card in cards]

    # Remove duplicates and organize results
    results = {
        "emails": list(set(emails)),
        "urls": list(set(urls)),
        "phone_numbers": list(set(phones)),
        "credit_cards": safe_cards
    }

    return results


# ----------------------------------
# Main Program
# ----------------------------------

if __name__ == "__main__":

    extracted_info = extract_data(text)

    # Display results
    print("Extracted Information:\n")
    print(json.dumps(extracted_info, indent=4))

    # Save results to file
    with open("sample_output.json", "w", encoding="utf-8") as file:
        json.dump(extracted_info, file, indent=4)

    print("\nProgram finished successfully.")

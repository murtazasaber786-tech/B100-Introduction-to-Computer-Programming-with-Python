"""UI helper module.

Small functions that ask the user for input and repeat the question until
the answer is valid. This keeps main.py short and readable.
"""


def ask_text(prompt):
    """Ask for text and repeat until the user types something."""
    # Loop until we get a non-empty answer
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("Input cannot be empty.")


def ask_int(prompt, minimum=0):
    """Ask for a whole number that is at least `minimum`."""
    while True:
        try:
            value = int(input(prompt))
        except ValueError:
            print("Please enter a whole number.")
            continue
        if value < minimum:
            print(f"The number must be at least {minimum}.")
            continue
        return value


def ask_float(prompt, minimum=0.0):
    """Ask for a decimal number that is at least `minimum`."""
    while True:
        try:
            value = float(input(prompt).replace(",", "."))
        except ValueError:
            print("Please enter a number, for example 1.99.")
            continue
        if value < minimum:
            print(f"The number must be at least {minimum}.")
            continue
        return value


def print_table(title, items):
    """Print a title and one line per item, or a note if the list is empty."""
    print(f"\n--- {title} ---")
    if not items:
        print("(nothing to show)")
    for item in items:
        print(item)

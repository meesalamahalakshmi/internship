import os
from datetime import datetime


def save_pattern(pattern_name, rows, pattern):

    # Create output folder if it doesn't exist
    os.makedirs("output", exist_ok=True)

    filename = os.path.join("output", "pattern_output.txt")

    with open(filename, "w", encoding="utf-8") as file:

        file.write("=" * 60 + "\n")
        file.write("PATTERN STUDIO PRO\n")
        file.write("=" * 60 + "\n\n")

        file.write(f"Pattern Name : {pattern_name}\n")
        file.write(f"Rows         : {rows}\n")
        file.write(f"Generated On : {datetime.now()}\n\n")

        file.write(pattern)

    print("\nPattern saved successfully!")
    print("Saved File:", os.path.abspath(filename))
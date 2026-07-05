# score.py

FILE_NAME = "highscore.txt"


def get_high_score():
    """Read the high score from file."""

    try:
        with open(FILE_NAME, "r") as file:
            score = file.read().strip()

            if score == "":
                return 0

            return int(score)

    except FileNotFoundError:
        return 0


def save_high_score(new_score):
    """Save new high score if beaten."""

    high_score = get_high_score()

    if new_score > high_score:

        with open(FILE_NAME, "w") as file:
            file.write(str(new_score))

        return True

    return False
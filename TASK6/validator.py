# validator.py

def validate_menu(choice):

    if choice in ["1", "2", "3", "4", "5", "6", "7", "8"]:

        return True

    return False


def validate_keyword(keyword):

    keyword = keyword.strip()

    if keyword == "":

        return False

    if len(keyword) < 2:

        return False

    return True
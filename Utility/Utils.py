from inventory.SettingsManager import SettingsManager
import time
import json
from Interactions.UserInteraction import message_user, text_user, get_user_input
from Utility.Logger import log, log_error


def get_settings_from_user():
    message_user("Hi! I'm your personal style assistant! What would you like me to call you? ")
    user_name = get_user_input("Enter your name: ")
    message_user("Hi " + user_name + "! What would you like to call me? ")
    assistant_name = get_user_input("Enter my name: ")
    message_user("Hi " + user_name + " I'm " + assistant_name + " good to meet you!\n")
    message_user("Before I help you pick out an outfit, walk me through your style.")
    user_style = get_user_input("Describe your style in a few sentences: ")
    defaults = {
        "closet": [],
        "closet_last_update": time.time(),
        "user_name": user_name,
        "assistant_name": assistant_name,
        "user_style": user_style
    }
    settings_to_return = SettingsManager("../settings.json", defaults)
    return settings_to_return


def convert_closet_items_to_human_readable(closet_items):
    human_readable = []
    for line in closet_items:
        # JSON should look like: {'clothing': [{'name': str, 'color': str, 'notes': str}]}
        log(line)
        # There is a real chance that Chat will fuck up this json at some point...
        try:
            data = json.loads(line)
            for entry in data["clothing"]:
                if "unknown" not in entry["color"]:
                    if "unspecified" not in entry["color"]:
                        human_readable.append(entry["color"].strip())
                human_readable.append(entry["name"].strip())
                if entry["notes"].strip():
                    human_readable.append(entry["notes"].strip())
                human_readable.append(",")
        except json.JSONDecodeError:
            log_error(line + " was invalid JSON. ")
            return None
    return human_readable

# This is a sample Python script.

# Press Shift+F10 to execute it or replace it with your code.
# Press Double Shift to search everywhere for classes, files, tool windows, actions, and settings.

import time

from inventory.SettingsManager import SettingsManager, settings_exist
from AI.AiClient import AiClient
from Utility.Utils import get_settings_from_user, convert_closet_items_to_human_readable
from Interactions.UserInteraction import message_user, text_user, get_user_input
from Utility.Logger import log, log_responses


def get_daily_plans():
    message_user("I am here to help you pick out an outfit for today! What are you doing today? ")
    activities = get_user_input("Going to the office/ going to a party, etc: ")
    return activities


def populate_closet(closet_items, ref_to_settings: SettingsManager, client: AiClient):
    message_user("Help me get an idea of whats in your wardrobe")
    log(", ".join(closet_items))
    wardrobe_input = get_user_input("Describe some items in your wardrobe: ")
    log(wardrobe_input + " and ".join(closet_items))

    # Use the AI client to get information
    system_context = (
                "Extract all clothing items from the users message. "
                "Return ONLY valid JASON with this structure: "
                "{'clothing': [{'name': str, 'color': str, 'notes': str}]} "
                "Ignore non-clothing text")
    closet = client.send_query(system_context, wardrobe_input)

    log_responses(closet)
    combined = closet_items + [closet.choices[0].message.content]
    log("Inventories combined: ".join(combined))
    ref_to_settings.set("closet", combined)
    ref_to_settings.set("closet_last_update", time.time())
    ref_to_settings.save()


def get_outfit_for_occasion(occasion, style, closet_items_for_chat, client: AiClient):
    system_content = "You are a helpful style assistant"
    user_content = (
                    "Help me pick an outfit for " + occasion
                    + " My style is " + style
                    + " I currently have " + ", ".join(closet_items_for_chat)
                   )
    outfit = client.send_query(system_content, user_content)

    log_responses(outfit)
    return outfit.choices[0].message.content


def summarize_into_text_msg(outfit_full_description, ref_to_settings: SettingsManager, client: AiClient):
    system_context = "You are a helpful style assistant"
    assistant_name = ref_to_settings.get("assistant_name")
    if assistant_name:
        system_context = system_context + " named " + assistant_name
        log("System_context: " + system_context)
    user_content1 = "Help me pick an outfit"
    user_content2 = (
                    "summarize this into a text message under 400 characters using fun emojis and greet me as "
                    + ref_to_settings.get("user_name"))
    text_msg = client.send_query_with_context(system_context, user_content1,
                                              outfit_full_description, user_content2)
    log_responses(text_msg)
    return text_msg.choices[0].message.content


def main():
    if not settings_exist():
        settings = get_settings_from_user()
    else:
        settings = SettingsManager("settings.json", None)
    client = AiClient(5000)
    # We have settings, now lets get activity
    activities = get_daily_plans()
    closet_items = settings.get("closet")
    human_readable = convert_closet_items_to_human_readable(closet_items)
    # This is good, but the " ".join is adding spaces...
    print(" ".join(human_readable))
    if (time.time() - int(settings.get("closet_last_update"))) < 3600:
        # The update was from less than an hour ago, we should use the current closet
        if len(closet_items) == 0:
            # We need to populate the closet because its empty
            log(" populate_closet " + str(len(closet_items)))
            populate_closet(closet_items, settings, client)
        else:
            # We have a fully populated closet.
            log(" we have a closet " + str(len(closet_items)))
    else:
        # Closet is old, populate
        log(" populate_closet old: " + str(time.time() - int(settings.get("closet_last_update"))))
        populate_closet(closet_items, settings, client)
    outfit = get_outfit_for_occasion(activities, settings.get("user_style"), settings.get("closet"), client)
    message_user(outfit)
    text_user(summarize_into_text_msg(outfit, settings, client))


if __name__ == "__main__":
    # intro()
    main()
    # TwilioInteraction.testwilio()

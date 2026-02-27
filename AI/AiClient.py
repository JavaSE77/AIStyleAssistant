import time
from openai import OpenAI
from Utility.Logger import log
from inventory.SettingsManager import SettingsManager

secrets = SettingsManager("secrets.json", None)
print(" RSTESTING ", secrets.get("openai"))
client = OpenAI(api_key=secrets.get("openai"), base_url=secrets.get("openai_url"))


class AiClient:
    def __init__(self, token_limit_per_minute):
        self.token_limit = token_limit_per_minute
        self.session_tokens = 0
        self.last_used_timestamp = time.time()

    def get_used_tokens(self):
        return self.session_tokens

    def clear_tokens(self):
        self.session_tokens = 0

    def send_query(self, system_content, user_content):
        response = None
        if self.session_tokens <= self.token_limit:
            response = single_query_and_response(system_content, user_content)
            self.session_tokens += response.usage.total_tokens
            log("RSTESTING, used " + str(response.usage.total_tokens)
                + " new session tokens: " + str(self.session_tokens))
        return response

    def send_query_with_context(self, system_content, user_content_first, assistant_content, user_content_second):
        response = None
        if self.session_tokens <= self.token_limit:
            response = single_query_and_response_with_context(
                system_content, user_content_first, assistant_content, user_content_second)
            self.session_tokens += response.usage.total_tokens
            log("RSTESTING, used " + str(response.usage.total_tokens)
                + " new session tokens: " + str(self.session_tokens))
        return response


def single_query_and_response(system_content, user_content):
    response = client.chat.completions.create(
        model="deepseek-chat",
        messages=[
            {"role": "system", "content": (
                system_content
            )},
            {
                "role": "user",
                "content": user_content
            },
        ],
        stream=False
    )
    return response


# Please limit the amount of context. This burns tokens like crazy!
def single_query_and_response_with_context(system_content, user_content_first, assistant_content, user_content_second):
    response = client.chat.completions.create(
        model="deepseek-chat",
        messages=[
            {"role": "system", "content": (
                system_content
            )},
            {
                "role": "user",
                "content": user_content_first
            },
            {
                "role": "assistant",
                "content": assistant_content
            },
            {
                "role": "user",
                "content": user_content_second
            },
        ],
        stream=False
    )
    return response
